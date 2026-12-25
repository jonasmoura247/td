"""Goblin 2D em pixel art, sem Blender. Cada quadro e desenhado de novo no tamanho real (1 pixel = 1 pixel): nada de girar pedaco pronto.
A cabeca e desenhada a mao, pixel por pixel; corpo, membros, orelhas e pano sao formas pintadas em 4 tons com linha escura entre as pecas."""
import math, numpy as np
from PIL import Image, ImageDraw
def edt(m):                                                         # distancia ate a borda da peca
    r = np.zeros(m.shape); q, p = np.where(m); y0, y1, x0, x1 = q.min(), q.max() + 1, p.min(), p.max() + 1; c = np.pad(m[y0:y1, x0:x1], 1); b = ~c & (np.roll(c, 1, 0) | np.roll(c, -1, 0) | np.roll(c, 1, 1) | np.roll(c, -1, 1)); by, bx = np.where(b); cy, cx = np.where(c)
    r[cy + y0 - 1, cx + x0 - 1] = np.sqrt(((cy[:, None] - by) ** 2 + (cx[:, None] - bx) ** 2).min(1)); return r
def gf(a, s):
    n = int(3 * s); k = np.exp(-np.arange(-n, n + 1) ** 2 / (2 * s * s)); k /= k.sum()
    for e in (0, 1): a = sum(w * np.roll(a, i - n, e) for i, w in enumerate(k))
    return a
W, H, OX, OY = 120, 96, 56, 84; S = 4                               # quadro, pe em (OX,OY), amostras por pixel
h = lambda s: [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in s.split()]
K = h("140a18")[0]
P = dict(pele=h("1d4034 2f6e38 5c9f38 9ccf44 dcf07c"), couro=h("3c1a22 6b3326 9d5a30 cf9048 f0c070"), bota=h("241a30 453040 6e4c48 a07858 c8a070"), ferro=h("30385c 5c7294 9cb8c8 e8f4f0 ffffff"),
    pano=h("54102e 981c34 d63c2e ff7a40 ffb060"), calca=h("2a2440 443c5c 6c6078 9c8c94 c0b0a8"), orelha=h("5a2434 8c3c40 bc6450 d88868 f0b088"))
CAB = """
..........kk............
.........k4k............
.........k42k...........
........k4322k..........
......kkkk21kkkk........
....kkeddk1kdccckk......
...keedddckkcccccbk.....
..keedddcccbccccccbk....
..kedddccccbcccccbbbk...
.keddccccccbcccccbbbak..
.k444333332333332222 1k.
.k432222212222211111 0k.
.kkkkkkkkkkkkkkkkkkkkkk.
.kdckhkkkgGGgggGgkkhk...
.kccbhgkkkkGGgkkkkghk...
.kcbkhgkRRkkGkRRkgGGk...
..kbkhhgrrkGGGkrrgGGGk..
..kbkhhggggGGMMGggGMGGk.
...kkhhhgggghGGGGGGGghk.
....khhhgkkkkhhnhhnhkk..
....khhhgkWkkkkkkkWk....
.....khhhgWgggggggWk....
......kkhhhgggggghk.....
........kkkkkkkkkk......
""".strip("\n").replace(" ", "").split("\n")
GRITO = {19: "....khhhgkkkkhhnhhnkkk..", 20: "....khhhkWqqqqqqqWk.....", 21: "....khhhkqqttttttqk.....", 22: ".....kkhhkWqtttqWkk.....", 23: ".......kkhkkkkkkgk......", 24: ".........kkkkkkkk......."}
PISCA = {15: ".kcbkhgkkkkGGGkkkkGGk...", 16: "..kbkhggggGGGGGgggGGGk.."}
DOR = {14: ".kccbhkkhhGGGGhhkkghk...", 15: ".kcbkhghkkkGGGkkkhGGk...", 16: "..kbkhkkkgGGGGgkkkGGGk.."}
g, c, f = P["pele"], P["couro"], P["ferro"]
COR = dict(k=K, H=g[0], h=g[1], g=g[2], G=g[3], M=g[4], a=c[0], b=c[1], c=c[2], d=c[3], e=c[4], R=(255, 240, 150), r=(255, 70, 40), W=(255, 246, 220), n=(20, 40, 44), q=(70, 12, 36), t=(214, 72, 84), **{str(i): f[i] for i in range(5)})
yy, xx = np.mgrid[0:H * S, 0:W * S]; X4, Y4 = (xx + .5) / S - OX, (yy + .5) / S - OY; LUZ = np.array((-.50, -.66, .56))
class Quadro:
    def __init__(s): s.a = np.zeros((H, W, 4), np.uint8)
    def pinta(s, m4, pal, r=3., forca=0., contorno=True, tom=None):
        m = m4.reshape(H, S, W, S).mean((1, 3)) > .5
        if not m.any(): return m
        d = np.minimum(edt(m4) / S / r, 1); z = gf(np.sqrt(1 - (1 - d) ** 2), S * .55) * r
        gy, gx = np.gradient(z, 1 / S); n = np.stack((-gx, -gy, np.ones_like(gx))); n /= np.sqrt((n ** 2).sum(0)); v = (n * LUZ[:, None, None]).sum(0).reshape(H, S, W, S).mean((1, 3)) + forca
        t = (v > .22).astype(int) + (v > .50) + (v > .80) + (v > .965)
        if tom is not None: t = np.clip(t + tom, 0, 4)
        if contorno: s.linha(m)
        s.a[m] = np.concatenate((np.array(pal, np.uint8)[t], np.full((H, W, 1), 255, np.uint8)), 2)[m]; return m
    def linha(s, m): b = m.copy(); b[1:] |= m[:-1]; b[:-1] |= m[1:]; b[:, 1:] |= m[:, :-1]; b[:, :-1] |= m[:, 1:]; s.a[b & ~m] = (*K, 255)
    def ponto(s, x, y, cor, dentro=True):
        i, j = int(round(y)) + OY, int(round(x)) + OX
        if 0 <= i < H and 0 <= j < W and (s.a[i, j, 3] or not dentro): s.a[i, j] = (*cor, 255)
    def traco(s, a, b, cor):
        n = int(max(abs(b[0] - a[0]), abs(b[1] - a[1]))) + 1
        for i in range(n + 1): s.ponto(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n, cor)
