# Рисует иконки приложения для всех плотностей экрана Android.
import sys, os
from PIL import Image
src = Image.open(sys.argv[1]).convert("RGB")
res = sys.argv[2]
sizes = {"mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192}
for d, n in sizes.items():
    folder = os.path.join(res, f"mipmap-{d}")
    os.makedirs(folder, exist_ok=True)
    img = src.resize((n, n), Image.LANCZOS)
    for name in ("ic_launcher.png", "ic_launcher_round.png", "ic_launcher_foreground.png"):
        img.save(os.path.join(folder, name))
