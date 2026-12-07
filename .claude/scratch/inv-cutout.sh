#!/bin/bash
E="$HOME/.local/share/editonny/engine"
PC="$E/project-template/tools/person_cutout.py"
echo "=== person_cutout.py (topo + imports + deps) ==="
sed -n "1,60p" "$PC"
echo "=== imports/modelos ==="
grep -nE "^import |^from |rembg|mediapipe|onnx|u2net|model|selfie|segment|download|pip install|requirements|torch" "$PC" | head -30
echo "=== fontes bundladas ==="
ls -la "$E/project-template/assets/fonts/" 2>&1
echo "=== CAPTION_STYLES ==="
grep -nE "CAPTION_STYLES =" "$E/project-template/build.py"
echo "FIM"
