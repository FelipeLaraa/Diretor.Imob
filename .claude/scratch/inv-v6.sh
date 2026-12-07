#!/bin/bash
P="$HOME/Downloads/editonny/2026-11-04-cury-villa-lobos-v1/project/v002/project"
B="$P/build.py"
echo "=== polaroid schema ==="
grep -nE "polaroid|piece_polaroid|photos|Polaroid" "$B" 2>/dev/null | head -40
echo ""
echo "=== label schema (pra foto como label/evidence?) ==="
grep -nE "'evidence'|evidence|'image'|def piece_|image_block|def render_image" "$B" 2>/dev/null | head -30
echo ""
echo "=== python / cv disponivel no WSL ==="
python3 -c "import cv2; print('opencv', cv2.__version__)" 2>&1 | head -1
python3 -c "import mediapipe; print('mediapipe ok')" 2>&1 | head -1
which ffmpeg
echo ""
echo "=== haar cascade disponivel? ==="
python3 -c "import cv2,os; p=cv2.data.haarcascades; print(p); print(os.listdir(p)[:5])" 2>&1 | head -5
