import numpy as np, wave
sr = 44100

def whoosh(dur, f0, f1, peak=0.45, seed=1):
    rng = np.random.default_rng(seed)
    n = int(sr * dur)
    t = np.arange(n) / sr
    x = rng.standard_normal(n)
    fc = f0 * (f1 / f0) ** (t / dur)  # sweeping centre frequency
    q = 1.2
    lp = bp = 0.0
    y = np.empty(n)
    for i in range(n):
        f = 2 * np.sin(np.pi * fc[i] / sr)
        hp = x[i] - lp - q * bp
        bp += f * hp
        lp += f * bp
        y[i] = bp
    pk = int(n * peak)
    env = np.concatenate([np.linspace(0, 1, pk) ** 2, np.linspace(1, 0, n - pk) ** 1.6])
    y *= env
    y /= np.max(np.abs(y))
    return (y * 0.9 * 32767).astype(np.int16)

def save(name, y):
    w = wave.open(name, 'wb')
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes(y.tobytes()); w.close()

save('whoosh_normal.wav', whoosh(0.45, 300, 3000))
save('whoosh_rapide_aigu.wav', whoosh(0.30, 800, 5000, seed=2))
save('whoosh_lent_grave.wav', whoosh(0.70, 200, 1500, peak=0.5, seed=3))
