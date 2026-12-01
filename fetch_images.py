#!/usr/bin/env python3
"""Downloads the existing kuraokaclinic.com images listed in images.txt and saves
optimised copies to ./img (photos -> WebP q82, flat graphics -> lossless WebP, logo/favicon kept as PNG).
Aspect ratios are never changed; images are only scaled down when wider than the max width."""
import io, sys, urllib.request
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).parent
BASE = "https://kuraokaclinic.com/wp-content/uploads/"
out = ROOT / "img"; out.mkdir(exist_ok=True)
fails = []
for line in (ROOT / "images.txt").read_text(encoding="utf-8").splitlines():
    if not line or line.startswith("#"): continue
    name, path, maxw, mode = line.split("|"); maxw = int(maxw)
    try:
        req = urllib.request.Request(BASE + path, headers={"User-Agent": "Mozilla/5.0 (site renewal image import)"})
        data = urllib.request.urlopen(req, timeout=60).read()
        if mode == "keep":
            (out / f"{name}.png").write_bytes(data); print("keep", name); continue
        im = Image.open(io.BytesIO(data))
        if maxw and im.width > maxw:
            im = im.resize((maxw, round(im.height * maxw / im.width)), Image.LANCZOS)
        if mode == "photo":
            im = im.convert("RGB"); im.save(out / f"{name}.webp", "WEBP", quality=82, method=6)
        else:
            im = im.convert("RGBA"); im.save(out / f"{name}.webp", "WEBP", lossless=True, method=6)
        print(mode, name, im.size, (out / f"{name}.webp").stat().st_size)
    except Exception as e:
        fails.append((name, str(e))); print("FAIL", name, e, file=sys.stderr)
if fails: sys.exit(f"{len(fails)} image(s) failed: {fails}")
