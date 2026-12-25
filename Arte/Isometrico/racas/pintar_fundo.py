"""Passes do Blender -> pixel art: poucos tons com sombra fria e luz quente, linhas internas, grupos de pixels limpos."""
import numpy as np
NOMES = "pele peleesc couro pano malha aco fio osso olho boca madeira pedra pedraesc telha porta bandeira janela terra grama folha tronco rocha flor cogumelo cobre pelo cabelo vermelho pintura unha capim lobo lobo2 mino mino2 golem runa lava quitina quitina2 lona ferrugem telhaazul telhaverde telhaelfo marmore basalto ouro azul cristal toxico bronze".split()
I = {n: i + 1 for i, n in enumerate(NOMES)}
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
RAMPA = {k: [h(c) for c in v.split()] for k, v in {
 "pele": "12263a 1c4844 35703f 6a9a3c a6c04c dfe07e", "couro": "23142b 43213a 6e3a38 9c5f3c c9914f", "aco": "1c1c38 353a5c 5a678a 8fa0b4 d3dfdc", "fio": "4c5878 7f90a8 b6c6cc e8f0e4 ffffff", "osso": "4a3550 86685f c0a378 ecdba8 fffbe0",
 "olho": "b01828 ff3a24 ffb040", "boca": "160a1c 2a1024 451a2c", "madeira": "25142c 48263a 744534 a26d42 cc9a5a", "cobre": "3a1834 742f36 b05c34 e09a44 ffdc84", "pelo": "291a34 4c3040 7a5148 b0835a e2bd86", "cabelo": "120e26 231b40 40325f 75608a",
 "vermelho": "2e0e34 5c163c 98263e d04a3c f48c50", "pintura": "4a1030 9a2038 d8402e f07040", "pedra": "1e1c3a 363a5a 565f7c 7f8b9c b0b6ae e0dcc0", "pedraesc": "1a1834 2d2f50 474e6c 6a7488 949c9e", "telha": "321440 621e46 9c3344 d0563e f0924e", "porta": "22122c 44223a 704034 9c663e c4904e",
 "bandeira": "0f2a3c 17503f 2f7a3e 66a040 a8c454", "janela": "f0802c ffb43c ffe27c", "terra": "3c2540 5e3c48 86594c ac7c58 cea26e e8c890", "grama": "12303f 1a4744 296245 467f43 729c43 a8bc52", "capim": "163a44 23573f 41793f 74a03f b0c450", "folha": "10263e 153f48 215c44 3f7f3f 78a43c bcc850", "tronco": "22142e 42263c 6a4238 96683e c49454",
 "rocha": "221e3e 3c3c5c 5f647c 8c9398 c2c0a8", "flor": "8a3a94 d070c0 f6bce0 fffaff", "unha": "1a1428 2e2438 54424e 8a7468", "lobo": "14142e 262a4a 434c6c 6b7a92 a4b2b8", "lobo2": "2c2c4c 50587a 8792a2 bcc4c0 eceade", "mino": "24142e 43243a 6c3c40 965c48 bd8658 dfb67e", "mino2": "1c1026 33203a 553444 7c5450 a47c68", "golem": "22203e 3e3e5a 66647a 948c86 beb096 e4d8b0", "runa": "1c7cc0 3cc8e8 b4fcf4", "lava": "d8401c ff8a24 ffe070", "quitina": "14202e 24383a 3c5636 62783a 92a048 c4c468", "quitina2": "1c1428 38202e 5c3634 86583c b08a50", "lona": "10283a 1a4844 2c6c48 50944c 8cba58", "ferrugem": "221a34 48303e 7c4c42 a87c60 c8b4a0",
 "telhaazul": "14143c 1e3070 2f5cb0 5293d8 9fd0f0", "telhaverde": "14203a 1f4238 3c6a38 6c9a3e b0c858", "telhaelfo": "102040 155060 1f8a80 4cc49c b8f0c0", "marmore": "34365e 5a6490 8494b0 aebec4 d4dcd0 f6f6e4", "basalto": "16142c 2a2a44 43465e 62687a 8c9294 bcb8a4", "ouro": "4a2430 8c4a2c d08a34 f6c850 fff2a8", "azul": "101840 1c2e78 2c54b4 4a86dc 90c0f4", "cristal": "20a0b0 5ce8d8 d0fff0", "toxico": "3c9a28 8ce038 e4ff90", "bronze": "2a1430 582634 94482e c47038 e8a058", "cogumelo": "5c1238 a4283a e05838 ffa860"}.items()}
def ruido(*c):
    s = np.zeros(np.shape(c[0]), np.int64)
    for k, p in zip(c, (73856093, 19349663, 83492791)): s ^= np.floor(k).astype(np.int64) * p
    s = (s ^ (s >> 13)) * 1274126177 & 0x7fffffff; return (s % 1009) / 1009
def onda3(x, y, z):
    a = [np.floor(k) for k in (x, y, z)]; f = [k - b for k, b in zip((x, y, z), a)]; f = [q * q * (3 - 2 * q) for q in f]; s = 0
    for i in (0, 1):
        for j in (0, 1):
            for k in (0, 1): s = s + ruido(a[0] + i, a[1] + j, a[2] + k) * (f[0] if i else 1 - f[0]) * (f[1] if j else 1 - f[1]) * (f[2] if k else 1 - f[2])
    return s
