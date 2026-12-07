#!/bin/bash
M="$HOME/.local/share/editonny/engine/helpers/matte.py"
echo "=== existe? ==="; ls -la "$M" 2>&1
echo "=== docstring ==="; sed -n "1,30p" "$M" 2>/dev/null
echo "=== imports/modelos ==="
grep -nE "^import |^from |rembg|mediapipe|onnx|u2net|torch|\.pt|\.onnx|download|selfie|segment|robust|modnet|backgroundremover|cv2|ffmpeg" "$M" 2>/dev/null | head -40
echo "=== libs no venv do editonny (uv) ==="
UV="$HOME/.local/share/editonny/.venv"
ls "$UV/lib" 2>/dev/null
find "$HOME/.local/share/editonny" -name "pyproject.toml" -o -name "requirements*.txt" 2>/dev/null | head
echo "FIM"
