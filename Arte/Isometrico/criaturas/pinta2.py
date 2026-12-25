"""Pintor detalhado: 9 tons por material, oclusao, brilho por material, textura em cachos, contorno escuro fino."""
import numpy as np
from pintar import I, RAMPA, viz, Q, onda3
FORA = np.array((14, 9, 20)); VIVO = {n: i for n, i in I.items() if n in RAMPA}; NT = 9
def rampa(n):
    R = np.array(RAMPA[n], float); t = np.linspace(0, len(R) - 1, NT); i = np.minimum(t.astype(int), len(R) - 2); f = (t - i)[:, None]; return np.round(R[i] * (1 - f) + R[i + 1] * f).astype(int)
def media(a, m, r):
    def cx(x):
        for ax in (0, 1): c = np.cumsum(np.pad(x, [(r + 1, r) if k == ax else (0, 0) for k in (0, 1)]), ax); x = np.take(c, range(2 * r + 1, c.shape[ax]), ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), ax)
        return x
    return cx(np.where(m, a, 0.)) / np.maximum(cx(m.astype(float)), 1)
PELO = ("lobo", "lobo2", "rato"); METAL = ("aco", "ferrugem", "cobre", "fio"); PANO = ("vermelho", "verde", "areia", "cinza", "lona", "creme")
LUZ = np.array((-.55, -.42, .72)); LUZ /= np.linalg.norm(LUZ)
def pintar(P):
    mat = P[..., 0].astype(int); parte, z, lx, ly, lz, luz = [P[..., i].copy() for i in range(1, 7)]; nor = P[..., 7:10]; cheio = mat > 0; H, W = mat.shape
    nor = nor / np.maximum(1e-6, np.linalg.norm(nor, axis=-1, keepdims=True)); e = lambda *n: np.isin(mat, [I[k] for k in n if k in I]); f = lambda a, b, c, d=0: onda3(lx * a + parte * 1.7 + d, ly * b, lz * c)
    m = e("ferrugem") & (f(6, 6, 6) > .66); mat[m] = I["couro"]
    # listras do tigre, manchas e musgo do golem
    q = np.abs(((lz * 5.5 + lx * 2 + f(4, 4, 4) * .8 + parte * .37) % 1) - .5); m = e("tigre") & np.where(parte == 1, (np.abs(np.abs(ly) - .10) < .024) & (lz > .30) | (np.abs(ly) < .020) & (lz > .33) | (np.abs(ly) > .16) & (np.abs((lz * 9) % 1 - .5) < .16), (q < .12) & (np.abs(ly) + np.abs(lx) > .06)); mat[m] = I["cabelo"]
    m = e("golem"); c1, c2 = f(3.2, 3.2, 3.2), f(4, 4, 4, 5); mat[m & (c1 > .68)] = I["pedrao"]; mat[m & (c2 < .26) & (nor[..., 2] > .25)] = I["capim"]
    ocl = np.zeros((H, W)); yy, xx = np.mgrid[0:H, 0:W]
    for r, g in ((3, 1.6), (9, 1.0)): ocl += np.clip((z - media(z, cheio, r)) * g * .85, 0, .24)
    dif = np.clip(nor @ LUZ, 0, 1); som = .24 + .76 * np.clip((luz - .18) / .66, 0, 1); v = .10 + .46 * som + .40 * dif + .10 * np.clip(nor[..., 2], 0, 1) - ocl
    v -= .13 * np.clip((yy - H * .45) / (H * .55), 0, 1)                                     # embaixo mais escuro
    nq = np.round(nor * 2.4) / 2.4; nq /= np.maximum(1e-6, np.linalg.norm(nq, axis=-1, keepdims=True)); v += .30 * (np.clip(nq @ LUZ, 0, 1) - dif)
    olho_cam = np.array((.557, -.557, .616)); h_ = LUZ + olho_cam; h_ /= np.linalg.norm(h_); esp = np.clip(nor @ h_, 0, 1)
    v += np.where(e("aco", "fio", "cobre"), .45 * esp ** 26, 0) + np.where(e("ferrugem"), .26 * esp ** 16, 0) + np.where(e("quitina", "quitina2", "formiga", "formiga2"), .30 * esp ** 22, 0) + np.where(e("couro"), .12 * esp ** 14, 0)
    v = np.where(cheio, v, 0); s = v * 2.; n = np.full((H, W), 2.)
    for dy, dx in Q: g = (viz(mat, dy, dx) == mat) & (viz(parte, dy, dx, -1) == parte); s += np.where(g, viz(v, dy, dx), 0); n += g
    v = s / n; t = np.zeros((H, W))
    def tex(m, campo, forca): t[m] += ((campo - .5) * 2 * forca)[m]
    tex(e(*PELO), f(7, 24, 24), .20); tex(e(*PELO), f(13, 44, 44, 5), .12); tex(e("zumbi"), f(9, 9, 9), .17); tex(e("zumbi"), f(24, 24, 24, 3), .10)
    tex(e("osso"), f(16, 16, 16), .10); tex(e("couro"), f(14, 14, 14), .12); tex(e("couro"), f(36, 36, 36, 2), .08); tex(e(*METAL), f(13, 13, 13), .14)
    tex(e("madeira", "tronco"), f(5, 40, 9), .22); tex(e(*PANO), f(16, 16, 3), .16); tex(e(*PANO), f(40, 40, 40, 4), .07); tex(e("quitina", "quitina2"), f(8, 8, 8), .20); tex(e("quitina", "quitina2"), f(26, 26, 26, 7), .13)
    tex(e("pele", "ogro"), f(9, 9, 9), .15); tex(e("pele", "ogro"), f(24, 24, 24, 3), .10); tex(e("mino", "mino2", "tigre", "tigreb"), f(8, 26, 26), .19); tex(e("mino", "mino2"), f(14, 44, 44, 5), .11)
    tex(e("golem", "pedrao", "rocha"), f(8, 8, 8), .20); tex(e("golem", "pedrao", "rocha"), f(24, 24, 24, 4), .12); t[e("golem", "pedrao") & (np.abs(f(5, 5, 5, 9) - .47) < .016)] -= .34; tex(e("capim"), f(20, 20, 20), .24)
    tex(e("formiga", "formiga2"), f(8, 8, 8), .20); tex(e("formiga", "formiga2"), f(26, 26, 26, 7), .12); t[e("formiga") & (np.abs(f(4.5, 4.5, 4.5, 3) - .5) < .012)] -= .30
    tex(e("palha"), f(30, 30, 7), .22); tex(e("cabelo", "castanho", "branco", "verdecab", "ruivo", "loiro", "pelo"), f(30, 30, 6), .20); tex(e("pena"), f(9, 30, 30), .20); tex(e("gente"), f(9, 9, 9), .05); tex(e("roxo", "azul", "preto"), f(16, 16, 3), .14)
    k = np.clip(np.floor((v + t * np.clip(v * 1.8, .25, 1)) * NT), 0, NT - 1).astype(int); olho = e("olho", "verdeluz", "larluz") | np.isin(parte, (203, 204))
    k[cheio] = np.clip(k[cheio], 1, NT - 1)
    for _ in range(2):                                                                        # sem pixel solto
        ig = [np.where(viz(mat, dy, dx, -1) == mat, viz(k, dy, dx, -9), -9) for dy, dx in Q]; so = sum((a == k) for a in ig) == 0; b = np.sort(ig, 0)[2]; k = np.where(so & (b >= 0), b, k)
    lin = np.zeros((H, W), bool); mei = lin.copy(); fio = lin.copy()
    for dy, dx in Q:
        zz, pp, mm = viz(z, dy, dx, 999), viz(parte, dy, dx, -1), viz(mat, dy, dx, 0); outro = cheio & (mm > 0) & (pp != parte); d = z - zz; ol = np.isin(pp, (203, 204))
        lin |= outro & ~ol & (d > np.where(mm != mat, .022, .05)); lin |= cheio & (mm > 0) & ~ol & (d > .09); mei |= outro & ~ol & (d > .006)
        if dy == -1 or dx == -1: fio |= cheio & ((mm == 0) | (-d > .06)) & (v > .30)
    k = np.where(fio & ~lin & ~olho, np.minimum(k + 1, NT - 1), k); k = np.where(mei & ~lin & ~olho, np.maximum(k - 2, 0), k); k = np.where(lin & ~olho, 0, k)
    k[(parte == 203) & e("fio")] = NT - 1
    out = np.zeros((H, W, 4), np.uint8)
    for nm, i in VIVO.items():
        m = mat == i
        if m.any(): out[m, :3] = rampa(nm)[k[m]]; out[m, 3] = 255
    a = lin & ~olho; out[a, :3] = (out[a, :3] * .45 + FORA * .55).astype(np.uint8); b = np.zeros((H, W), bool)
    for dy, dx in Q: b |= viz(cheio, dy, dx, False)
    out[b & ~cheio] = (*FORA, 255); return out