def poli(pts): im = Image.new("1", (W * S, H * S)); ImageDraw.Draw(im).polygon([((x + OX) * S, (y + OY) * S) for x, y in pts], fill=1); return np.array(im)
def cone(a, b, ra, rb):                                             # membro: de a ate b, engrossando de ra para rb
    dx, dy = b[0] - a[0], b[1] - a[1]; q = dx * dx + dy * dy + 1e-6; t = np.clip(((X4 - a[0]) * dx + (Y4 - a[1]) * dy) / q, 0, 1); return np.hypot(X4 - a[0] - t * dx, Y4 - a[1] - t * dy) < ra + (rb - ra) * t
def oval(cx, cy, rx, ry, ang=0): u, v = math.cos(ang), math.sin(ang); x, y = X4 - cx, Y4 - cy; return ((x * u + y * v) / rx) ** 2 + ((y * u - x * v) / ry) ** 2 < 1
def junta(a, b, l1, l2, lado):                                      # joelho/cotovelo
    dx, dy = b[0] - a[0], b[1] - a[1]; d = min(max(math.hypot(dx, dy), .01), l1 + l2 - .05); d = max(d, abs(l1 - l2) + .05); k = (l1 * l1 - l2 * l2 + d * d) / (2 * d); e = math.sqrt(max(l1 * l1 - k * k, 0)); u = math.hypot(dx, dy) or 1
    dx, dy = dx / u, dy / u; return (a[0] + dx * k - dy * e * lado, a[1] + dy * k + dx * e * lado), (a[0] + dx * d, a[1] + dy * d)
