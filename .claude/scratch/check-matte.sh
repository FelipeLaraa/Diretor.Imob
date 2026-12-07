#!/bin/bash
export PATH="$HOME/.local/bin:$PATH"
E="$HOME/.local/share/editonny/engine"
echo "=== modelo ONNX ==="
find "$E" -name "selfie_multiclass_256x256.onnx" 2>/dev/null | head;
find "$E" -path "*assets/models*" -name "*.onnx" 2>/dev/null
echo "=== libs no venv do engine ==="
uv run --directory "$E" python - <<'PY' 2>&1 | tail -20
try:
    import onnxruntime as ort; print("onnxruntime", ort.__version__)
except Exception as e: print("onnxruntime FALTA:", e)
try:
    import cv2; print("cv2", cv2.__version__)
except Exception as e: print("cv2 FALTA:", e)
try:
    import numpy; print("numpy", numpy.__version__)
except Exception as e: print("numpy FALTA:", e)
PY
echo "=== matte --check (readiness) ==="
uv run --directory "$E" python "$E/helpers/matte.py" --check 2>&1 | tail -8
echo "FIM"
