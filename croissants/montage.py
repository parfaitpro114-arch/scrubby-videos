"""Montage de la vidéo « croissants frits » avec Scrubby.

Entrées : vidéo source, voix off accélérée, transcription mot par mot,
poses détourées, effets sonores. Sortie : video_croissants_v1.mp4 (1080x1920).
"""
import json, math, os, subprocess, shutil
from PIL import Image, ImageDraw, ImageFont

BASE = "/home/user/test-goeland"
WORK = f"{BASE}/croissants"
SRC = "/tmp/claude-0/-home-user/3ec369e1-4c36-583d-b1c6-a008249d04de/scratchpad/vid3/v.mp4"
TMP = f"{WORK}/tmp"
W, H, FPS = 1080, 1920, 30
VOICE = f"{WORK}/voix_rapide.wav"
VOICE_LEN = 64.57
END = 65.6
os.makedirs(TMP, exist_ok=True)

def run(cmd):
    subprocess.run(cmd, check=True)

# ---------------------------------------------------------------- 1. plans de cuisine
# (début voix, fin voix, début source, fin source) : chaque plan est étiré/accéléré
SEGMENTS = [
    (0.0, 6.0, 0.0, 6.0),     # accroche : résultat final
    (6.0, 8.7, 55.0, 57.7),   # « l'huile, je connais »
    (8.7, 15.3, 7.0, 12.0),   # lait + levure
    (15.3, 23.1, 12.0, 20.0), # sucre, œufs, farine, batteur
    (23.1, 27.4, 20.0, 25.5), # sel, beurre, pétrir
    (27.4, 34.4, 29.2, 32.4), # pâte levée (ralenti)
    (34.4, 37.1, 32.4, 39.0), # dégazer, étaler (accéléré)
    (37.1, 41.2, 39.0, 46.5), # triangles, rouler
    (41.2, 43.6, 46.5, 48.7), # papier cuisson
    (43.6, 46.3, 50.5, 52.3), # croissants levés (on saute le texte « Repos 20 min »)
    (46.3, 53.6, 51.0, 61.0), # friture
    (53.6, 60.2, 61.0, 67.0), # sucre, chocolat, ketchup
    (60.2, END, 66.5, 71.0),  # « regarde-moi ça » + abonne-toi
]
parts = []
for i, (v0, v1, s0, s1) in enumerate(SEGMENTS):
    out = f"{TMP}/seg{i:02d}.mp4"
    factor = (v1 - v0) / (s1 - s0)
    vf = (f"setpts={factor:.4f}*(PTS-STARTPTS),"
          f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}")
    if (v0, v1) == (27.4, 34.4):  # pâte levée : zoom lent pour le gag « facture d'électricité »
        vf += f",zoompan=z='min(1+on/400,1.25)':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={W}x{H}:fps={FPS}"
    run(["ffmpeg", "-v", "error", "-y", "-ss", str(s0), "-t", str(s1 - s0), "-i", SRC,
         "-an", "-vf", vf, "-t", f"{v1 - v0:.3f}", "-c:v", "libx264", "-preset", "veryfast",
         "-crf", "18", "-pix_fmt", "yuv420p", out])
    parts.append(out)
with open(f"{TMP}/concat.txt", "w") as f:
    f.writelines(f"file '{p}'\n" for p in parts)
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/concat.txt",
     "-c", "copy", f"{TMP}/fond.mp4"])

# ---------------------------------------------------------------- 2. Scrubby animé
IMG = f"{BASE}/images"
poses = {
    "coucou": Image.open(f"{IMG}/scrubby_reference_detoure.png").convert("RGBA"),
    "clin": Image.open(f"{IMG}/scrubby_clin_oeil_detoure.png").convert("RGBA"),
}
CH_H = 700  # hauteur du personnage à l'écran (~1/3 de l'écran + débord en bas)
for k, im in poses.items():
    poses[k] = im.resize((int(im.width * CH_H / im.height), CH_H), Image.LANCZOS)

