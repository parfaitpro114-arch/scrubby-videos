"""Détourage d'une image sur fond bleu uni (#0000FF).
Usage : python3 outils/detour_bleu.py image.jpg sortie.png"""
import sys, numpy as np
from PIL import Image, ImageFilter
im = Image.open(sys.argv[1]).convert("RGB")
a = np.asarray(im).astype(np.float32)
r, g, b = a[..., 0], a[..., 1], a[..., 2]
blue = b - np.maximum(r, g)            # « quantité de bleu » en trop
alpha = np.clip(1 - (blue - 40) / 80, 0, 1)   # >120 : fond ; <40 : perso
# enlever le reflet bleu sur les bords (despill)
lim = np.maximum(r, g)
a[..., 2] = np.where(b > lim, lim + (b - lim) * 0.3, b)
al = Image.fromarray((alpha * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(0.7))
out = Image.fromarray(a.clip(0, 255).astype(np.uint8)).convert("RGBA"); out.putalpha(al)
out = out.crop(out.getbbox()); out.save(sys.argv[2]); print(sys.argv[2], out.size)
