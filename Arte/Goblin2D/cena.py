"""Cena de luta do goblin 2D, 320x180 nativo, ampliada 6x sem suavizar. Uso: cena.py [foto]"""
import math, sys, random, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageFont, ImageDraw
import goblin as g; from goblin import Quadro, poli, cone, oval, h, G, K, W, H, OX, OY, P as PAL
from anima import pose, DUR
LW, LH, FPS, PASSO = 320, 180, 30, 2; ALVO = (222, 118); FOGO = (262, 76); rn = np.random.default_rng(5); YY, XX = np.mgrid[0:LH, 0:LW]
def ruido(e, sem):
    r = np.random.default_rng(sem).random((LH // e + 3, LW // e + 3)); y, x = YY / e, XX / e; i, j = y.astype(int), x.astype(int); u, v = y - i, x - j; u, v = u * u * (3 - 2 * u), v * v * (3 - 2 * v)
    return (r[i, j] * (1 - u) + r[i + 1, j] * u) * (1 - v) + (r[i, j + 1] * (1 - u) + r[i + 1, j + 1] * u) * v
def fundo():
    T = np.array(h("3a2c34 4a363a 5c4440 6e5246 7e6250")); n = ruido(26, 1) * .55 + ruido(9, 2) * .3 + ruido(3, 3) * .15; a = T[np.clip((n * 6.4 - .9).astype(int), 0, 4)].astype(float)
    gm = ruido(34, 7) * .6 + ruido(10, 8) * .4 + np.clip(np.hypot((XX - 165) / 175, (YY - 112) / 74) - .62, 0, 1) * .75 > .62; Gc = np.array(h("16323a 1e4640 2c5e44 467c48 6e9c50"))
    ord_ = np.argwhere(gm); a[gm] = Gc[1]
    for y, x in sorted(ord_[rn.random(len(ord_)) < .30].tolist()):                   # tufos: laminas de 2 a 4 pixels, claras na ponta
        t = 1 + int(ruido_g[y, x] * 2.6)
        for k in range(rn.integers(2, 5)):
            yy, xx = y - k, x + (k // 2) * (1 if (x * 7 + y) % 2 else -1)
            if 0 <= yy < LH and 0 <= xx < LW: a[yy, xx] = Gc[min(t + (k > 1), 4)]
    # circulo de pedra gasto
    dx, dy = (XX - 160) / 1., (YY - 116) / .56; r = np.hypot(dx, dy) + (ruido(5, 4) - .5) * 2.4; an = np.arctan2(dy, dx) / (2 * math.pi) % 1; Pd = np.array(h("30303e 4c4c5c 68687a 868696 a8a8b0"))
    for r0, r1, n, f in ((0, 17, 1, 0), (18.5, 40, 8, .06), (41.5, 62, 14, .0), (63.5, 84, 20, .02)):
        s = (an * n + f) % 1; bl = ((an * n + f) % n).astype(int); m = (r >= r0) & (r < r1); fr = np.minimum(s, 1 - s) * 2 * math.pi * np.maximum(r, 1) / n < .9 if n > 1 else r < 0; falta = np.isin(bl, [3, 11]) & (r0 > 60)
        t = 1.7 + (np.random.default_rng(int(r0)).random(n + 1)[bl] - .5) * 1.1 + (ruido(7, 5) - .5) * 2.0; borda = np.minimum(r - r0, s * 2 * math.pi * r / n if n > 1 else r) < 1.6; t = t + (borda & (dy < 0)) * .9 - (r1 - r < 1.6) * (dy > 0) * .9
        a[m & ~falta] = Pd[np.clip(t, 1, 4).astype(int)][m & ~falta]; a[m & fr & ~falta] = Pd[0]
    a[(np.abs(r - 17.7) < .9) | (np.abs(r - 40.7) < .9) | (np.abs(r - 62.7) < .8)] = Pd[0]; a[(np.abs(r - 84.8) < 1)] = (30, 26, 36)
    v = (np.abs(np.abs(dx) + np.abs(dy) - 9) < 1.3) | (np.hypot(dx, dy) < 2.6); a[v] = Pd[0]
    for _ in range(60):
        y, x = rn.integers(70, LH), rn.integers(0, LW)
        if gm[y, x] and r[y, x] > 88: c = h("e8d070 d86850 90b0e8")[rn.integers(3)]; a[y, x] = c; a[max(y - 1, 0), x] = c
    return a
ruido_g = ruido(12, 9)
def borda():                                                        # rochedos e mata em volta, desenhados por blocos
    q = np.zeros((LH, LW, 4), np.uint8); R = np.array(h("1c1830 2c2842 443c58 645870 8c7c88")); rr = random.Random(4); bl = []
    for i in range(26): x = i * 13 + rr.randint(-4, 4); bl += [(x, 14 + rr.randint(-6, 8) + (0 if 40 < x < 280 else 16), rr.randint(11, 17)), (x + 6, rr.randint(-6, 6), 15)]
    for i in range(9): bl += [(rr.randint(-6, 8), 44 + i * 17, rr.randint(10, 15)), (LW - rr.randint(-6, 8), 50 + i * 17, rr.randint(10, 15))]
    for x, y, t in sorted(bl, key=lambda b: b[1]):
        d = np.maximum(np.abs(XX - x) / t + np.abs(YY - y) / t * .38, np.abs(YY - y) / (t * .95)) + (ruido(4, x % 17 + 20) - .5) * .28; m = d < 1; l = 2.1 - (XX - x) / t * .9 - (YY - y) / t * 1.5 + (ruido(5, y % 13 + 40) - .5) * 1.8; q[m, :3] = R[np.clip(l, 0, 4).astype(int)][m]; q[m & (d > .88), :3] = (14, 10, 24); q[m, 3] = 255
    return q
def boneco(ang, flash):                                             # alvo de treino
    q = Quadro(); a = G(ang); M = h("3a2028 66382c 98603c c89458 ecc888"); Pa = h("5a3a2c 8c6434 c09444 e4c468 fcec9c"); r = lambda x, y: (x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a))
    q.pinta(poli([(-9, -1), (9, -1), (7, 2), (-7, 2)]), M, 2, -.2); q.pinta(cone((0, 0), r(0, -40), 2.2, 2), M, 2.4); q.pinta(cone(r(-15, -24), r(15, -25), 1.9, 1.9), M, 2.2)
    for x in (-14, 14): q.pinta(poli([r(x - 3, -27.5), r(x + 3, -27.5), r(x + 4, -22), r(x + 1, -19), r(x - 1, -21), r(x - 4, -19)]), Pa, 2)
    q.pinta(poli([r(-7, -31), r(7, -31), r(8, -20), r(6, -10), r(3, -7), r(0, -9), r(-4, -6), r(-7, -10), r(-8, -20)]), Pa, 5); q.traco(r(-8, -17), r(8, -17), M[0]); q.traco(r(-8, -16), r(8, -16), M[2])
    for x, y in ((-4, -26), (-2, -13), (3, -22), (5, -13), (0, -28)): q.traco(r(x, y), r(x + .5, y + 3), Pa[1])
    q.pinta(oval(*r(0, -37), 7, 7.4, a), h("4c3438 7c5a4c b08c68 dcc090 f4e4b8"), 5); q.traco(r(-6, -31.5), r(6, -31.5), PAL["pano"][2]); q.traco(r(-6, -32.4), r(6, -32.4), PAL["pano"][1])
    for x in (-4, 2): q.traco(r(x, -39.5), r(x + 2, -37.5), K); q.traco(r(x + 2, -39.5), r(x, -37.5), K)
    q.traco(r(-3, -34.5), r(4, -34.5), K); [q.traco(r(x, -35.2), r(x, -33.8), K) for x in (-2, 1, 3)]
    if flash: m = q.a[..., 3] > 0; q.a[m & ~(q.a[..., :3] == K).all(-1), :3] = (255, 250, 236)
    return q.a
# ---------------------------------------------------------------- roteiro: (acao, inicio, x0, x1, lado)
R, t = [], 0.
def add(n, d, x0, x1=None, lado=1): 
    global t; R.append((n, t, t + d, x0, x0 if x1 is None else x1, lado)); t += d
B = 164
add("correr", 1.68, -34, 119); add("correr", .5, 119, B); add("parado", 2.2, B); add("atacar", 1.5, B); add("parado", .55, B); add("atacar", 1.35, B); add("atacar", 1.35, B); add("parado", 1.65, B); add("correr", 1.12, B, 62, -1); add("parado", 2.2, 62, None, 1); add("correr", 1.12, 62, B); add("atacar", 1.35, B); add("parado", 1.1, B); add("morrer", 2.9, B)
FIM = t
def simula():
    pt = [[[-34 - i * 2.4, 90.] for i in range(7)] for _ in range(2)]; an = [q[:] if 0 else [p[:] for p in q] for q in pt]; sa = [0.] * 4; sv = [0.] * 4; hx0 = None; out = []; golpes = []; lado0 = 1; par = 0; tt = 0
    for f in range(int(FIM * FPS)):
        if par: par -= 1; out.append(dict(out[-1], par=True, f=f)); continue           # parada no impacto
        n, a, b, x0, x1, lado = next((r for r in R if r[1] <= tt < r[2]), R[-1]); u = (tt - a) / (b - a); q = math.floor((tt - a) * FPS / PASSO) * PASSO / FPS; d = DUR[n]; p = pose(n, (q / d) % 1 if n in ("parado", "correr") else min(q / (min(b - a, 1.6)), 1))
        X = x0 + (x1 - x0) * u + p["x"] * lado; Y = 118 + p["y"]
        if n == "atacar" and any(a + k * (b - a) <= tt < a + k * (b - a) + 1 / FPS for k in (.492,)): golpes.append(f); par = 4
        a_ = G(p["incl"]); s = lambda x, y: (x * math.cos(a_) - y * math.sin(a_), x * math.sin(a_) + y * math.cos(a_)); ch = [s(-4.6, -p["comp"] + .6), s(-3.2, -p["comp"] + 1.6)]
        for k in range(2):
            A = (X + lado * (p["hx"] + ch[k][0]), Y + p["hy"] + ch[k][1]); c, o = pt[k], an[k]
            for _ in range(2):
                for i in range(1, 7): vx, vy = (c[i][0] - o[i][0]) * .90, (c[i][1] - o[i][1]) * .90; o[i][:] = c[i]; c[i][0] += vx - lado * (.10 + .05 * math.sin(tt * 5 + i * .8 + k)); c[i][1] += vy + .10 + .10 * math.sin(tt * 7.5 - i * .95 + k * 1.7)
                c[0][:] = A
                for _ in range(5):
                    for i in range(1, 7):
                        dx, dy = c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1]; L = math.hypot(dx, dy) or 1; e = (L - (2.7, 2.2)[k]) / L; w = 1 if i == 1 else .6; c[i][0] -= dx * e * w; c[i][1] -= dy * e * w
                        if i > 1: c[i - 1][0] += dx * e * .4; c[i - 1][1] += dy * e * .4
                        c[i][1] = min(c[i][1], 117)
        xx = X + lado * p["hx"]; vx = 0 if hx0 is None or lado != lado0 else (xx - hx0) * lado; hx0 = xx; lado0 = lado
        for i in range(4): alvo = max(-1.1, min(1.1, -vx * .16 * (1 - i * .08) + (.12 * math.sin(tt * 11 + i)) * (abs(vx) > .5))); sv[i] = sv[i] * .80 + (alvo - sa[i]) * .22; sa[i] += sv[i]
        if f % PASSO == 0 or not out: loc = [[((q_[0] - X) * lado, q_[1] - Y) for q_ in c] for c in pt]; st = dict(p=p, pano=loc, saia=sa[:], X=round(X), Y=round(Y), lado=lado, acao=n)
        out.append(dict(st, f=f, par=False)); tt += 1 / FPS
        if tt >= FIM: break
    return out, golpes
def des(s): return g.desenha(s["p"], s["pano"], s["saia"])
def luz(f, brilho):                                                 # fogueira + lua, em degraus com pontilhado
    b = np.array([[0, 2], [3, 1]])[YY % 2, XX % 2] / 4 - .375; d = np.hypot(XX - FOGO[0], (YY - FOGO[1]) * 1.55); fo = np.clip(1 - d / (168 + 5 * math.sin(f * .31) + 3 * math.sin(f * .83)), 0, 1) ** 1.25; lu = np.clip(1 - np.hypot(XX - 92, (YY - 112) * 1.35) / 150, 0, 1) ** 1.1
    fo, lu = [np.clip(np.floor(v * 9 + b) / 9, 0, 1)[..., None] for v in (fo, lu)]; l = np.array((.26, .23, .42)) + fo * np.array((1.35, .80, .30)) + lu * np.array((.42, .66, .86)); 
    if brilho: l = l + np.clip(1 - np.hypot(XX - ALVO[0], (YY - 95) * 1.2) / 80, 0, 1)[..., None] * np.array((.9, .7, .35)) * brilho
    return l
def cola(T, a, x, y, L, lado=1, alfa=None):
    a = a[:, ::-1] if lado < 0 else a; ox = OX if lado > 0 else W - 1 - OX; x0, y0 = x - ox, y - OY; X0, Y0, X1, Y1 = max(x0, 0), max(y0, 0), min(x0 + W, LW), min(y0 + H, LH)
    if X1 <= X0 or Y1 <= Y0: return
    c = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; m = c[..., 3] > 0; T[Y0:Y1, X0:X1][m] = np.minimum(c[..., :3] * L, 255)[m]
def sombra(T, a, x, y, lado, forca=.52):                            # silhueta deitada, para longe do fogo
    a = a[:, ::-1] if lado < 0 else a; ox = OX if lado > 0 else W - 1 - OX; m = a[..., 3] > 0; q, p = np.where(m); al = OY - q; dx = (x - FOGO[0]) / max(40, abs(x - FOGO[0])) ; sx = (x + (p - ox) + al * dx * .75).astype(int); sy = (118 + al * .22 + 0).astype(int); M = np.zeros((LH, LW), bool)
    for e in (0, 1): k = (sx + e >= 0) & (sx + e < LW) & (sy < LH); M[sy[k], sx[k] + e] = True
    M |= ((XX - x) / 14) ** 2 + ((YY - 118.5) / 4) ** 2 < 1; T[M] = T[M] * (1 - forca) + np.array((22, 12, 40)) * forca * .5
def main():
    foto = len(sys.argv) > 1; S, golpes = simula(); print("quadros", len(S), "golpes", golpes, flush=True); ch, uni = {}, []
    for s in S:
        k = id(s["p"]); 
        if k not in ch: ch[k] = len(uni); uni.append(s)
    if foto: usa = {ch[id(S[i]["p"])] for i in map(int, sys.argv[2:])}; D = {i: des(uni[i]) for i in usa}
    else:
        with ProcessPoolExecutor(5) as ex: D = dict(enumerate(ex.map(des, uni, chunksize=8)))
    F, Bo = fundo(), borda(); bon = {}; rr = random.Random(3); fagulha = []; vaga = [(rr.uniform(10, 310), rr.uniform(40, 170), rr.random() * 6.3) for _ in range(16)]; po = []; fonte = ImageFont.truetype("../Isometrico/hud/fonte/jersey10_Jersey10-Regular.ttf", 20)
    ff = None if foto else subprocess.Popen(f'ffmpeg -y -v error -f rawvideo -pix_fmt rgb24 -s {LW}x{LH} -r {FPS} -i - -vf scale=1920:1080:flags=neighbor -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -movflags +faststart goblin2d.mp4', shell=True, stdin=subprocess.PIPE)
    for f, s in enumerate(S):
        ug = max([x for x in golpes if x <= f], default=-999); dt = f - ug; ang = 0 if dt > 45 or ug < 0 else round(22 * math.exp(-dt / 11) * math.cos(max(0, dt - 4) * .55)); fl = 0 <= dt < 3
        if dt == 0: 
            for _ in range(26): a = rr.uniform(-2.6, .9); v = rr.uniform(1, 4.2); fagulha.append([ALVO[0] - 6, 97, v * math.cos(a), v * math.sin(a) - .6, rr.randint(8, 20), rr.choice(((255, 246, 190), (255, 190, 80), (236, 196, 100)))])
        if s["acao"] == "correr" and f % 5 == 0: po.append([s["X"] - 6 * s["lado"], 118, 0])
        if s["acao"] == "atacar" and dt == 6: po += [[s["X"] + k, 118, 0] for k in (-9, 10)]
        fagulha = [[x + vx, min(y + vy, 122), vx * .93, vy + .22, n - 1, c] for x, y, vx, vy, n, c in fagulha if n > 0]; po = [[x, y - .25, n + 1] for x, y, n in po if n < 14]
        if foto and str(f) not in sys.argv[2:]: continue
        L = luz(f, max(0, 1 - dt / 6) if ug >= 0 else 0); T = F.copy(); a = D[ch[id(s["p"])]]; k = (ang, fl)
        if k not in bon: bon[k] = boneco(ang, fl)
        corpo = a.copy(); br = (corpo[..., 0] == 255) & (corpo[..., 2] > 50) & np.isin(corpo[..., 1], (150, 226, 255)) ; semr = a.copy(); semr[br] = 0
        sombra(T, bon[k], *ALVO, 1); sombra(T, semr, s["X"], s["Y"], s["lado"]); T = np.minimum(T * L, 255); bm = Bo[..., 3] > 0; T[bm] = np.minimum(Bo[..., :3] * L * .8, 255)[bm]
        # fogueira
        fx, fy = FOGO; q = f // 3
        for i in range(9): X_ = fx - 9 + i * 2; T[fy + 1 + (i in (0, 8)) * -1:fy + 4, X_:X_ + 3] = h("40364c 5c5068 80707c")[(i * 7) % 3]
        for cor, w, al in (((214, 60, 24), 7, 21), ((255, 138, 36), 5, 15), ((255, 214, 92), 3, 10), ((255, 250, 214), 2, 5)):
            for j in range(al): l = w * (1 - (j / al) ** 1.4) * (1 + .22 * math.sin(q * 2.1 + j * .9)); c = fx + math.sin(q * 1.3 + j * .55) * j * .13; T[fy - j, int(c - l):int(c + l) + 1] = cor
        for i in range(12): u = (f * .013 + i * .083) % 1; X_, Y_ = int(fx + math.sin(i * 5 + u * 7) * (4 + u * 13)), int(fy - 12 - u * 56); T[max(Y_, 0), X_] = (255, 170, 70) if u < .6 else (190, 70, 40)
        for x, y, n in po:
            r = 1.2 + n * .28; m = np.hypot(XX - x, (YY - y) * 1.3) < r; m &= (n < 8) | ((XX + YY) % 2 == 0); T[m] = (np.array((196, 170, 150)) * L)[m]
        amb = lambda x: np.clip(np.array((.60, .60, .74)) + np.array((.52, .33, .10)) * max(0, 1 - abs(x - FOGO[0]) / 190) + np.array((.12, .20, .28)) * max(0, 1 - abs(x - 92) / 150), 0, 1.16)
        cola(T, bon[k], *ALVO, amb(ALVO[0]) if not fl else 1); cola(T, semr, s["X"], s["Y"], amb(s["X"]), s["lado"]); so = a.copy(); so[~br] = 0; cola(T, so, s["X"], s["Y"], 1, s["lado"])
        for x, y, vx, vy, n, c in fagulha: X_, Y_ = int(x), int(y); T[max(Y_, 0):Y_ + 1 + (n > 9), max(X_, 0):X_ + 1 + (n > 9)] = c
        if 0 <= dt < 7:                                             # estrela do impacto
            r = (5, 13, 17, 15, 11, 7, 4)[dt]; cx, cy = ALVO[0] - 5, 96; X_, Y_ = np.abs(XX - cx), np.abs(YY - cy); m = (X_ * Y_ < r * .55) & (X_ + Y_ < r) | (np.abs(X_ - Y_) < 1) & (X_ < r * .42); T[m] = (255, 255, 236) if dt < 4 else (255, 200, 90)
        for x, y, ph in vaga:
            X_, Y_ = int(x + math.sin(f * .02 + ph) * 9), int(y + math.sin(f * .031 + ph * 2) * 6)
            if math.sin(f * .07 + ph * 3) > .1 and 0 <= X_ < LW and 0 <= Y_ < LH: T[Y_, X_] = (216, 255, 150)
        if 0 <= dt < 26:
            n = str((27, 31, 34, 49)[golpes.index(ug) % 4]); y = int(66 - 12 * math.sin(min(dt / 9, 1) * 1.57)); I = Image.new("L", (LW, LH)); ImageDraw.Draw(I).text((ALVO[0] - 7, y), n, font=fonte, fill=255); m = np.array(I) > 128; b = m.copy()
            for e in ((0, 1), (0, -1), (1, 1), (1, -1)): b |= np.roll(m, e[1], e[0])
            T[b] = K; T[m] = (255, 236, 130) if dt > 2 else (255, 255, 255)
        z = (0, 0) if dt > 7 or ug < 0 else ((2, -1), (-2, 1), (2, 1), (-1, -1), (1, 0), (-1, 0), (1, 0), (0, 0))[dt]; T = np.roll(T, z, (1, 0)).astype(np.uint8)
        if foto: Image.fromarray(T).resize((960, 540), 0).save(f"c{f}.png")
        else: ff.stdin.write(T.tobytes())
    if ff: ff.stdin.close(); print("ffmpeg", ff.wait())
if __name__ == "__main__": main()
