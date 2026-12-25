"""Molduras de HUD por raca, desenhadas em pixel art (cada pixel vira 2x2 na tela)."""
import numpy as np, random, math, sys
from PIL import Image
M = 14                                                      # sobra em volta para espinhos, folhas e chifres
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
class Tela:
    def __init__(s, w, a, seed): s.W, s.H = w + 2 * M, a + 2 * M; s.w, s.h = w, a; s.a = np.zeros((s.H, s.W, 4), np.uint8); s.g = random.Random(seed)
    def p(s, x, y, c):
        x, y = int(x) + M, int(y) + M
        if 0 <= x < s.W and 0 <= y < s.H: s.a[y, x] = (*h(c), 255)
    def r(s, x, y, w, a, c):
        for j in range(int(a)):
            for i in range(int(w)): s.p(x + i, y + j, c)
    def linha(s, P, c, e=1):
        for (x0, y0), (x1, y1) in zip(P, P[1:]):
            n = int(max(abs(x1 - x0), abs(y1 - y0), 1))
            for k in range(n + 1): s.r(round(x0 + (x1 - x0) * k / n) - (e - 1) // 2, round(y0 + (y1 - y0) * k / n) - (e - 1) // 2, e, e, c)
    def disco(s, x, y, r, c):
        for j in range(-r, r + 1):
            for i in range(-r, r + 1):
                if i * i + j * j <= r * r + r * .6: s.p(x + i, y + j, c)
    def contorno(s, c="07080c"):
        o = s.a[..., 3] > 0; v = np.zeros_like(o); v[1:] |= o[:-1]; v[:-1] |= o[1:]; v[:, 1:] |= o[:, :-1]; v[:, :-1] |= o[:, 1:]; s.a[v & ~o] = (*h(c), 255)
    def cola(s, im, x, y):
        a = np.array(im); Y, X = np.where(a[..., 3] > 0)
        for j, i in zip(Y, X):
            if 0 <= y + j + M < s.H and 0 <= x + i + M < s.W: s.a[y + j + M, x + i + M] = a[j, i]
    def img(s): return Image.fromarray(s.a)
def rebite(t, x, y, C): t.r(x - 1, y - 1, 3, 3, C[0]); t.r(x - 1, y - 1, 2, 2, C[3]); t.p(x - 1, y - 1, C[4])
def lados(t): return (("c", t.w), ("b", t.w), ("e", t.h), ("d", t.h))
def pos(t, l, s, d): return {"c": (s, d), "b": (s, t.h - 1 - d), "e": (d, s), "d": (t.w - 1 - d, s)}[l]   # s: ao longo; d: para dentro
def chapa(t, x, y, w, a, C, g, sujo=.10):
    t.r(x, y, w, a, C[2])
    for j in range(a):
        for i in range(w):
            if g.random() < sujo: t.p(x + i, y + j, C[g.choice((1, 1, 3))])
    for _ in range(max(1, w * a // 90)): q, u = g.randrange(w), g.randrange(a); t.r(x + q, y + u, min(g.randrange(2, 6), w - q), min(2, a - u), C[g.choice((1, 3))])
    t.r(x, y, w, 1, C[4]); t.r(x, y, 1, a, C[3]); t.r(x, y + a - 1, w, 1, C[0]); t.r(x + w - 1, y, 1, a, C[1])
FER = "2a1a18 4a2c24 74432e 9c5f3a c98a55".split(); ACO = "1e2024 34383c 52585a 747c78 a3aca0".split(); PAU = "1c1210 271a15 33231b 3e2b20 4c3728".split()
def engrenagem(t, x, y, r, C):
    for k in range(8): a = k * math.pi / 4; t.r(round(x + math.cos(a) * r) - 1, round(y + math.sin(a) * r) - 1, 3, 3, C[2])
    t.disco(x, y, r, C[0]); t.disco(x, y, r - 1, C[2]); t.disco(x, y, r - 2, C[3]); t.disco(x, y, max(1, r - 4), C[1]); t.disco(x, y, 1, C[0]); t.p(x - r // 2, y - r // 2, C[4])
def goblin(t, e=8):
    g = t.g; y = 2
    while y < t.h - 2:                                       # tabuas
        a = min(g.randrange(9, 14), t.h - 2 - y); c = g.choice((1, 2, 2)); t.r(2, y, t.w - 4, a, PAU[c]); t.r(2, y + a - 1, t.w - 4, 1, PAU[0]); t.r(2, y, t.w - 4, 1, PAU[c + 1])
        for _ in range(t.w // 22): x = g.randrange(4, max(5, t.w - 18)); t.r(x, y + g.randrange(2, max(3, a - 2)), g.randrange(6, 16), 1, PAU[c - 1])
        y += a
    for l, N in lados(t):
        s = 0
        while s < N:
            q = min(g.randrange(16, 30), N - s); q = N - s if N - s - q < 10 else q; sai = g.randrange(0, 3); C = g.choice((FER, FER, FER, ACO)); x0, y0 = pos(t, l, s, -sai); x1, y1 = pos(t, l, s + q - 1, e - 1)
            if g.random() < .55:                              # espinho
                m = s + q // 2; n = g.randrange(5, 9)
                for k in range(n):
                    b = max(0, (n - k) // 3); [t.p(*pos(t, l, m + i, -sai - k - 1), ACO[4 if i <= 0 else 2]) for i in range(-b, b + 1)]
            chapa(t, min(x0, x1), min(y0, y1), abs(x1 - x0) + 1, abs(y1 - y0) + 1, C, g)
            for m in (3, q - 4):
                if q > 12: rebite(t, *pos(t, l, s + m, e // 2 - 1), C)
            s += q
    for x in (-2, t.w - 14):
        for y in (-2, t.h - 14): C = g.choice((ACO, FER)); chapa(t, x, y, 16, 16, C, g); [rebite(t, x + i, y + j, C) for i in (3, 12) for j in (3, 12)]
    for _ in range(2 + t.w // 120):                          # rachadura com brilho verde
        l = g.choice("cb"); s = g.randrange(20, max(21, t.w - 20)); P = [pos(t, l, s, 0)]
        for k in range(3): P.append(pos(t, l, s + g.randrange(-7, 8), 3 + k * 3))
        t.linha(P, "2f7a1c", 3); t.linha(P, "8dff4a")
    t.r(e, e, t.w - 2 * e, 1, "0e0908"); t.r(e, e, 1, t.h - 2 * e, "0e0908")
OURO = "4a2a12 8a5420 c98a2e f0bc4c fff0a8".split(); AZ = "101c38 18294f 21386a 2f5190 5c86c8".split()
def humano(t, e=9):
    for y in range(t.h):
        for x in range(t.w):
            q = (x % 16 - 8, y % 16 - 8); lo = abs(q[0]) + abs(q[1]); t.p(x, y, "1d315f" if lo in (6, 7) or lo == 1 else ("1a2b55" if y < t.h * .55 else "172549"))
    for d, c in enumerate((OURO[1], OURO[3], OURO[2], AZ[1], AZ[3], AZ[2], AZ[2], OURO[3], OURO[1])):
        for l, N in lados(t):
            k = c
            if l in "bd" and d in (1, 7): k = OURO[2]
            if l == "c" and d == 1: k = OURO[4]
            for s in range(d, N - d): t.p(*pos(t, l, s, d), k)
    for d in (9, 10): [t.p(*pos(t, l, s, d), "0f1a35") for l, N in lados(t) if l in "ce" for s in range(d, N - d)]
    def losango(x, y, r):
        for j in range(-r, r + 1):
            for i in range(-(r - abs(j)), r - abs(j) + 1): u = abs(i) + abs(j); t.p(x + i, y + j, OURO[0] if u == r else OURO[4] if i + j < -r // 2 else OURO[3] if i + j < 1 else OURO[2])
        [t.p(x + i, y + j, AZ[4] if i + j < 0 else AZ[3]) for i in (-1, 0, 1) for j in (-1, 0, 1) if abs(i) + abs(j) < 2 and r > 5]
    for x in (4, t.w - 5):
        for y in (4, t.h - 5):
            sx, sy = 1 if x < 9 else -1, 1 if y < 9 else -1
            for k in range(16): t.p(x + sx * (4 + k), y + sy * 6, OURO[3]); t.p(x + sx * 6, y + sy * (4 + k), OURO[3])
            t.disco(x + sx * 20, y + sy * 7, 2, OURO[2]); t.p(x + sx * 20 - 1, y + sy * 7 - 1, OURO[4]); losango(x, y, 9)
    if t.w > 90: losango(t.w // 2, 3, 6); losango(t.w // 2, t.h - 4, 6)
PRATA = "2c3a3c 5b7070 8fa6a4 c4d6d0 f4fff8".split(); FOL = "123a22 1f5e30 33893f 66b84c b2e070".split()
def folhinha(t, x, y, a, n):
    c, s = math.cos(a), math.sin(a)
    for u in range(n * 2):
        k = u / 2; b = 2.2 * math.sin(math.pi * min(1, (k + .6) / n)) * n / 7
        for v in range(-3, 4):
            if abs(v) <= b: t.p(round(x + c * k - s * v), round(y + s * k + c * v), FOL[1 if v > 0 else 3 if v < 0 else 4])
def elfo(t, e=7):
    g = t.g; f = [g.random() * 6 for _ in range(3)]
    for y in range(t.h):
        for x in range(t.w):
            v = math.sin((y + 2.5 * math.sin(x / 26 + f[0]) + 1.6 * math.sin(x / 11 + f[1])) * .95); t.p(x, y, "12301f" if v < -.72 else "1c4229" if v > .8 else "173825")
    for l, N in lados(t):
        for s in range(N):
            for d, c in ((0, PRATA[0]), (1, PRATA[3]), (2, PRATA[2]), (3, PRATA[0])): t.p(*pos(t, l, s, d), c)
        n = max(1, round(N / 34)); 
        for fase in (0, math.pi):                             # dois cipos trancados
            for q in range(N * 2): s = q / 2; d = 2 + 4.2 * math.sin(s / N * n * math.pi * 2 + fase); cima = math.cos(s / N * n * math.pi * 2 + fase) > 0; x, y = pos(t, l, round(s), round(d)); t.p(*pos(t, l, round(s), round(d) + 1), PRATA[0]); t.p(x, y, PRATA[4 if cima and not fase else 3 if not fase else 2])
        for k in range(n * 2):
            if g.random() < .6: s = (k + .5) * N / (n * 2); a = {"c": -1.57, "b": 1.57, "e": 3.14, "d": 0}[l] + g.uniform(-.9, .9); folhinha(t, *pos(t, l, round(s), -1), a, g.randrange(6, 10))
    for x in (0, t.w - 1):
        for y in (0, t.h - 1):
            sx, sy = 1 if x == 0 else -1, 1 if y == 0 else -1
            for k in range(40): a = k * .19; r = 9 - k * .19; t.r(round(x + sx * (7 + r * math.cos(a))), round(y + sy * (7 + r * math.sin(a))), 2, 2, PRATA[3 if k % 7 else 4])
            for a in (.2, .8, 1.4): folhinha(t, x + sx * 2, y + sy * 2, math.atan2(-sy * math.sin(a), -sx * math.cos(a)), 11)
    if t.w > 90:
        for y in (2, t.h - 3):
            for j in range(-6, 7):
                b = 4 - abs(j) * 2 // 3; [t.p(t.w // 2 + i, y + j, PRATA[3] if abs(i) == b or abs(j) == 6 else "eafff0" if i + j < -3 else "4fe08c" if i < 0 else "1c8a52") for i in range(-b, b + 1)]
PED = "1b1c20 33353b 4c4f55 6b6e72 92948f".split(); COB = "33190f 6a3820 a55c30 d58a4a f7c58a".split()
RUNAS = ("1000 1110 1010 1000 1000", "1010 1010 1110 1010 1010", "1100 1010 1100 1010 1010", "0100 1010 1010 1010 0000", "1000 1100 1010 1100 1000", "1010 0110 0100 0110 1010")
def runa(t, x, y, c, k):
    for j, l in enumerate(RUNAS[k % 6].split()): [t.p(x + i, y + j, c) for i, q in enumerate(l) if q == "1"]
def anao(t, e=10):
    g = t.g; t.r(0, 0, t.w, t.h, "24262b")
    for _ in range(t.w * t.h // 60): t.r(g.randrange(t.w - 3), g.randrange(t.h), g.randrange(1, 4), 1, g.choice(("212327", "282a30")))
    for _ in range(t.w * t.h // 3500):
        P = [(g.randrange(e, t.w - e), g.randrange(e, t.h - e))]
        for _ in range(3): P.append((P[-1][0] + g.randrange(-9, 10), P[-1][1] + g.randrange(-7, 8)))
        t.linha(P, "1b1c20")
    for l, N in lados(t):
        s = 0
        while s < N:
            q = min(g.randrange(18, 30), N - s); q = N - s if N - s - q < 9 else q; C = PED if g.random() < .7 else [PED[0], *PED[:4]]; x0, y0 = pos(t, l, s, 0); x1, y1 = pos(t, l, s + q - 1, e - 1); chapa(t, min(x0, x1), min(y0, y1), abs(x1 - x0) + 1, abs(y1 - y0) + 1, C, g, .07)
            if q > 15 and g.random() < .6: x, y = pos(t, l, s + q // 2, e // 2); runa(t, x - 1, y - 2, COB[3], g.randrange(6))
            s += q
    [t.p(*pos(t, l, s, e), "101114") for l, N in lados(t) if l in "ce" for s in range(e, N - e)]
    for x in (-3, t.w - 17):
        for y in (-3, t.h - 17):
            chapa(t, x, y, 20, 20, COB, g, .06); t.r(x + 4, y + 4, 12, 12, COB[0]); t.r(x + 5, y + 5, 11, 11, COB[2]); t.linha([(x + 7, y + 10), (x + 10, y + 7), (x + 13, y + 10), (x + 10, y + 13), (x + 7, y + 10)], COB[4]); [rebite(t, x + i, y + j, COB) for i in (2, 17) for j in (2, 17)]
    if t.w > 90:
        for y, sy in ((-3, 1), (t.h + 2, -1)):
            for j in range(13): b = 17 - j // 2; t.r(t.w // 2 - b, y + sy * j, 2 * b + 1, 1, COB[4 if j == 0 else 1 if j == 12 else 2]); t.p(t.w // 2 - b, y + sy * j, COB[3]); t.p(t.w // 2 + b, y + sy * j, COB[0])
            for k in (-8, 0, 8): runa(t, t.w // 2 + k - 1, y + sy * 6 - 2, COB[0], (k // 8 + 1) * (1 + t.w % 5) + t.w // 7)
PINTA = dict(goblin=goblin, humano=humano, elfo=elfo, anao=anao)
def painel(r, w, a, seed): t = Tela(w, a, seed); PINTA[r](t); t.contorno(); return t.img()
CASA = dict(goblin=(ACO, PAU[2], "b8ff6a"), humano=(OURO, AZ[2], "ffe98a"), elfo=(PRATA, "2a1c17", "9affc0"), anao=(["1b1c20", "4a3a34", "74594c", "9a7a66", "c9a88e"], "34363c", "ffc07a"))
def casa(r, w, a, sel, seed=3):
    C, f, br = CASA[r]; t = Tela(w, a, seed); g = t.g; t.r(0, 0, w, a, f); fr = tuple(max(0, int(v * .8)) for v in h(f)); fr = "%02x%02x%02x" % fr
    for _ in range(w * a // 40): t.r(g.randrange(3, w - 6), g.randrange(3, a - 3), 3, 1, fr)
    if sel: t.r(0, 0, w, a, dict(goblin="4b7a22", humano="3f74c4", elfo="2e8a55", anao="a85c28")[r])
    for d, cs in enumerate((2, 3, 1) if r != "humano" else (1, 4, 2)):
        for l, N in lados(t): [t.p(*pos(t, l, s, d), (br if sel and d < 2 else C[cs] if l in "ce" else C[max(0, cs - 1)])) for s in range(d, N - d)]
    [t.p(*pos(t, l, s, 3), "0b0c10") for l, N in lados(t) if l in "ce" for s in range(3, N - 3)]
    if min(w, a) > 24:
        for x in (2, w - 3):
            for y in (2, a - 3): rebite(t, x, y, C) if r != "elfo" else t.disco(x, y, 2, "2fae6a")
    t.contorno(); return t.img().crop((M - 1, M - 1, M + w + 1, M + a + 1))
if __name__ == "__main__":
    S = Image.new("RGB", (1860, 1240), (62, 112, 66)); y = 10
    for r in PINTA:
        x = 10
        for w, a in ((215, 46), (90, 46), (175, 64), (180, 120)): i = painel(r, w, a, w); i = i.resize((i.width * 2, i.height * 2), 0); S.paste(i, (x, y), i); x += i.width + 6
        for sel in (0, 1): i = casa(r, 56, 64, sel); i = i.resize((i.width * 2, i.height * 2), 0); S.paste(i, (x, y + 20 + sel * 140), i)
        y += 305
    S.save("ver_t.png")
