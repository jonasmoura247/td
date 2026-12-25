"""Pixel art detalhado: tons chapados + textura desenhada por material (pelo, costura, veio, amassado, rachadura) + linha escura entre as pecas."""
import numpy as np
from pintar import I, RAMPA, viz, Q, onda3
FORA = (10, 7, 14); VIVO = {n: i for n, i in I.items() if n in RAMPA}
def tons(n): R = RAMPA[n]; return R if len(R) == 6 else [R[0]] + R if len(R) == 5 else [R[0]] * 2 + R if len(R) == 4 else [R[0]] * 2 + [R[1]] * 2 + [R[2]] * 2
CORTE = np.array((.25, .48, .72, .93))
def pintar(P):
    mat = P[..., 0].astype(int); parte, z, lx, ly, lz, luz = [P[..., i].copy() for i in range(1, 7)]; nor = P[..., 7:10]; cheio = mat > 0; H, W = mat.shape
    nor = nor / np.maximum(1e-6, np.linalg.norm(nor, axis=-1, keepdims=True)); e = lambda *n: np.isin(mat, [I[k] for k in n]); f = lambda a, b, c: onda3(lx * a + parte * 1.7, ly * b, lz * c)
    v = np.clip((luz - .18) / .66, 0, 1); v += (1 - v) * .32 * np.clip(nor @ np.array((.68, -.06, .55)), 0, 1); v = v * .92 + .08; m = e("lobo", "mino", "ferrugem"); v[m] -= .10; m = e("quitina", "formiga", "palha", "vermelho"); v[m] -= .15; m = e("gente"); v[m] = v[m] * .82 + .18; m = e("golem"); v[m] = v[m] * 1.15 - .17
    L = np.array((-.178, -.573, .80)); nq = np.round(nor * 1.9) / 1.9; nq = nq / np.maximum(1e-6, np.linalg.norm(nq, axis=-1, keepdims=True)); v = v + .62 * (np.clip(nq @ L, 0, 1) - np.clip(nor @ L, 0, 1)) * (parte < 900)      # planos: a luz muda em degraus, como pedra lapidada
    m = e("tigre"); q = np.abs(((lz * 5.5 + lx * 2 + f(4, 4, 4) * .7 + parte * .37) % 1) - .5); cab = (parte == 1); t = np.where(cab, (np.abs(np.abs(ly) - .10) < .022) & (lz > .33) | (np.abs(ly) < .018) & (lz > .36) | (np.abs(ly) > .17) & (np.abs(lz - .17) < .02), (q < .11) & (np.abs(ly) + np.abs(lx) > .07)); mat[m & t] = I["cabelo"]
    m = e("pele"); t = (parte == 1) & (np.abs(ly - .07 - (lz - .2) * .25) < .024) & (lx > 0) | np.isin(parte, (11, 41)) & ((np.abs(lz + .20) < .016) | (np.abs(lz + .26) < .012)) | (parte == 4) & (np.floor((lz + ly * .7) * 18) % 2 == 0) & (np.abs(ly - .20) < .10); mat[m & t & False] = I["pintura"]
    m = e("ferrugem") & (onda3(lx * 7 + parte, ly * 7, lz * 7) > .64); mat[m] = I["couro"]
    m = e("golem") & (onda3(lx * 3.2 + parte * 2.3, ly * 3.2, lz * 3.2) > .62); mat[m] = I["pedrao"]; m = e("golem") & (onda3(lx * 4 + parte, ly * 4, lz * 4) < .24) & (nor[..., 2] > .25); mat[m] = I["capim"]
    s = v * 2.; n = np.full((H, W), 2.)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy or dx: g = (viz(mat, dy, dx) == mat) & (viz(parte, dy, dx, -1) == parte); s += np.where(g, viz(v, dy, dx), 0); n += g
    v = s / n; k = 1 + np.searchsorted(CORTE, v); luzm = v > .34                                               # textura so onde ha luz: a sombra continua limpa
    # ---- textura: cada tufo/risco sobe ou desce UM tom
    def marca(m, campo, alto, baixo): k[m & luzm & (campo > alto)] += 1; k[m & luzm & (campo < baixo)] -= 1
    marca(e("lobo", "lobo2", "rato", "tigreb"), f(8, 26, 26), .70, .32); marca(e("mino", "mino2"), f(26, 26, 9), .74, .27); marca(e("tigre"), f(26, 26, 9), .78, .24)
    marca(e("cabelo", "loiro", "ruivo", "castanho", "branco", "verdecab", "pelo"), f(30, 30, 7), .66, .34); marca(e("pena"), f(9, 28, 28), .68, .32)
    marca(e("ogro", "pele", "zumbi"), f(15, 15, 15), .84, .20); marca(e("quitina", "quitina2", "formiga", "formiga2"), f(15, 15, 15), .74, .25)
    marca(e("madeira", "tronco"), f(6, 34, 34), .66, .34); marca(e("palha", "areia"), f(30, 30, 8), .66, .33); marca(e("couro"), f(17, 17, 17), .76, .25)
    marca(e("aco"), f(13, 13, 13), .78, .24); marca(e("ferrugem"), f(16, 16, 16), .74, .27); marca(e("vermelho", "verde", "azul", "roxo", "creme", "cinza", "preto", "lona"), f(20, 20, 4), .70, .29)
    marca(e("golem"), f(11, 11, 11), .76, .26); c = f(5, 5, 5); k[e("golem") & (np.abs(c - .46) < .013)] = 1; marca(e("osso"), f(18, 18, 18), .9, .22)
    yy, xx = np.mgrid[0:H, 0:W]; m = e("malha"); k[m] += np.where((xx // 2 + yy // 2) % 2 == 0, 1, -1)[m]
    lin = np.zeros((H, W), bool); mei = lin.copy(); fio = lin.copy(); olho = e("olho", "verdeluz", "runa", "lava", "larluz") | np.isin(parte, (203, 204))
    for dy, dx in Q:
        zz, pp, mm = viz(z, dy, dx, 999), viz(parte, dy, dx, -1), viz(mat, dy, dx, 0); outro = cheio & (mm > 0) & (pp != parte); d = z - zz; ol = np.isin(pp, (203, 204))
        lin |= outro & ~ol & (d > np.where(mm != mat, .030, .075)); lin |= cheio & (mm > 0) & ~ol & (d > .16); mei |= outro & ~ol & (d > .012)
        if dy == -1: fio |= cheio & ((mm == 0) | (-d > .09)) & (v > .38)
    for _ in range(2):
        ig = [np.where(viz(mat, dy, dx, -1) == mat, viz(k, dy, dx, -9), -9) for dy, dx in Q]; so = sum((a == k) for a in ig) == 0; t = np.max(ig, 0); k = np.where(so & (t >= 0), t, k)
    k[(parte == 203) & e('fio')] = 4; k[(parte == 204) & ~e('olho', 'larluz', 'verdeluz', 'lava')] = 2
    k = np.where(fio & ~lin & ~olho, np.minimum(k + 1, 5), k); k = np.where(mei & ~lin & ~olho, np.maximum(k - 1, 0), k); k = np.where(lin & ~olho, 0, k); out = np.zeros((H, W, 4), np.uint8)
    for nm, i in VIVO.items():
        m = mat == i
        if m.any(): R = np.array(tons(nm)); out[m, :3] = R[np.clip(k[m], 0, 5)]; out[m, 3] = 255
    a = lin & ~olho; out[a, :3] = (out[a, :3] * .25 + np.array(FORA) * .75).astype(np.uint8)
    b = np.zeros((H, W), bool)
    for dy, dx in Q: b |= viz(cheio, dy, dx, False)
    c = b | cheio; b2 = c.copy()
    for dy, dx in Q: b2 |= viz(c, dy, dx, False)
    out[b2 & ~cheio] = (*FORA, 255); return out
