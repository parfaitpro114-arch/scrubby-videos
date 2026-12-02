import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGB")
w, h = im.size
# flood-fill white background from the borders only (keeps white hat/gloves/apron inside black outlines)
marker = (255, 0, 255)
work = im.copy()
for x in range(0, w, 8):
    for y in (0, h - 1):
        if sum(work.getpixel((x, y))) > 700: ImageDraw.floodfill(work, (x, y), marker, thresh=int(sys.argv[3]) if len(sys.argv)>3 else 40)
for y in range(0, h, 8):
    for x in (0, w - 1):
        if sum(work.getpixel((x, y))) > 700: ImageDraw.floodfill(work, (x, y), marker, thresh=int(sys.argv[3]) if len(sys.argv)>3 else 40)
a = np.array(work); bg = np.all(a == marker, axis=-1)
alpha = Image.fromarray(np.where(bg, 0, 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.8))
out = im.convert("RGBA"); out.putalpha(alpha)
out = out.crop(out.getbbox())
out.save(dst)
print(dst, out.size)
