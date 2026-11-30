"""Synthesised SFX for the Vortex promo, placed on their measured PEAK (not their start).
Writes assets/audio/sfx.wav (48 kHz stereo, same length as the video)."""
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt

SR = 48000
TOTAL = 52.5 + 0.3
rng = np.random.default_rng(42)

def t(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], btype="band", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, btype="high", fs=SR, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, btype="low", fs=SR, output="sos"), x)
def env(n, a, d):
    x = np.arange(n) / SR
    return np.minimum(1, x / max(a, 1e-4)) * np.exp(-np.maximum(0, x - a) / d)
def norm(x, peak=0.9): return x / (np.max(np.abs(x)) + 1e-9) * peak

def tick():
    x = t(0.05); return norm(np.sin(2 * np.pi * 2600 * x) * env(len(x), 0.001, 0.008) + 0.3 * hp(rng.standard_normal(len(x)), 4000) * env(len(x), 0.0005, 0.003))
def key():
    x = t(0.07); n = rng.standard_normal(len(x))
    s = bp(n, 1800, 6000) * env(len(x), 0.0008, 0.012) + 0.6 * np.sin(2 * np.pi * (140 + rng.uniform(-20, 20)) * x) * env(len(x), 0.001, 0.018)
    return norm(s)
def click():
    x = t(0.08); n = rng.standard_normal(len(x))
    s = hp(n, 2500) * env(len(x), 0.0004, 0.004) + 0.8 * np.sin(2 * np.pi * 1300 * x) * env(len(x), 0.0005, 0.012)
    s2 = np.zeros_like(s); o = int(0.045 * SR); s2[o:] = 0.5 * s[: len(s) - o]
    return norm(s + s2)
def pop(f0=900, f1=280, d=0.12):
    x = t(d); f = f1 + (f0 - f1) * np.exp(-x / 0.02)
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(x), 0.002, d / 3.5))
def blip():
    x = t(0.12); f = 1300 + 900 * np.minimum(1, x / 0.05)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.4 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR)
    return norm(s * env(len(x), 0.003, 0.03))
def whoosh(d=0.5, peak=0.6, lo=300, hi=4000):
    x = t(d); n = rng.standard_normal(len(x)); pk = peak * d
    e = np.where(x < pk, (x / pk) ** 2.2, np.exp(-(x - pk) / (0.18 * d)))
    out = np.zeros_like(x); seg = 2048
    for i in range(0, len(x), seg):  # swept band-pass
        c = lo + (hi - lo) * (e[min(i, len(e) - 1)] ** 0.8)
        out[i:i + seg] = bp(n[i:i + seg], max(80, c * 0.5), min(20000, c * 1.6), 1)
    return norm(lp(out, 9000) * e)
def shimmer():
    x = t(0.9); s = np.zeros_like(x)
    for k in range(9):
        f = 2400 + rng.uniform(0, 4200); st = rng.uniform(0, 0.35)
        s += np.sin(2 * np.pi * f * x) * env(len(x), 0.004, 0.12) * (x >= st) * np.roll(np.ones_like(x), 0)
    return norm(s * env(len(x), 0.08, 0.35))
def bell(freqs, d=0.6, dec=0.18):
    x = t(d); s = np.zeros_like(x)
    for i, f in enumerate(freqs):
        s += np.sin(2 * np.pi * f * x) * (0.7 ** i) + 0.25 * np.sin(2 * np.pi * f * 2.76 * x) * np.exp(-x / 0.05)
    return norm(s * env(len(x), 0.002, dec))
def notif():
    a = bell([1318.5], 0.28, 0.07); b = bell([1975.5], 0.4, 0.1)
    s = np.zeros(int(0.5 * SR)); s[: len(a)] += a; o = int(0.075 * SR); s[o:o + len(b)] += b
    return norm(s)
def success():
    s = np.zeros(int(0.9 * SR))
    for i, f in enumerate([1046.5, 1318.5, 1568, 2093]):
        b = bell([f], 0.6, 0.14); o = int(i * 0.07 * SR); s[o:o + len(b)] += b * (0.8 + 0.1 * i)
    return norm(s)
def zap():
    x = t(0.32); f = 500 + 2600 * (x / x[-1]) ** 1.5
    return norm(np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * x / x[-1]) ** 2 * 0.6 + 0.2 * bp(rng.standard_normal(len(x)), 3000, 8000) * np.sin(np.pi * x / x[-1]))