# (début, pose, côté, miroir, émote)
TIMELINE = [
    (0.0, "coucou", "R", False, None),
    (6.0, "clin", "L", False, None),
    (8.7, "coucou", "R", False, None),
    (15.3, "clin", "L", False, "muscle"),
    (23.1, "coucou", "R", False, None),
    (27.4, "clin", "L", False, None),
    (31.2, "coucou", "R", False, "choc"),
    (34.4, "clin", "L", False, None),
    (37.1, "coucou", "R", False, None),
    (41.2, "clin", "L", False, "zzz"),
    (46.3, "coucou", "R", False, "charbon"),
    (53.6, "clin", "L", False, "doute"),
    (60.2, "coucou", "R", False, "coeur"),
    (61.1, "clin", "L", False, None),
]
EMOTE_AT = {"muscle": 21.5, "choc": 32.8, "zzz": 45.1, "charbon": 52.7, "doute": 58.1, "coeur": 60.2}
FONT_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def emote_layer(kind, t_rel, box):
    """Petits dessins originaux au-dessus du personnage (pas d'emoji)."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    x0, y0, x1, y1 = box
    cx, top = (x0 + x1) // 2, y0
    pop = min(1.0, t_rel / 0.15)
    size = int(110 * (0.6 + 0.4 * pop))
    f = ImageFont.truetype(FONT_B, size)
    def txt(s, x, y, fill):
        d.text((x, y), s, font=f, fill=fill, stroke_width=8, stroke_fill="black", anchor="mm")
    if kind == "choc":
        txt("!!", cx + 150, top + 40, (255, 60, 60))
    elif kind == "doute":
        txt("?", cx + 160, top + 30, (255, 220, 40))
    elif kind == "zzz":
        for j, s in enumerate("Zzz"):
            yy = top + 40 - j * 70 - int(20 * math.sin(t_rel * 3 + j))
            d.text((cx + 120 + j * 55, yy), s, font=ImageFont.truetype(FONT_B, 90 - j * 15),
                   fill=(180, 220, 255), stroke_width=6, stroke_fill="black", anchor="mm")
    elif kind == "muscle":
        for j in range(3):
            ang = t_rel * 4 + j * 2.1
            sx, sy = cx + int(170 * math.cos(ang)), top + 60 + int(50 * math.sin(ang))
            d.regular_polygon((sx, sy, 28), 4, rotation=45, fill=(255, 230, 60), outline="black", width=4)
    elif kind == "charbon":
        for j in range(4):
            r = 25 + j * 8
            yy = top + 30 - int((t_rel * 120 + j * 60) % 220)
            d.ellipse((cx - 120 + j * 60 - r, yy - r, cx - 120 + j * 60 + r, yy + r), fill=(60, 60, 60, 200))
    elif kind == "coeur":
        for j in range(3):
            yy = top + 40 - int((t_rel * 150 + j * 80) % 260)
            xx = cx - 120 + j * 120
            s = 34
            d.ellipse((xx - s, yy - s, xx, yy), fill=(255, 70, 110), outline="black", width=4)
            d.ellipse((xx, yy - s, xx + s, yy), fill=(255, 70, 110), outline="black", width=4)
            d.polygon([(xx - s + 2, yy - s // 2 + 6), (xx + s - 2, yy - s // 2 + 6), (xx, yy + s)], fill=(255, 70, 110))
    return layer

FR = f"{TMP}/perso"
shutil.rmtree(FR, ignore_errors=True)
os.makedirs(FR)
n_frames = int(END * FPS)
blank = Image.new("RGBA", (W, H), (0, 0, 0, 0))
for fi in range(n_frames):
    t = fi / FPS
    idx = max(i for i, e in enumerate(TIMELINE) if e[0] <= t)
    start, pose, side, mirror, emote = TIMELINE[idx]
    im = poses[pose]
    if side == "L":
        im = im.transpose(Image.FLIP_LEFT_RIGHT) if mirror else im
    dt = t - start
    # entrée : glissement depuis le bord en 0,2 s avec un petit rebond
    k = min(1.0, dt / 0.2)
    ease = 1 - (1 - k) ** 3
    bounce = 1.0 + 0.06 * math.sin(min(1.0, dt / 0.35) * math.pi)
    sc = bounce
    imw, imh = int(im.width * sc), int(im.height * sc)
    img = im.resize((imw, imh), Image.BILINEAR) if sc != 1 else im
    final_x = W - imw + 30 if side == "R" else -30
    off_x = W + 20 if side == "R" else -imw - 20
    x = int(off_x + (final_x - off_x) * ease)
    y = H - imh + 60  # pieds légèrement sous le bord, comme la vidéo de référence
    # léger « respiration » pour que le perso ne soit jamais figé
    y += int(6 * math.sin(t * 2.2))
    emote_t = EMOTE_AT.get(emote)
    if emote == "choc" and emote_t and 0 <= t - emote_t < 0.6:
        x += int(14 * math.sin((t - emote_t) * 60))  # tremblement
    frame = blank.copy()
    frame.paste(img, (x, y), img)
    if emote_t is not None and t >= emote_t:
        frame.alpha_composite(emote_layer(emote, t - emote_t, (x, y, x + imw, y + imh)))
    frame.save(f"{FR}/{fi:05d}.png", compress_level=1)

# ---------------------------------------------------------------- 3. sous-titres mot par mot
words = [w for w in json.load(open(f"{WORK}/voix_stt.json"))["words"] if w["type"] == "word"]
HIGHLIGHT = {"FRITS", "RIEN.", "ÉPONGE.", "MUSCLES.", "D'ÉLECTRICITÉ.", "JAMAIS.", "CHARBON.", "KETCHUP,", "PSYCHOPATHE.", "ÇA."}
def ts(s):
    h = int(s // 3600); m = int(s % 3600 // 60); sec = s % 60
    return f"{h}:{m:02d}:{sec:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
       "[V4+ Styles]",
       "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
       "Style: Mot,DejaVu Sans,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,-1,0,0,0,100,100,2,0,1,9,4,5,40,40,0,1",
       "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
for i, w in enumerate(words):
    s = w["start"]
    e = words[i + 1]["start"] if i + 1 < len(words) else min(w["end"] + 0.4, END)
    e = max(e, s + 0.12)
    word = w["text"].upper()
    color = r"{\c&H00D5FF&}" if word in HIGHLIGHT else ""  # jaune sur les mots-chocs
    pop = r"{\fscx80\fscy80\t(0,80,\fscx108\fscy108)\t(80,140,\fscx100\fscy100)}"
    ass.append(f"Dialogue: 0,{ts(s)},{ts(e)},Mot,,0,0,0,,{{\\pos({W // 2},{int(H * 0.42)})}}{pop}{color}{word}")
open(f"{TMP}/mots.ass", "w").write("\n".join(ass))

# ---------------------------------------------------------------- 4. effets sonores
S = f"{WORK}/sfx"
SFX = [  # (temps, fichier, volume)
    (0.05, "bloop", 0.8), (5.15, "cash", 0.7), (6.0, "whoosh", 0.6), (8.7, "whoosh", 0.6),
    (15.3, "whoosh", 0.6), (21.5, "pop", 0.6), (23.1, "whoosh", 0.6), (27.4, "whoosh", 0.6),
    (30.1, "click", 0.9), (31.2, "whoosh", 0.6), (32.7, "suspense", 0.8), (34.4, "whoosh", 0.6),
    (37.1, "whoosh", 0.6), (41.2, "whoosh", 0.6), (46.3, "whoosh", 0.6), (52.6, "hit", 0.8),
    (53.6, "whoosh", 0.6), (58.0, "suspense", 0.8), (59.4, "riser", 0.5), (60.65, "boom", 0.7),
    (61.1, "whoosh", 0.6), (61.15, "click", 0.9),
]
inputs = ["-i", VOICE]
chains = []
for j, (t0, name, vol) in enumerate(SFX):
    inputs += ["-i", f"{S}/{name}.wav"]
    ms = int(t0 * 1000)
    chains.append(f"[{j + 1}:a]volume={vol},adelay={ms}|{ms}[s{j}]")
mix = "[0:a]" + "".join(f"[s{j}]" for j in range(len(SFX)))
filt = ";".join(chains) + f";{mix}amix=inputs={len(SFX) + 1}:normalize=0:duration=first,apad=whole_dur={END},atrim=0:{END},alimiter=limit=0.95[a]"
run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", filt, "-map", "[a]", "-ar", "44100", f"{TMP}/audio.wav"])

# ---------------------------------------------------------------- 5. assemblage final
out = f"{WORK}/video_croissants_v1.mp4"
run(["ffmpeg", "-v", "error", "-y", "-i", f"{TMP}/fond.mp4",
     "-framerate", str(FPS), "-i", f"{FR}/%05d.png", "-i", f"{TMP}/audio.wav",
     "-filter_complex", f"[0:v][1:v]overlay=0:0:format=auto,ass={TMP}/mots.ass[v]",
     "-map", "[v]", "-map", "2:a", "-t", str(END),
     "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
     "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])
print("OK", out)
