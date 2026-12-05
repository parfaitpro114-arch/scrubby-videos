"""Fabrique un « boïng » de dessin animé (ressort). Usage : python3 outils/boing.py sortie.wav"""
import sys, wave, numpy as np
SR = 44100; dur = 0.9
t = np.arange(int(SR*dur))/SR
f = 180 + 260*np.exp(-t*2.5) + 40*np.sin(2*np.pi*14*t)*np.exp(-t*2)
ph = 2*np.pi*np.cumsum(f)/SR
s = np.sin(ph) + 0.35*np.sin(2*ph) + 0.15*np.sin(3*ph)
env = np.minimum(1, t/0.01)*np.exp(-t*3.2)
y = s*env; y = 0.85*y/np.abs(y).max()
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y*32767).astype(np.int16).tobytes())
print("ok")
