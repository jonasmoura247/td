"""Recorte e montagem de peças em pixel art (sem borrar): poligono, preenchimento do que estava atras, osso girado com Scale2x."""
import numpy as np
from PIL import Image, ImageDraw
H, W = 540, 960; Y, X = np.mgrid[:H, :W]
SAL = dict(goblin=(425, 200), humano=(395, 170), elfo=(395, 90), anao=(330, 85))
def cena(r): return np.array(Image.open("anao_original.png" if r == "anao" else f"../pecas/{r}_salao.png").convert("RGB"))
def chefe(r):
    a = np.array(Image.open(f"../pecas/{r}_chefe.png"))[..., 3] > 0; m = np.zeros((H, W), bool); x, y = SAL[r]; m[y:y + a.shape[0], x:x + a.shape[1]] = a; return m
def poli(*P): i = Image.new("1", (W, H)); ImageDraw.Draw(i).polygon(P, fill=1, outline=1); return np.array(i)
def cresce(m, n=1):
    for _ in range(n): v = m.copy(); v[1:] |= m[:-1]; v[:-1] |= m[1:]; v[:, 1:] |= m[:, :-1]; v[:, :-1] |= m[:, 1:]; m = v
    return m
def tapa(a, m, lim=8, vert=False):
    """preenche m por linhas, espelhando a textura vizinha de cada lado"""
    if vert: return tapa(a.swapaxes(0, 1), m.T, lim).swapaxes(0, 1)
    o = a.copy()
    for y in np.where(m.any(1))[0]:
        l = m[y]; d = np.diff(np.r_[0, l.astype(int), 0])
        for i, j in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            for x in range(i, j):
                esq = i > 0 and (j >= l.size or x < (i + j) / 2); base, s, k = (i - 1, -1, x - i) if esq else (j, 1, j - 1 - x); q = k % (2 * lim - 2); q = q if q < lim else 2 * lim - 2 - q
                p = base + s * q; p = p if 0 <= p < l.size and not l[p] else base; o[y, x] = a[y, p]
    return o
def peca(a, m): return np.dstack([a, m * np.uint8(255)])
def espelha(p, eixo): x = np.clip(eixo - X, 0, W - 1); return p[Y, x]
def s2x(p):
    P = np.pad(p, ((1, 1), (1, 1), (0, 0)), "edge"); c, n, s, l, o = P[1:-1, 1:-1], P[:-2, 1:-1], P[2:, 1:-1], P[1:-1, :-2], P[1:-1, 2:]; ig = lambda a, b: (a == b).all(-1, keepdims=True); R = np.zeros((2 * p.shape[0], 2 * p.shape[1], 4), np.uint8)
    ok = ~ig(n, s) & ~ig(l, o)
    for j, i, a, b in ((0, 0, l, n), (0, 1, o, n), (1, 0, l, s), (1, 1, o, s)): R[j::2, i::2] = np.where(ok & ig(a, b), a, c)
    return R
_c = {}
def osso(t, p, a0, b0, A, B, larg=1, borda=False):
    """cola em t a peca p, levando o eixo a0-b0 para A-B (estica so no comprimento)"""
    if id(p) not in _c: ys, xs = np.where(p[..., 3] > 0); y0, x0 = ys.min() - 1, xs.min() - 1; _c[id(p)] = (p, s2x(s2x(p[y0:ys.max() + 2, x0:xs.max() + 2])), x0, y0)
    _, g, x0, y0 = _c[id(p)]; a0, b0, A, B = (np.array(v, float) for v in (a0, b0, A, B)); L0, L = np.hypot(*(b0 - a0)), max(1, np.hypot(*(B - A))); u0, u = (b0 - a0) / L0, (B - A) / L
    rx, ry = X - A[0], Y - A[1]; al = (rx * u[0] + ry * u[1]) * L0 / L; pe = (-rx * u[1] + ry * u[0]) / larg
    sx = np.round((a0[0] + u0[0] * al - u0[1] * pe - x0 + .5) * 4 - .5).astype(int); sy = np.round((a0[1] + u0[1] * al + u0[0] * pe - y0 + .5) * 4 - .5).astype(int)
    ok = (sx >= 0) & (sy >= 0) & (sx < g.shape[1]) & (sy < g.shape[0]); q = g[np.where(ok, sy, 0), np.where(ok, sx, 0)]; k = ok & (q[..., 3] > 0)
    if borda: t[cresce(k)] = hx('0b0a10')
    t[k] = q[k][:, :3]
def cola(t, p, dx=0, dy=0): q = np.roll(p, (dy, dx), (0, 1)); k = q[..., 3] > 0; t[k] = q[k][:, :3]
def estica(p, dy, y0, y1):
    """desloca dy acima de y0 e absorve ate y1"""
    s = np.round(Y[:, 0] - dy * np.clip((y1 - Y[:, 0]) / (y1 - y0), 0, 1)).astype(int); return p[np.clip(s, 0, H - 1)]
hx = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
def vara(t, A, B, faixas, corte=None):
    """barra com contorno; faixas = [(de, ate, cor)] na largura"""
    A, B = np.array(A, float), np.array(B, float); L = np.hypot(*(B - A)); u = (B - A) / L; al = (X - A[0]) * u[0] + (Y - A[1]) * u[1]; pe = -(X - A[0]) * u[1] + (Y - A[1]) * u[0]
    for a, b, c in faixas:
        k = (al >= 0) & (al <= L) & (pe >= a) & (pe < b)
        if corte is not None: k &= corte
        t[k] = hx(c)
def linha(t, A, B, cor, onde=None):
    n = int(max(abs(B[0] - A[0]), abs(B[1] - A[1]), 1))
    for k in range(n + 1):
        x, y = round(A[0] + (B[0] - A[0]) * k / n), round(A[1] + (B[1] - A[1]) * k / n)
        if 0 <= x < W and 0 <= y < H and (onde is None or onde[y, x]): t[y, x] = hx(cor if k % 5 else "8f8a78")
def folha(Q, cx, out, c=5):
    x, y, w, h = cx; f = Image.new("RGB", (w * c, h * -(-len(Q) // c)))
    for i, q in enumerate(Q): f.paste(Image.fromarray(q[y:y + h, x:x + w]), (i % c * w, i // c * h))
    f.save(out)
def liso(a, m, salto=3, meio=3, esq=False):
    """parede: cada linha vira a cor vizinha (mediana), depois mediana na vertical para nao riscar"""
    o = a.copy()
    for y in np.where(m.any(1))[0]:
        l = m[y]; d = np.diff(np.r_[0, l.astype(int), 0])
        for i, j in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
            e = np.median(a[y, max(0, i - salto - 3):max(1, i - salto + 1)], 0); r = np.median(a[y, min(W - 1, j + salto - 1):j + salto + 3], 0); c = j if esq else (i + j) // 2; o[y, i:c] = e; o[y, c:j] = r
    s = np.stack([np.roll(o, k, 0) for k in range(-meio, meio + 1)]); o2 = o.copy(); o2[m] = np.median(s, 0)[m]; return o2