rot = lambda p, a: (p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a)); soma = lambda a, b: (a[0] + b[0], a[1] + b[1]); G = math.radians
BASE = dict(hx=0., hy=-14., incl=4., comp=11., cx=0., cy=0., pf=(7., 0.), pp=(-6., 0.), af=0., ap=0., mf=(13., -16.), mp=(-9., -13.), faca=-35., orelha=0., cara="", giro=0., y=0., x=0.)
def desenha(p, pano=None, saia=None):
    q = Quadro(); hx, hy = p["hx"], p["hy"]; a = G(p["incl"]); cima = lambda t, x=0.: soma((hx, hy), rot((x, -t), a)); L = p["comp"]; peito = cima(L)
    cab = (round(peito[0] + 1 + p["cx"]), round(peito[1] - 1 + p["cy"])); o = p["orelha"]
    if pano:
        for ch in pano: rib(q, ch, P["pano"], (1.6, 2.9), 1.8)
    # orelha de tras, braco de tras, perna de tras
    b = (cab[0] + 7, cab[1] - 9); q.pinta(poli([soma(b, v) for v in ((-2, -3), rot((6, -5), G(-o * .6)), rot((11, -9), G(-o)), rot((7, 0), G(-o * .6)), (-1, 3))]), P["pele"], 2, -.22)
    om = cima(L - 2.5, 4.5); co, mao = junta(om, p["mp"] if p.get("troca") else p["mf"], 5.5, 5.5, -1); q.pinta(cone(om, co, 2.3, 1.9), P["pele"], 2.2, -.2); q.pinta(cone(co, mao, 2.0, 2.5), P["couro"], 2.2, -.16); q.pinta(oval(*mao, 2.5, 2.4), P["pele"], 2.2, -.05)
    def perna(pe, ang, x, esc):
        qd = soma((hx, hy), (x, 0)); r = G(ang); tor = soma(pe, rot((-1.2, -4.2), r)); jo, tor = junta(qd, tor, 6., 5.6, -1)
        q.pinta(cone(qd, jo, 3.5, 2.9), P["calca"], 3, esc); q.pinta(cone(jo, tor, 2.9, 2.0), P["calca"], 2.6, esc)
        t = lambda *v: [soma(tor, rot(u, r)) for u in v]; q.pinta(poli(t((-2.6, -1), (2.2, -1), (2.8, 1.2), (6, 2), (6.8, 4.4), (-2.9, 4.4))), P["bota"], 2.4, esc); a1, a2 = t((-2, -.8), (2, -.8)); q.traco(a1, a2, P["bota"][4 if esc > -.1 else 3]); a1, a2 = t((-2.2, 3.4), (6, 3.4)); q.traco(a1, a2, P["bota"][0])
    perna(p["pf"], p["af"], 2.2, -.16); perna(p["pp"], p["ap"], -2.2, 0)
    # tronco: pele do peito, colete, cinto
    T = poli([cima(-1, -4.6), cima(L * .45, -5.4), cima(L, -5.2), cima(L + .8, 0), cima(L, 4.8), cima(L * .45, 5.2), cima(-1, 4.4)]); q.pinta(T, P["couro"], 4.6)
    q.pinta(poli([cima(2.6, .4), cima(L * .6, .2), cima(L, -1), cima(L, 4), cima(L * .5, 4.6), cima(2.6, 3.4)]), P["pele"], 4, 0, False)
    q.traco(cima(2.6, 0), cima(L - .5, -1.4), P["couro"][0]); q.traco(cima(L * .62, 1.4), cima(L * .62, 3.8), P["pele"][1]); q.traco(cima(L * .35, 1.8), cima(L * .35, 3.2), P["pele"][1])
    for i in range(3): q.ponto(*cima(3.6 + i * 2.2, -1.8), P["couro"][4])
    # saiote de couro em tiras
    for i, x in enumerate((-4.4, -1.6, 1.4, 4.2)):
        s = (saia or [0, 0, 0, 0])[i]; t = cima(1.4, x); b = soma(t, rot((0, 6.6 - abs(x) * .2), -s + a * .3)); u = rot((1.9, 0), a); q.pinta(poli([soma(t, (-u[0], -u[1])), soma(t, u), soma(b, (1.7, 0)), soma(b, (0, 1.3)), soma(b, (-1.7, 0))]), P["couro"], 2, -.12 + .06 * (i % 2 == 0))
    q.pinta(poli([cima(.4, -5.2), cima(2.9, -5.4), cima(2.9, 5.2), cima(.4, 5)]), P["bota"], 1.8, -.05)
    for d in ((0, 1), (1, 1), (0, 2), (1, 2)): q.ponto(*cima(d[1], 1.4 + d[0]), P["ferro"][3 if d == (0, 2) else 2])
    # cabeca a mao
    x0, y0 = cab[0] - 11, cab[1] - 22; L_ = list(CAB)
    for i, l in dict(grito=GRITO, pisca=PISCA, dor=DOR).get(p["cara"], {}).items():
        if i < len(L_): L_[i] = l
        else: L_.append(l)
    for j, l in enumerate(L_):
        for i, ch in enumerate(l):
            if ch != ".": q.ponto(x0 + i, y0 + j, COR[ch], False)
    # orelha da frente
    b = (x0 + 3, y0 + 16); O = lambda *v: [soma(b, rot(u, G(o * k))) for u, k in v]
    q.pinta(poli(O(((2.5, -3.5), 0), ((-5, -6), .6), ((-15, -9.5), 1), ((-9, -1), .8), ((-3, 3), .3), ((2, 3.5), 0))), P["pele"], 3); q.pinta(poli(O(((.5, -1.5), 0), ((-5, -3.6), .6), ((-11, -6.6), 1), ((-7, -1.2), .8), ((-2, 1.4), .2))), P["orelha"], 2.4, -.28, False)
    # gola do pano
    q.pinta(poli([cima(L - 1.4, -5.6), cima(L + 1.6, -6), cima(L + 1.8, 5.4), cima(L - 1, 5.6), cima(L - 3.4, 1.4)]), P["pano"], 2.4); q.traco(cima(L - .2, -4), cima(L - 1.2, 2.4), P["pano"][1])
    # braco da frente com a faca
    om = cima(L - 2.2, -5.2); co, mao = junta(om, p["mf"] if p.get("troca") else p["mp"], 5.6, 5.8, p.get("cot", -1)); fa = G(p["faca"])
    if p.get("rastro") is not None: rastro(q, *p["rastro"])
    F = lambda *v: [soma(mao, rot(u, fa)) for u in v]
    q.pinta(poli(F((3, -1.7), (9, -2.6), (14, -1.8), (18.5, 1.6), (12, 1.9), (3, 1.5))), P["ferro"], 1.8, .10); a1, a2 = F((4, -.9), (14.5, -.4)); q.traco(a1, a2, P["ferro"][4]); q.pinta(poli(F((1.8, -3.2), (3.4, -3.2), (3.4, 3), (1.8, 3))), P["couro"], 1.2, .2); q.pinta(cone(mao, F((-4, 0))[0], 1.2, 1.4), P["couro"], 1.4)
    q.pinta(cone(om, co, 2.6, 2.2), P["pele"], 2.4); q.pinta(cone(co, mao, 2.3, 2.9), P["couro"], 2.6); u = soma(co, ((mao[0] - co[0]) * .45, (mao[1] - co[1]) * .45)); n = rot(((mao[0] - co[0]) / 3, (mao[1] - co[1]) / 3), math.pi / 2); q.traco((u[0] - n[0], u[1] - n[1]), (u[0] + n[0], u[1] + n[1]), P["couro"][0]); q.pinta(oval(*mao, 2.8, 2.6), P["pele"], 2.4, .08)
    q.pinta(oval(om[0] - .3, om[1] - .6, 3.7, 3.1, a - .3), P["ferro"], 3, -.02); q.ponto(om[0] - 1, om[1] - 2, P["ferro"][4]); q.ponto(om[0] + 1, om[1] + 1, P["ferro"][0]); return q.a
