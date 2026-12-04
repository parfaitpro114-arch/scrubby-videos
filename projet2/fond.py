"""Étape 1 : plans de cuisine recalés sur la voix, avec miroir en alternance."""
import subprocess, os
SRC = "source.mp4"; TMP = "tmp"; W, H, FPS = 1080, 1920, 30
os.makedirs(TMP, exist_ok=True)
END = 74.4
# (début voix, fin voix, début source, fin source, miroir, zoom)
# miroir => zoom 1.55 calé en bas : enlève les boîtes avec du texte en haut (pas de texte à l'envers)
SEG = [
 (0.0, 9.0, 0.0, 7.0, False, 0),     # accroche : résultat, cuillère
 (9.0, 13.85, 7.3, 8.3, False, 1),   # bloc de beurre (zoom lent)
 (13.85, 17.1, 8.4, 12.0, True, 0),  # chocolat cassé avec rage
 (17.1, 21.4, 13.4, 16.9, False, 0), # fondu, on mélange, ça brille
 (21.4, 24.65, 17.0, 20.3, True, 0), # farine tamisée, sucre
 (24.65, 27.5, 51.0, 54.2, False, 0),# enregistre : le résultat
 (27.5, 30.0, 20.4, 22.6, True, 0),  # œufs
 (30.0, 32.0, 22.6, 25.9, False, 0), # sel
 (32.0, 34.6, 26.0, 28.9, True, 0),  # on fouette
 (34.6, 36.85, 29.0, 30.3, False, 1),# deux ramequins
 (36.85, 40.25, 30.4, 33.2, True, 0),# pantoufles / moitié de pâte
 (40.25, 42.6, 33.4, 35.0, False, 0),# pot de pâte à tartiner (texte : pas de miroir)
 (42.6, 45.1, 35.0, 37.1, False, 0), # cuillère de crème
 (45.1, 49.9, 37.2, 40.9, True, 0),  # miettes / on recouvre
 (49.9, 53.1, 41.0, 44.6, False, 0), # on tape sur la table
 (53.1, 57.45, 44.6, 47.4, False, 1), # 12 min / sieste
 (57.45, 62.7, 47.5, 52.3, False, 0),# déco, voilà le travail
 (62.7, 67.3, 52.3, 56.5, False, 0), # partager / toilettes
 (67.3, 70.6, 56.5, 61.0, True, 0),  # partage
 (70.6, END, 3.3, 7.0, False, 1),    # abonne-toi
]
parts = []
for i, (v0, v1, s0, s1, mir, zoom) in enumerate(SEG):
    out = f"{TMP}/seg{i:02d}.mp4"; d = v1 - v0
    f = d / (s1 - s0)
    vf = f"setpts={f:.4f}*(PTS-STARTPTS),scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
    if mir:
        vf += f",scale={int(W*1.55)}:{int(H*1.55)},crop={W}:{H}:(iw-{W})/2:ih-{H},hflip"
    if zoom:
        n = int(d * FPS)
        vf += f",scale={W*2}:{H*2},zoompan=z='1+0.15*on/{n}':x='iw/2-iw/zoom/2':y='ih*0.55-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s0),"-t",str(s1-s0+0.2),"-i",SRC,"-an","-vf",vf,
        "-t",f"{d:.3f}","-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",out],check=True)
    parts.append(out)
open(f"{TMP}/concat.txt","w").writelines(f"file 'seg{i:02d}.mp4'\n" for i in range(len(parts)))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/concat.txt","-c","copy",f"{TMP}/fond.mp4"],check=True)
print("fond ok")
