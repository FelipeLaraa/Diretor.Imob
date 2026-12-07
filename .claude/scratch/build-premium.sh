#!/bin/bash
SP="/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/b88e960d-9b75-4146-aba6-d6dc4c13e55e/scratchpad"
A="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project/assets"
TMP=$(mktemp -d)
echo "assets:"; ls -la "$A"/fachada.jpg "$A"/academia.jpg "$A"/jardim.jpg "$A"/pet.jpg 2>&1
for n in fachada academia jardim pet; do
  ffmpeg -y -i "$A/$n.jpg" -vf "scale=540:-1" -q:v 4 "$TMP/$n.jpg" 2>/dev/null
  base64 -w0 "$TMP/$n.jpg" > "$TMP/$n.b64"
  echo "$n: $(wc -c < "$TMP/$n.b64") bytes b64"
done
python3 - "$SP/premium.template.html" "$SP/premium.html" "$TMP" <<'PY'
import sys
tpl, out, tmp = sys.argv[1], sys.argv[2], sys.argv[3]
html = open(tpl, encoding="utf-8").read()
m = {"{{BG1}}":"fachada","{{BG2}}":"academia","{{BG3}}":"jardim","{{BG4}}":"pet"}
for ph, name in m.items():
    b64 = open(f"{tmp}/{name}.b64").read().strip()
    html = html.replace(ph, "data:image/jpeg;base64,"+b64)
open(out,"w",encoding="utf-8").write(html)
print("premium.html:", len(html), "bytes")
PY
ls -la "$SP/premium.html"
rm -rf "$TMP"
echo "FIM"
