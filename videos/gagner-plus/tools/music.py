"""Procedural lo-fi hip-hop bed, 92 BPM, deterministic. -> assets/audio/music.wav"""
import numpy as np, soundfile as sf
SR = 48000; BPM = 92; BEAT = 60 / BPM; TOTAL = 57.0
N = int(SR * (TOTAL + 1)); L = np.zeros(N); R = np.zeros(N)
rng = np.random.default_rng(9)
def t(n): return np.arange(n) / SR
def add(s, st, g=1.0, pan=0.0):
    i = int(st * SR); j = min(N, i + len(s))
    if i >= N or j <= i: return
    L[i:j] += s[: j - i] * g * (1 - max(0, pan)); R[i:j] += s[: j - i] * g * (1 + min(0, pan))
def lp(x, a):
    y = np.zeros_like(x); v = 0.0
    for k in range(len(x)): v += a * (x[k] - v); y[k] = v
    return y
def kick():
    x = t(int(0.4 * SR)); f = 48 + 90 * np.exp(-x / 0.04)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-x / 0.18)
def snare():
    x = t(int(0.25 * SR)); n = rng.standard_normal(len(x))
    return (n - lp(n, 0.2)) * np.exp(-x / 0.07) * 0.45 + np.sin(2 * np.pi * 190 * x) * np.exp(-x / 0.05) * 0.3
def hat():
    x = t(int(0.06 * SR)); n = rng.standard_normal(len(x)); return (n - lp(n, 0.5)) * np.exp(-x / 0.015) * 0.22
def midi(m): return 440 * 2 ** ((m - 69) / 12)
def keys(ms, d):
    x = t(int(d * SR)); s = np.zeros_like(x)
    for m in ms:
        f = midi(m); s += np.sin(2 * np.pi * f * x) * np.exp(-x / 1.2) + 0.3 * np.sin(2 * np.pi * 2 * f * x) * np.exp(-x / 0.4)
    trem = 1 + 0.08 * np.sin(2 * np.pi * 4.5 * x)
    return s / len(ms) * trem * np.minimum(1, x / 0.01) * 0.35
def bass(m, d):
    x = t(int(d * SR)); return np.sin(2 * np.pi * midi(m) * x) * np.exp(-x / 0.6) * np.minimum(1, x / 0.01) * 0.55
prog = [(53, [65, 69, 72, 76]), (52, [64, 67, 71, 74]), (50, [62, 65, 69, 72]), (48, [60, 64, 67, 71])]
bars = int(TOTAL / (4 * BEAT)) + 1
for b in range(bars):
    b0 = b * 4 * BEAT; root, ch = prog[b % 4]
    add(keys(ch, 4 * BEAT + 0.5), b0, 0.9, 0.0)
    add(bass(root - 12, 2 * BEAT), b0, 0.9); add(bass(root - 12, 1.5 * BEAT), b0 + 2.5 * BEAT, 0.7)
    if b >= 1:
        for k in range(4):
            tb = b0 + k * BEAT
            if k in (0, 2): add(kick(), tb + (0.5 * BEAT if k == 2 and b % 2 else 0), 0.8)
            if k in (1, 3): add(snare(), tb + 0.02, 0.7)
            for e in range(2): add(hat(), tb + e * BEAT / 2 + (0.06 if e else 0), 0.6 if e else 0.4, 0.3)
mix = np.stack([L, R], 1)[: int(TOTAL * SR)]
fo = int(2.0 * SR); mix[-fo:] *= np.linspace(1, 0, fo)[:, None]
mix = np.tanh(mix * 1.1); mix /= np.max(np.abs(mix)) / 0.85
sf.write("assets/audio/music.wav", mix.astype(np.float32), SR, subtype="PCM_16"); print("music ok")
