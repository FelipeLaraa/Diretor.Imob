export PATH=$HOME/.local/bin:$PATH
uv venv ~/.art-kit 2>&1 | tail -1
uv pip install -p ~/.art-kit pymupdf 2>&1 | tail -2
~/.art-kit/bin/python -c "import fitz;print('ok',fitz.VersionBind)"
# smoke test with a generated PDF
~/.art-kit/bin/python - <<'PY'
import fitz
d=fitz.open();p=d.new_page();p.draw_rect(fitz.Rect(50,50,200,120),color=(0.9,0.36,0.1),fill=(0.9,0.36,0.1))
p.insert_text((60,200),"Cury Villa-Lobos",fontsize=24,color=(0.08,0.19,0.3));d.save('/tmp/t.pdf')
PY
cd /mnt/c/Users/Felipe/Desktop/TUDO*/Editony*/.claude/skills/diretor-de-arte && tr -d "\r" < extract_kit.py > /tmp/ek.py
~/.art-kit/bin/python -I /tmp/ek.py /tmp/t.pdf ~/Downloads/editonny/marcas/_teste | head -20