def rib(q, ch, pal, larg, r):                                       # tira de pano: contorno unico, dobra pelo angulo
    n = len(ch); E, D = [], []
    for i, p in enumerate(ch):
        a, b = ch[max(i - 1, 0)], ch[min(i + 1, n - 1)]; dx, dy = b[0] - a[0], b[1] - a[1]; u = math.hypot(dx, dy) or 1; w = larg[0] + (larg[1] - larg[0]) * i / (n - 1); E.append((p[0] - dy / u * w, p[1] + dx / u * w)); D.append((p[0] + dy / u * w, p[1] - dx / u * w))
    m = q.pinta(poli(E + D[::-1]), pal, r)
    for i in range(1, n - 1):
        if (ch[i + 1][1] - ch[i][1]) - (ch[i][1] - ch[i - 1][1]) > .9: q.traco(E[i], D[i], pal[0])
def rastro(q, cx, cy, r, a0, a1, w):                                # meia-lua do golpe
    A = [a0 + (a1 - a0) * i / 24 for i in range(25)]; fo = [(cx + r * math.cos(G(a)), cy + r * .82 * math.sin(G(a))) for a in A]
    for k, cor in ((1., (255, 150, 60)), (.66, (255, 226, 120)), (.34, (255, 255, 244))):
        de = [(cx + (r - w * k * math.sin(math.pi * min(i / 24, 1) ** 1.6 * .98 + .02)) * math.cos(G(a)), cy + (r - w * k * math.sin(math.pi * min(i / 24, 1) ** 1.6 * .98 + .02)) * .82 * math.sin(G(a))) for i, a in enumerate(A)]
        m = poli(fo + de[::-1]).reshape(H, S, W, S).mean((1, 3)) > .4; q.a[m] = (*cor, 255)
if __name__ == "__main__":
    from anima import pose
    I = Image.new("RGB", (1800, 1150), (74, 60, 66))
    for k, (n, t) in enumerate((("parado", 0), ("correr", .1), ("correr", .3), ("atacar", .22), ("atacar", .5), ("morrer", .9))):
        im = Image.fromarray(desenha(pose(n, t), [[(-3 - i * 2.6, -25 + i * 1.4) for i in range(7)]])); im = im.resize((W * 6, H * 6), 0).crop((60, 0, 660, 576)); I.paste(im, (k % 3 * 600, k // 3 * 575), im)
    I.save("v.png")
