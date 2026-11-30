"""Extract a brand kit from a real-estate PDF/book: fonts, images (logo candidates), dominant colors.

Usage: python extract_kit.py BOOK.pdf OUT_DIR
Needs PyMuPDF (fitz). Venv: ~/.art-kit (uv venv ~/.art-kit && uv pip install -p ~/.art-kit pymupdf).
"""
import collections
import json
import os
import sys

import pymupdf as fitz


def main(pdf_path, out):
    os.makedirs(f"{out}/imagens", exist_ok=True)
    os.makedirs(f"{out}/fontes", exist_ok=True)
    os.makedirs(f"{out}/paginas", exist_ok=True)
    doc = fitz.open(pdf_path)

    fonts = collections.Counter()
    sizes = collections.defaultdict(list)
    seen_fonts, seen_imgs = set(), set()
    images = []
    colors = collections.Counter()

    for pno, page in enumerate(doc):
        # fonts actually used in text, weighted by characters
        for block in page.get_text("dict")["blocks"]:
            for line in block.get("lines", []):
                for span in line["spans"]:
                    name = span["font"].split("+")[-1]
                    fonts[name] += len(span["text"].strip())
                    sizes[name].append(round(span["size"]))
                    c = span["color"]
                    colors[f"#{c:06x}"] += len(span["text"].strip())
        # embedded font files
        for f in page.get_fonts(full=True):
            xref, ext, name = f[0], f[1], f[3].split("+")[-1]
            if xref in seen_fonts or ext in ("n/a", ""):
                continue
            seen_fonts.add(xref)
            try:
                _, ext2, _, buf = doc.extract_font(xref)
                if buf:
                    open(f"{out}/fontes/{name}.{ext2 or ext}", "wb").write(buf)
            except Exception as e:  # subset/protected fonts
                print("font skip", name, e)
        # images (logo candidates: small-ish, transparent or repeated)
        for img in page.get_images(full=True):
            xref = img[0]
            if xref in seen_imgs:
                continue
            seen_imgs.add(xref)
            pix = fitz.Pixmap(doc, xref)
            if pix.n - pix.alpha >= 4:
                pix = fitz.Pixmap(fitz.csRGB, pix)
            fn = f"imagens/p{pno+1:02d}_x{xref}.png"
            pix.save(f"{out}/{fn}")
            images.append(dict(file=fn, w=pix.width, h=pix.height, alpha=bool(pix.alpha), page=pno + 1))
        # page render for visual reference + color sampling (vector logos live here)
        pm = page.get_pixmap(dpi=60)
        pm.save(f"{out}/paginas/p{pno+1:02d}.png")
        s = pm.samples
        step = pm.n * 7
        for i in range(0, len(s) - 3, step):
            r, g, b = s[i] // 16 * 16, s[i + 1] // 16 * 16, s[i + 2] // 16 * 16
            if max(r, g, b) - min(r, g, b) > 40:  # skip grays/whites: brand colors are saturated
                colors[f"#{r:02x}{g:02x}{b:02x}"] += 1

    rep = dict(
        pdf=os.path.basename(pdf_path),
        pages=len(doc),
        fonts=[dict(name=n, chars=c, sizes=sorted(set(sizes[n]))[-5:]) for n, c in fonts.most_common(8)],
        colors=[c for c, _ in colors.most_common(10)],
        logo_candidates=sorted([i for i in images if i["alpha"]], key=lambda i: i["w"] * i["h"])[:8],
        images=len(images),
    )
    json.dump(rep, open(f"{out}/kit.json", "w"), indent=1, ensure_ascii=False)
    print(json.dumps(rep, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
