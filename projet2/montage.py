"""Étapes 2 à 5 : Scrubby animé, sous-titres mot par mot, effets sonores, assemblage.
(L'étape 1, les plans de cuisine, est dans fond.py.)"""
import json, math, os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, END = 1080, 1920, 30, 74.4
TMP = "tmp"; VOICE = "voix_finale.wav"; SFXD = "../sfx/decoupes"
def run(c): subprocess.run(c, check=True)

# ---------- poses
CH_H = 720
P = {n: Image.open(f"poses_detourees/{n}.png").convert("RGBA") for n in
     ["choque","chuchote","colere","evier","fatigue","fouette","mange","mefiant","muscles","pleure","pointe","pouce","rit","verse"]}
P["coucou"] = Image.open("poses_detourees/coucou.png").convert("RGBA")
for k, im in P.items():
    h = CH_H if k != "evier" else 620
    P[k] = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

# (début, pose, côté, émote, moment de l'émote)
TL = [
 (0.0,"choque","R","choc",0.25), (1.70,"pointe","R",None,0),(6.66,"pouce","L","etoiles",7.9),
 (9.10,"coucou","R",None,0),(11.78,"chuchote","R",None,0),
 (13.94,"colere","L","colere",15.7),
 (17.22,"fouette","R",None,0),(18.88,"pouce","R",None,0),(20.62,"rit","R",None,0),
 (21.58,"mefiant","L","doute",22.2),
 (24.78,"pointe","R",None,0),
 (27.64,"coucou","L",None,0),(28.92,"choque","L","doute",29.24),
 (30.12,"coucou","R",None,0),(31.72,"fouette","R","colere",32.06),
 (34.74,"mefiant","L","doute",36.1),(36.88,"rit","L",None,0),
 (40.36,"verse","R",None,0),(42.70,"muscles","R","etoiles",43.5),(46.30,"pleure","R",None,0),
 (48.40,"coucou","L",None,0),(49.94,"colere","L",None,0),(51.80,"choque","L","choc",51.8),
 (53.22,"fatigue","R",None,0),(54.98,"evier","R","zzz",56.0),
 (57.54,"verse","L",None,0),(60.92,"pouce","L","etoiles",61.3),
 (62.84,"coucou","R",None,0),(64.70,"mange","R","coeur",65.0),
 (67.44,"pointe","L",None,0),(71.38,"rit","L",None,0),
]
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
def emote_layer(kind, t, box):
    L = Image.new("RGBA", (W, H), (0,0,0,0)); d = ImageDraw.Draw(L)
    x0,y0,x1,y1 = box; cx, top = (x0+x1)//2, y0
    pop = min(1.0, t/0.15); f = ImageFont.truetype(FONT_B, int(120*(0.6+0.4*pop)))
    def txt(s,x,y,fill):
        x = max(110, min(W-110, x))
        d.text((x,y), s, font=f, fill=fill, stroke_width=9, stroke_fill="black", anchor="mm")
    if kind == "choc": txt("!!", cx+170, top+60, (255,60,60))
    elif kind == "doute": txt("?", cx+170, top+50, (255,220,40))
    elif kind == "zzz":
        for j,s in enumerate("Zzz"):
            yy = top+20-j*70-int(20*math.sin(t*3+j))
            d.text((min(W-80,cx+130+j*55),yy), s, font=ImageFont.truetype(FONT_B,95-j*15),
                   fill=(180,220,255), stroke_width=6, stroke_fill="black", anchor="mm")
    elif kind == "colere":
        for j in range(3):
            yy = top+30-int((t*160+j*50)%160); xx = cx-90+j*90
            d.line([(xx,yy+40),(xx-12,yy+20),(xx+12,yy),(xx,yy-20)], fill=(235,40,40), width=12, joint="curve")
        txt("#!", cx+170, top+60, (235,40,40))
    elif kind == "etoiles":
        for j in range(4):
            ang = t*4+j*1.57
            sx, sy = cx+int(190*math.cos(ang)), top+90+int(60*math.sin(ang))
            d.regular_polygon((sx,sy,30), 4, rotation=45, fill=(255,230,60), outline="black", width=4)
    elif kind == "coeur":
        for j in range(3):
            yy = top+60-int((t*150+j*80)%260); xx = cx-120+j*120; s = 36
            d.ellipse((xx-s,yy-s,xx,yy), fill=(255,70,110), outline="black", width=4)
            d.ellipse((xx,yy-s,xx+s,yy), fill=(255,70,110), outline="black", width=4)
            d.polygon([(xx-s+2,yy-s//2+6),(xx+s-2,yy-s//2+6),(xx,yy+s)], fill=(255,70,110))
    return L

FR = f"{TMP}/perso"; shutil.rmtree(FR, ignore_errors=True); os.makedirs(FR)
blank = Image.new("RGBA", (W,H), (0,0,0,0))
for fi in range(int(END*FPS)):
    t = fi/FPS
    idx = max(i for i,e in enumerate(TL) if e[0] <= t)
    start, pose, side, emote, et = TL[idx]
    prev_side = TL[idx-1][2] if idx else None
    im = P[pose]
    if side == "L": im = im.transpose(Image.FLIP_LEFT_RIGHT)  # regarde vers le centre
    dt = t - start
    if side != prev_side:   # entrée en glissant (0,2 s)
        k = min(1.0, dt/0.2); ease = 1-(1-k)**3
        sc = 1.0 + 0.06*math.sin(min(1.0, dt/0.35)*math.pi)
    else:                   # même côté : petit « pop » de changement d'expression
        ease = 1.0; sc = 1.0 + 0.10*math.sin(min(1.0, dt/0.25)*math.pi)
    imw, imh = int(im.width*sc), int(im.height*sc)
    img = im.resize((imw,imh), Image.BILINEAR) if sc != 1 else im
    final_x = W-imw+40 if side == "R" else -40
    off_x = W+20 if side == "R" else -imw-20
    x = int(off_x + (final_x-off_x)*ease)
    y = H-imh+70 + int(6*math.sin(t*2.2))
    if emote == "choc" and 0 <= t-et < 0.6: x += int(14*math.sin((t-et)*60))
    if emote == "colere" and t >= et: x += int(5*math.sin(t*50))
    frame = blank.copy(); frame.paste(img, (x,y), img)
    if emote and t >= et: frame.alpha_composite(emote_layer(emote, t-et, (x,y,x+imw,y+imh)))
    frame.save(f"{FR}/{fi:05d}.png", compress_level=1)
print("perso ok")

# ---------- sous-titres
words = [w for w in json.load(open("voix_finale_stt.json"))["words"] if w["type"] == "word"]
FIX = {"NON,": "NAN,", "?": None}
HL = {"PSY","EUROS.","VOISIN,","RAGE","OR.","FARINÉE,","SUCRÉ.","PINGOUIN.","D'ÉLECTRICITÉ.","PANTOUFLES",
      "PAPY,","RICHE,","MIETTES","FRÈRE.","L'ÉVIER.","TRAVAIL.","TOILETTES.","LAVE-VAISSELLE.","3","100"}
def ts(s): return f"{int(s//3600)}:{int(s%3600//60):02d}:{s%60:05.2f}"
ass = ["[Script Info]","ScriptType: v4.00+",f"PlayResX: {W}",f"PlayResY: {H}","","[V4+ Styles]",
 "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
 "Style: Mot,DejaVu Sans,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,9,4,5,40,40,0,1",
 "","[Events]","Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
words = [w for w in words if w["text"].strip() != "?"]
for i,w in enumerate(words):
    s = w["start"]; e = words[i+1]["start"] if i+1 < len(words) else min(w["end"]+0.5, END)
    e = max(e, s+0.12); word = w["text"].upper(); word = FIX.get(word, word)
    if word == "RAMEQUIN" and s > 36: word = "RAMEQUIN ?"
    col = r"{\c&H00D5FF&}" if word in HL else ""
    pop = r"{\fscx80\fscy80\t(0,80,\fscx108\fscy108)\t(80,140,\fscx100\fscy100)}"
    ass.append(f"Dialogue: 0,{ts(s)},{ts(e)},Mot,,0,0,0,,{{\\pos({W//2},{int(H*0.42)})}}{pop}{col}{word}")
open(f"{TMP}/mots.ass","w").write("\n".join(ass))

# ---------- effets sonores
SFX = [(0.05,"bloop",0.8),(0.25,"hit",0.6),(8.1,"cash",0.7)]
for i,e in enumerate(TL[1:],1):
    SFX.append((e[0], "whoosh" if e[2] != TL[i-1][2] else "pop", 0.55))
SFX += [(15.7,"hit",0.7),(24.78,"click",0.9),(29.24,"suspense",0.7),(32.06,"hit",0.6),(36.1,"suspense",0.7),
        (43.9,"cash",0.6),(51.8,"boom",0.6),(56.0,"pop",0.5),(59.4,"riser",0.5),(61.2,"boom",0.7),
        (65.0,"pop",0.6),(67.76,"click",0.9),(68.58,"click",0.9),(69.7,"click",0.9)]
SFX.sort()
inp = ["-i", VOICE]; ch = []
for j,(t0,n,v) in enumerate(SFX):
    inp += ["-i", f"{SFXD}/{n}.wav"]; ms = int(t0*1000)
    ch.append(f"[{j+1}:a]volume={v},adelay={ms}|{ms}[s{j}]")
mix = "[0:a]" + "".join(f"[s{j}]" for j in range(len(SFX)))
filt = ";".join(ch) + f";{mix}amix=inputs={len(SFX)+1}:normalize=0:duration=longest,apad=whole_dur={END},atrim=0:{END},alimiter=limit=0.95[a]"
run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",filt,"-map","[a]","-ar","44100",f"{TMP}/audio.wav"])

# ---------- assemblage
out = "video_fondant_kinder.mp4"
run(["ffmpeg","-v","error","-y","-i",f"{TMP}/fond.mp4","-framerate",str(FPS),"-i",f"{FR}/%05d.png","-i",f"{TMP}/audio.wav",
     "-filter_complex",f"[0:v][1:v]overlay=0:0:format=auto,ass={TMP}/mots.ass[v]","-map","[v]","-map","2:a","-t",str(END),
     "-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart",out])
print("OK", out)
