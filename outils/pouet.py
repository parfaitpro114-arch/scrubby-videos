"""Fabrique un klaxon de clown « pouet-pouet » (bruit absurde de fin). Usage : python3 outils/pouet.py sortie.wav"""
import sys, wave, numpy as np
SR = 44100
def honk(dur, f0):
    t = np.arange(int(SR*dur))/SR
    f = f0*(1+0.25*np.sin(np.pi*t/dur)) + 6*np.sin(2*np.pi*28*t)
    ph = 2*np.pi*np.cumsum(f)/SR
    s = sum(np.sign(np.sin(k*ph))*0.6/k for k in (1, 2, 3)) + 0.4*np.sin(ph)
    env = np.minimum(1, t/0.02)*np.minimum(1, (dur-t)/0.06)
    return s*env
gap = np.zeros(int(SR*0.08))
x = np.concatenate([honk(0.22, 330), gap, honk(0.38, 300)])
# adoucir un peu (passe-bas simple)
y = np.convolve(x, np.ones(6)/6, mode="same")
y = 0.8*y/np.abs(y).max()
with wave.open(sys.argv[1], "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((y*32767).astype(np.int16).tobytes())
print("ok", len(y)/SR)