def swish():
    x = t(0.22); return norm(hp(rng.standard_normal(len(x)), 3000) * np.sin(np.pi * x / x[-1]) ** 3)
def impact():
    x = t(2.2); f = 42 + 70 * np.exp(-x / 0.06)
    boom = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.7)
    hit = lp(rng.standard_normal(len(x)), 2500) * env(len(x), 0.001, 0.05)
    return norm(boom + 0.5 * hit)
def drop():
    a = pop(1400, 350, 0.16); b = pop(180, 60, 0.25) * 0.8
    s = np.zeros(int(0.4 * SR)); s[: len(a)] += a; o = int(0.09 * SR); s[o:o + len(b)] += b
    return norm(s)

LIB = {
    "tick": tick, "key": key, "click": click, "pop": lambda: pop(), "pops": lambda: pop(1500, 650, 0.07),
    "blip": blip, "whs": lambda: whoosh(0.45, 0.55), "whb": lambda: whoosh(1.0, 0.86, 200, 6000),
    "swm": lambda: whoosh(0.28, 0.5, 800, 6000), "cam": lambda: whoosh(0.5, 0.6, 250, 3000),
    "rev": lambda: whoosh(0.7, 0.95, 300, 5000), "shim": shimmer, "notif": notif, "chime": lambda: bell([1568, 2349], 0.7, 0.16),
    "ding": lambda: bell([2093], 0.8, 0.2), "ok": success, "zap": zap, "swish": swish, "impact": impact, "drop": drop,
}

E = []  # (time, kind, dB, pan)
def ev(tt, k, db, pan=0.0): E.append((tt, k, db, pan))
# S1 hook
ev(1.9, "swish", -9); ev(3.97, "impact", -9); ev(3.97, "pop", -12)
for i in range(5): ev(4.78 + i * 0.07, "pops", -16)
ev(6.12, "whs", -15)
# S2 pay yourself first
ev(8.4, "swm", -17); ev(9.24, "pop", -12); ev(10.74, "ding", -11); ev(11.64, "click", -9); ev(12.95, "whs", -15)
# S3 cushion
for i in range(6): ev((15.8 + i * 0.09) if i < 3 else (16.12 + (i - 3) * 0.09), "pops", -15)
ev(16.82, "tick", -20); ev(19.62, "drop", -8); ev(19.64, "impact", -14); ev(20.25, "whs", -15)
# S4 consumer credit
ev(21.95, "whs", -14)
for i in range(9): ev(24.7 + 0.85 * (1 - (1 - i / 9) ** 2), "tick", -21)
ev(25.56, "blip", -12); ev(26.02, "swish", -10); ev(26.12, "swish", -11); ev(26.6, "whs", -15)
# S5 invest monthly
ev(28.45, "whs", -16)
for x in (30.12, 31.62, 35.72): ev(x, "pop", -14)
ev(34.2, "rev", -13); ev(34.24, "ok", -10); ev(37.12, "tick", -18); ev(37.87, "pop", -12); ev(39.3, "whs", -15)
# S6 income
for i in range(4): ev(41.12 + i * 0.32, "blip", -15)
ev(42.32, "whs", -15); ev(42.87, "pop", -15)
# S7 outro
ev(45.02, "impact", -11); ev(45.02, "pop", -13); ev(45.78, "swish", -11)
for x in (46.42, 46.97, 47.17): ev(x, "pops", -15)
ev(47.92, "pop", -11); ev(48.66, "click", -9); ev(49.17, "pop", -13); ev(49.32, "notif", -11)

N = int(TOTAL * SR)
out = np.zeros((N, 2))
cache = {}
for tt, k, db, pan in E:
    if k in ("key",) or k not in cache:
        s = LIB[k]()
        if k != "key": cache[k] = s
    else:
        s = cache[k]
    peak = int(np.argmax(np.abs(s)))  # align the measured peak to the event time
    i0 = int(tt * SR) - peak
    a, b = max(0, i0), min(N, i0 + len(s))
    if b <= a: continue
    seg = s[a - i0 : b - i0] * 10 ** (db / 20)
    out[a:b, 0] += seg * np.sqrt(0.5 * (1 - pan)) * 1.414
    out[a:b, 1] += seg * np.sqrt(0.5 * (1 + pan)) * 1.414
print("events", len(E), "peak", np.max(np.abs(out)))
out = np.tanh(out * 1.1) / 1.1
sf.write("assets/audio/sfx.wav", out.astype(np.float32), SR, subtype="PCM_16")
