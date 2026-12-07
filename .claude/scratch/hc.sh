export PATH=$HOME/.local/bin:$PATH
O=/mnt/c/Users/Felipe/AppData/Local/Temp/claude/fa4057870eb174d1/6771c9ab-e62a-424c-8367-5b41f68aeb05/scratchpad
cd /tmp && uv run --no-project --with pillow-heif --with pillow python -c "
import pillow_heif; from PIL import Image, ImageOps; pillow_heif.register_heif_opener()
im=ImageOps.exif_transpose(Image.open('/mnt/c/Users/Felipe/Downloads/IMG_9067 (1).HEIC')).convert('RGB'); print(im.size); im.thumbnail((1200,1200)); im.save('$O/cli.jpg',quality=92)" 2>&1 | tail -2