def viz(a, dy, dx, fora=0):
    r = np.full_like(a, fora); H, W = a.shape[:2]; r[max(0, -dy):H - max(0, dy), max(0, -dx):W - max(0, dx)] = a[max(0, dy):H + min(0, dy), max(0, dx):W + min(0, dx)]; return r
Q = ((0, 1), (0, -1), (1, 0), (-1, 0))
CORTES = {3: (.34, .70), 4: (.30, .52, .80), 5: (.27, .42, .64, .87), 6: (.24, .37, .55, .75, .92)}
from pintar import fina, cortes_finos, borra
def pintar(P, silhueta=True, textura=None, corte=.05, orc=True):
    mat = P[..., 0].astype(int); parte, z, lx, ly, lz, luz = [P[..., i].copy() for i in range(1, 7)]; nor = P[..., 7:10]; cheio = mat > 0; H, W = mat.shape
    v = np.clip((luz - .18) / .66, 0, 1); v = v + (1 - v) * .40 * np.clip(nor @ np.array((.68, -.06, .55)), 0, 1)   # luz de apoio pela direita
    esc = np.zeros((H, W), int); cla = np.zeros((H, W), int); yy, xx = np.mgrid[0:H, 0:W]
    if orc:
        on = (onda3(lx * 11 + parte, ly * 11, lz * 11) - .5); v += np.where(mat == I["pele"], on * .16, on * .24)
        m = (mat == I["pele"]) & (parte == 1) & (np.abs(ly - .07 - (lz - .2) * .25) < .032) & (lx > 0); mat[m] = I["pintura"]            # pintura de guerra no rosto
        m = (mat == I["pele"]) & (parte == 4) & (np.floor((lz + ly * .7) * 17) % 2 == 0) & (np.abs(ly - .20) < .11); mat[m] = I["pintura"]        # garras no peito
        m = (mat == I["pele"]) & ((parte == 11) | (parte == 41)) & (np.abs(lz + .21) < .022); mat[m] = I["pintura"]
        for n, fr in (("cabelo", 24), ("pelo", 20), ("lobo", 9), ("lobo2", 9)): m = mat == I[n]; v[m] += ((ruido(xx, (yy // 3), parte) - .5) * .30)[m]
        m = (mat == I["ferrugem"]) & (onda3(lx * 7 + parte, ly * 7, lz * 7) > .56); mat[m] = I["couro"]; v[m] += .10
        m = mat == I["golem"]; v[m] = v[m] * .94 - .03 + ((parte[m] * 7 % 5) - 2) * .035; q = onda3(lx * 4 + parte, ly * 4, lz * 4); a = m & (q > .76); mat[a] = I["ferrugem"]; a = m & (np.abs(q - .42) < .018); esc[a] = 1; a = m & (q < .15) & (nor[..., 2] > .2); mat[a] = I["capim"]
        m = mat == I["madeira"]; v[m] += ((ruido(np.floor(lx * 14), np.floor(lz * 14), parte) - .5) * .3)[m]
        m = (mat == I["aco"]) & (ruido(np.floor(lx * 16), np.floor(ly * 16), np.floor(lz * 16)) > .88); v[m] -= .22                       # amassados
    zc = z.astype(float); v -= np.clip((zc - borra(zc, 7)) * .8, 0, .16) * (parte > 1)      # sombra nas dobras
    if textura: textura(mat, parte, lx, ly, lz, v, esc, cla, nor, z)
    for dy, dx in Q:
        zz, pp, mm, nn = viz(z, dy, dx, 999), viz(parte, dy, dx, -1), viz(mat, dy, dx, 0), viz(nor, dy, dx, 0); outro = cheio & (mm > 0) & (pp != parte)
        esc = np.maximum(esc, np.where(outro & (z - zz > corte), 2, 0)); esc = np.maximum(esc, np.where(outro & (z - zz > .012) & (np.abs(z - zz) <= corte) & ((nor * nn).sum(-1) < .80), 1, 0))
        if dy == -1 or dx == -1: cla = np.maximum(cla, np.where(cheio & (zz - z > corte * 1.6) & (v > .42), 1, 0))                          # filete de luz na borda de cima
    k = np.zeros((H, W), int)
    for n, i in I.items():
        m = mat == i
        if m.any() and n in RAMPA: L = len(RAMPA[n]); k[m] = np.searchsorted(cortes_finos(L), v[m])
    for _ in range(2):                                              # tira pixel orfao: vale o tom da maioria dos vizinhos iguais
        ig = [np.where((viz(mat, dy, dx, -1) == mat) & (viz(parte, dy, dx, -1) == parte), viz(k, dy, dx, -9), -9) for dy, dx in Q]; so = sum((q == k) for q in ig) == 0; tem = np.max(ig, 0) >= 0
        k = np.where(so & tem, np.max(ig, 0), k)
    k = k + (np.where(esc > 0, 0, cla) - esc) * 2; out = np.zeros((H, W, 4), np.uint8)
    for n, i in I.items():
        m = mat == i
        if m.any() and n in RAMPA: R = fina(RAMPA[n]); out[m, :3] = R[np.clip(k[m], 0, len(R) - 1)]; out[m, 3] = 255
    if silhueta:
        b = np.zeros((H, W), bool)
        for dy, dx in Q: b |= viz(cheio, dy, dx, False)
        out[b & ~cheio] = (18, 12, 34, 255)
    return out
