"""Plans de cuisine recalés sur la voix. Consigne utilisateur : TOUTE la vidéo en miroir.
Zoom calé en bas sur chaque plan pour sortir du cadre le paquet de pain écrit (texte à l'envers sinon)."""
import subprocess, os, sys
SRC = "../sources/video4.mp4"; TMP = "tmp"; W, H, FPS = 1080, 1920, 30
END = 62.0
MZ = float(sys.argv[1]) if len(sys.argv) > 1 else 1.3
os.makedirs(TMP, exist_ok=True)
# (début voix, fin voix, début source, fin source, zoom lent)
SEG = [
 (0.0, 6.3, 0.0, 6.3, 0),      # accroche : le fromage qui file
 (6.3, 8.4, 6.4, 7.45, 1),     # pain de mie
 (8.4, 12.4, 7.5, 11.3, 0),    # retirer la croûte
 (12.4, 15.6, 11.4, 13.9, 0),  # beurrer
 (15.6, 17.0, 14.0, 15.0, 0),  # fromage
 (17.0, 18.6, 15.2, 16.5, 0),  # jambon
 (18.6, 19.8, 16.7, 17.9, 0),  # fromage encore
 (19.8, 22.1, 18.0, 20.6, 0),  # refermer
 (22.1, 24.8, 21.0, 23.9, 0),  # en faire quatre
 (24.8, 27.7, 4.0, 6.3, 1),    # enregistre : le résultat
 (27.7, 31.0, 30.0, 31.95, 0), # battre les œufs
 (31.0, 34.2, 32.0, 34.3, 0),  # chapelure
 (34.2, 37.2, 34.4, 36.95, 0), # tremper dans l'œuf
 (37.2, 41.1, 37.0, 40.4, 0),  # chapelure, appuyer
 (41.1, 44.8, 40.5, 42.9, 0),  # huile
 (44.8, 48.9, 43.0, 46.9, 0),  # frire
 (48.9, 51.9, 47.0, 48.45, 1), # égoutter, voilà le travail
 (51.9, 54.4, 50.5, 52.9, 0),  # écoute ce bruit
 (54.4, 56.6, 52.9, 55.0, 0),  # on ouvre (gag sonore)
 (56.6, END, 55.5, 60.0, 0),   # partage, abonne-toi
]
for i, (v0, v1, s0, s1, zoom) in enumerate(SEG):
    d = v1 - v0; f = d / (s1 - s0)
    vf = (f"setpts={f:.4f}*(PTS-STARTPTS),scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},"
          f"scale={int(W*MZ)}:{int(H*MZ)},crop={W}:{H}:(iw-{W})/2:ih-{H},hflip")
    if zoom:
        n = int(d*FPS)
        vf += f",scale={W*2}:{H*2},zoompan=z='1+0.12*on/{n}':x='iw/2-iw/zoom/2':y='ih*0.6-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
    subprocess.run(["ffmpeg","-v","error","-y","-ss",str(s0),"-t",str(s1-s0+0.2),"-i",SRC,"-an","-vf",vf,"-t",f"{d:.3f}",
        "-c:v","libx264","-preset","veryfast","-crf","17","-pix_fmt","yuv420p",f"{TMP}/seg{i:02d}.mp4"],check=True)
open(f"{TMP}/concat.txt","w").writelines(f"file 'seg{i:02d}.mp4'\n" for i in range(len(SEG)))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",f"{TMP}/concat.txt","-c","copy",f"{TMP}/fond.mp4"],check=True)
print("fond ok", MZ)
