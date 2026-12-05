"""Ajoute de petites pauses entre les étapes + un trou pour le gag sonore. Sortie : voix_finale.wav + voix_finale_stt.json"""
import json, subprocess
CUTS = [(9.2,0.45),(11.95,0.45),(20.78,0.45),(22.7,0.45),(25.43,0.45),(28.07,0.45),(30.98,0.45),
        (37.24,0.45),(40.6,0.45),(44.58,0.45),(47.0,0.45),(49.7,3.0)]  # (où couper, silence ajouté)
pts = [0] + [c for c,_ in CUTS] + [None]
parts = []; off = 0; offs = []
filt = []; labels = []
for i in range(len(pts)-1):
    a, b = pts[i], pts[i+1]
    trim = f"atrim={a}:{b}" if b else f"atrim={a}"
    delay = int((a+off)*1000)
    filt.append(f"[0:a]{trim},asetpts=N/SR/TB,afade=t=in:d=0.02,adelay={delay}|{delay}[p{i}]")
    labels.append(f"[p{i}]"); offs.append((a, b, off))
    if i < len(CUTS): off += CUTS[i][1]
f = ";".join(filt) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0:duration=longest[o]"
subprocess.run(["ffmpeg","-v","error","-y","-i","voix.wav","-filter_complex",f,"-map","[o]","-ar","44100","voix_finale.wav"],check=True)
d = json.load(open("voix_stt.json"))
for w in d["words"]:
    for a,b,o in offs:
        if w["start"] >= a and (b is None or w["start"] < b):
            w["start"] += o; w["end"] += o; break
json.dump(d, open("voix_finale_stt.json","w"), ensure_ascii=False)
print("décalage total", off)
