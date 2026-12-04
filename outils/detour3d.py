"""Détourage d'une image 3D sur fond blanc ou gris clair, sans abîmer la toque ni les gants blancs.
Usage : python3 outils/detour3d.py image.jpg sortie.png [seuil_contour=6]
Le fond = zone claire, peu colorée et SANS contour, reliée aux bords de l'image.
(numpy + PIL seulement)"""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFilter
src, dst = sys.argv[1], sys.argv[2]
gthr = float(sys.argv[3]) if len(sys.argv) > 3 else 6
im = Image.open(src).convert("RGB")
a = np.asarray(im).astype(np.float32)
gray = np.asarray(im.convert("L").filter(ImageFilter.GaussianBlur(1))).astype(np.float32)
gx = np.zeros_like(gray); gy = np.zeros_like(gray)
gx[:, 1:-1] = (gray[:, 2:] - gray[:, :-2]) / 2
gy[1:-1] = (gray[2:] - gray[:-2]) / 2
grad = np.hypot(gx, gy)
sat = a.max(-1) - a.min(-1)
cand = (a.mean(-1) > 190) & (sat < 20) & (grad < gthr)
m = Image.fromarray((cand * 255).astype(np.uint8)).copy()
h, w = cand.shape
for x in range(0, w, 4):
    for y in (0, h - 1):
        if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
for y in range(0, h, 4):
    for x in (0, w - 1):
        if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
bg = Image.fromarray(((np.asarray(m) == 128) * 255).astype(np.uint8))
bg = bg.filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.MinFilter(3))   # fermer les petits trous du fond
fg = Image.eval(bg, lambda v: 255 - v)
fg = fg.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))   # enlever les poussières
alpha = fg.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.0))
out = im.convert("RGBA"); out.putalpha(alpha)
out = out.crop(out.getbbox()); out.save(dst); print(dst, out.size)
