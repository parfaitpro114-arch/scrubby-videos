"""Étape 1 : plans de cuisine recalés sur la voix, avec miroir en alternance."""
import subprocess, os
SRC = "../sources/reference_voix_douce.mp4"; TMP = "tmp"; W, H, FPS = 1080, 1920, 30
os.makedirs(TMP, exist_ok=True)
END = 76.4
# (début voix, fin voix, début source, fin source, miroir, zoom)
# miroir => zoom 1.55 calé en bas : enlève les boîtes avec du texte en haut (pas de texte à l'envers)
SEG = [
 (0.0, 6.6, 0.0, 7.3, False, 0),     # accroche : cookie coulant
 (6.6, 10.45, 7.5, 9.4, False, 1),   # saladier, beurre
 (10.45, 12.4, 9.5, 10.4, True, 0),  # cassonade
 (12.4, 14.0, 10.4, 11.3, False, 0), # sucre vanillé (sachet : pas de miroir)
 (14.0, 18.6, 11.4, 14.9, True, 0),  # spatule, aiguilles d'une montre
 (18.6, 22.0, 15.0, 17.5, False, 0), # œuf
 (22.0, 24.0, 17.5, 20.8, True, 0),  # fouetter
 (24.0, 27.0, 21.0, 24.6, False, 0), # farine, sel
 (27.0, 29.7, 59.5, 62.5, False, 0), # enregistre : le résultat
 (29.7, 34.6, 24.8, 30.0, True, 0),  # mélange à la main, gants
 (34.6, 37.7, 30.0, 32.9, False, 0), # pépites
 (37.7, 41.4, 33.0, 37.4, True, 0),  # deux boules
 (41.4, 44.3, 37.5, 39.9, False, 0), # étaler dans les ramequins
 (44.3, 49.8, 40.0, 42.5, True, 1),  # Nutella, salaire du chef
 (49.8, 53.2, 42.5, 44.9, False, 0), # refermer
 (53.2, 55.4, 45.0, 48.0, True, 0),  # décorer
 (55.4, 60.5, 50.4, 54.9, False, 0), # brochette de concombre
 (60.5, 62.8, 48.0, 49.9, True, 0),  # au four
 (62.8, 65.8, 55.0, 56.9, False, 1), # cuit, doré
 (65.8, 72.2, 56.9, 63.4, False, 0), # voilà, bruit croustillant, pouet
 (72.2, END, 63.5, 71.5, False, 0),  # partage, abonne-toi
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
