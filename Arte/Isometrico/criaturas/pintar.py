"""Passes do Blender -> pixel art: poucos tons com sombra fria e luz quente, linhas internas, grupos de pixels limpos."""
import numpy as np
NOMES = "pele peleesc couro pano malha aco fio osso olho boca madeira pedra pedraesc telha porta bandeira janela terra grama folha tronco rocha flor cogumelo cobre pelo cabelo vermelho pintura unha capim lobo lobo2 mino mino2 golem runa lava quitina quitina2 lona ferrugem gente zumbi ogro tigre tigreb rato formiga formiga2 palha azul roxo creme verde cinza preto loiro ruivo castanho branco verdecab pena asa cristal azulluz verdeluz larluz neve gelo areia cinzas carne pedrao".split()
I = {n: i + 1 for i, n in enumerate(NOMES)}
h = lambda s: tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
RAMPA = {k: [h(c) for c in v.split()] for k, v in {
 "pele": "14281c 1f4a1e 2f7420 4fa02a 7cc83c b0e45c", "couro": "1c1014 3a2218 5e3c24 875c34 b48850", "aco": "16161c 38383e 686868 a0a09c dcdcd4", "fio": "50505a 8c8c90 bcbcbc e4e4e0 ffffff", "osso": "3c3028 7c6a4c b8a878 e4d8a8 fcf6dc",
 "olho": "b01828 ff3a24 ffb040", "boca": "160a1c 2a1024 451a2c", "madeira": "1e1212 40281a 684426 94683a c49a5c", "cobre": "3a1834 742f36 b05c34 e09a44 ffdc84", "pelo": "291a34 4c3040 7a5148 b0835a e2bd86", "cabelo": "120e26 231b40 40325f 75608a",
 "vermelho": "2e0e34 5c163c 98263e d04a3c f48c50", "pintura": "4a1030 9a2038 d8402e f07040", "pedra": "1e1c3a 363a5a 565f7c 7f8b9c b0b6ae e0dcc0", "pedraesc": "1a1834 2d2f50 474e6c 6a7488 949c9e", "telha": "321440 621e46 9c3344 d0563e f0924e", "porta": "22122c 44223a 704034 9c663e c4904e",
 "bandeira": "0f2a3c 17503f 2f7a3e 66a040 a8c454", "janela": "f0802c ffb43c ffe27c", "terra": "3c2540 5e3c48 86594c ac7c58 cea26e e8c890", "grama": "12303f 1a4744 296245 467f43 729c43 a8bc52", "capim": "163a44 23573f 41793f 74a03f b0c450", "folha": "10263e 153f48 215c44 3f7f3f 78a43c bcc850", "tronco": "22142e 42263c 6a4238 96683e c49454",
 "rocha": "221e3e 3c3c5c 5f647c 8c9398 c2c0a8", "flor": "8a3a94 d070c0 f6bce0 fffaff", "unha": "1a1428 2e2438 54424e 8a7468", "lobo": "0e0e18 1e2030 343848 50566a 7a8296 b0b6c4", "lobo2": "1c1c2a 3a3c4e 62667a 9094a4 c8ccd4", "mino": "1c1418 342428 54403c 78605a 9c8474 c4b09c", "mino2": "181014 2c1e22 463430 64504a 86706a", "golem": "14161e 30323c 54565e 80807e a8a698 d4d0ba", "runa": "1c7cc0 3cc8e8 b4fcf4", "lava": "d8401c ff8a24 ffe070", "quitina": "12140c 262c14 3c481c 5a6c24 80963a b0c458", "quitina2": "16100e 2c2018 48341e 6c5230 98804e", "lona": "10283a 1a4844 2c6c48 50944c 8cba58", "ferrugem": "221a1c 48362c 746050 9c8a78 ccc0ac",
 "gente": "3c1c20 74403a ac6c50 d89870 f4c098 ffe4c4", "zumbi": "10201e 28443c 487060 74a07c a4cc9c d4ecc0", "ogro": "0c201c 163824 22562c 35743a 559a4c 8cc070", "tigre": "34141c 74301c b4581c e0862c f6ac50 ffd488", "tigreb": "4c3a38 84705c bca484 e4d0a8 f8ecd0", "rato": "1c1a20 3a363c 5c565c 847c7e aca4a0 d4ccc4",
 "formiga": "1c0a10 440e14 78181a a82c1c d45426 f49040", "formiga2": "120810 2c0e18 501620 7c261e a84a2c", "palha": "3a2214 6c4418 a07020 d09a30 ecc054 fce494", "azul": "141838 20306a 2c5098 4080c4 74b4e0 b8e4f0", "roxo": "1c1038 341a5c 542c84 7c48ac a878cc d4b0e8", "creme": "4a3a54 806c70 b4a08c dccaa8 f4ecd0 fffdf0", "verde": "0e2230 1a3c3c 2a5a40 46804a 74a85c acd084", "cinza": "161830 2a2e48 444a64 687088 949cac c4ccd0", "preto": "0c1424 16262e 22403c 365c4c 548064 7ea888",
 "loiro": "4a2438 8c5030 c88a38 ecc050 fce48c", "ruivo": "34142c 6c2430 a8442c d87434 f4a850", "castanho": "1c1218 38242a 5c4038 84604c b08c68", "branco": "3c3c60 7880a0 b0b8c8 dce4e4 ffffff", "verdecab": "0a2420 14482c 247434 44a03c 7ccc4c", "pena": "08202c 0c4048 126a68 1ea088 50d0a4 a4f0c8", "asa": "5470a8 88a8d8 b0d4f0 dcf0fc ffffff", "cristal": "5c1c98 9c3cdc d880ff fad0ff", "azulluz": "1c60d0 40b0ff a8f0ff ffffff", "verdeluz": "1c8c3c 4cdc50 b4ff8c", "larluz": "d0581c ffa030 ffe488",
 "carne": "3a1028 6c1c34 a83844 d46058 f09880", "pedrao": "24181a 4c3428 7c5834 ac8044 d0a860", "malha": "202024 44444a 78787c a8a8a4 d4d4cc", "neve": "3c5088 6884b4 98b4d4 c4dcec e8f4fa ffffff", "gelo": "1c4c94 3484c8 6cbce8 b0e8fa f0ffff", "areia": "3a2c20 6a5638 988058 bca478 d8c8a0 f0e6c8", "cinzas": "14101e 241c2c 3a2e3e 544650 746468 9c8c88",
 "cogumelo": "5c1238 a4283a e05838 ffa860"}.items()}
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
def fina(R):                                                        # tom intermediario entre cada par da paleta
    s = []
    for a, b in zip(R, R[1:]): s += [a, tuple((p + q) // 2 for p, q in zip(a, b))]
    return np.array(s + [R[-1]])
def cortes_finos(L): c = CORTES[L]; m = [c[0] - .07] + [x for a, b in zip(c, c[1:]) for x in (a + (b - a) * .16, a + (b - a) * .66)] + [c[-1] + .04]; return m
def borra(a, r):
    for ax in (0, 1): c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in (0, 1)], mode="edge"), ax); a = (np.take(c, range(2 * r + 1, c.shape[ax]), ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), ax)) / (2 * r + 1)
    return a
def pintar(P, silhueta=True, corte=.05):
    mat = P[..., 0].astype(int); parte, z, lx, ly, lz, luz = [P[..., i].copy() for i in range(1, 7)]; nor = P[..., 7:10]; cheio = mat > 0; H, W = mat.shape
    nor = nor / np.maximum(1e-6, np.linalg.norm(nor, axis=-1, keepdims=True)); DIR = np.array((.612, -.612, .5)); DTA = np.array((.707, .707, 0))
    v = np.clip((luz - .18) / .66, 0, 1); v = v + (1 - v) * .40 * np.clip(nor @ np.array((.68, -.06, .55)), 0, 1)
    zc = np.where(cheio, z, 0); n = borra(cheio.astype(float), 6); fundo = np.where(cheio, borra(zc.astype(float), 6) / np.maximum(n, .05), 0); v -= np.clip((z - fundo) * 1.1, 0, .20) * cheio          # sombra nas dobras
    v += .20 * np.clip((nor @ DTA - .45) * 2, 0, 1) * np.clip((.55 - nor @ DIR) * 2.5, 0, 1)                                                                                                       # luz de recorte na borda direita
    e = lambda n: mat == I[n]; f = lambda k: onda3(lx * k + parte * 3.1, ly * k, lz * k) - .5
    v += np.where(e("pele") | e("mino"), f(9) * .10, f(12) * .16)
    m = e("pele") & (parte == 1) & (np.abs(ly - .07 - (lz - .2) * .25) < .032) & (lx > 0); mat[m] = I["pintura"]
    m = e("pele") & (parte == 4) & (np.floor((lz + ly * .7) * 17) % 2 == 0) & (np.abs(ly - .20) < .11); mat[m] = I["pintura"]
    m = e("pele") & ((parte == 11) | (parte == 41)) & (np.abs(lz + .21) < .022); mat[m] = I["pintura"]
    for n_ in ("cabelo", "pelo"): m = e(n_); v[m] += (f(26) * .30)[m]
    for n_ in ("lobo", "lobo2"): m = e(n_); v[m] += ((onda3(lx * 7, ly * 24, lz * 24 + lx * 9) - .5) * .42)[m]                              # fios seguindo o corpo
    m = e("tigre"); q = np.abs(((lz * 7 + lx * 3 + onda3(lx * 5, ly * 5, lz * 5) * 1.6 + parte * .37) % 1) - .5); m = m & (q < .13) & (onda3(lx * 4 + 9, ly * 4, lz * 4) > .36); mat[m] = I["cabelo"]
    for n_ in ("rato", "tigreb", "pena"): m = e(n_); v[m] += ((onda3(lx * 9, ly * 26, lz * 26) - .5) * .30)[m]
    for n_ in ("formiga", "formiga2", "ogro", "zumbi"): m = e(n_); v[m] += (f(14) * .18)[m]
    for n_ in ("azul", "roxo", "creme", "verde", "cinza", "preto", "palha"): m = e(n_); v[m] += (f(8) * .14)[m]
    for n_ in ("loiro", "ruivo", "castanho", "branco", "verdecab"): m = e(n_); v[m] += (f(26) * .28)[m]
    m = e("gente"); v[m] = (v * .86 + .16)[m]
    for n_ in ("quitina", "quitina2"): m = e(n_); v[m] += (f(20) * .20)[m]
    for n_ in ("madeira", "couro"): m = e(n_); v[m] += (f(17) * .22)[m]
    m = e("aco") & (f(15) > .24); v[m] -= .20
    esc = np.zeros((H, W), int); cla = np.zeros((H, W), int); m = e("ferrugem") & (onda3(lx * 7 + parte, ly * 7, lz * 7) > .56); mat[m] = I["couro"]; v[m] += .10
    m = e("golem"); q = onda3(lx * 4 + parte, ly * 4, lz * 4); v[m] = (v * .94 - .03 + ((parte * 7 % 5) - 2) * .03 + f(14) * .22)[m]; a = m & (q > .78); mat[a] = I["ferrugem"]; a = m & (np.abs(q - .42) < .012); esc[a] = 1; a = m & (q < .17) & (nor[..., 2] > .2); mat[a] = I["capim"]
    for dy, dx in Q:
        zz, pp, mm, nn = viz(z, dy, dx, 999), viz(parte, dy, dx, -1), viz(mat, dy, dx, 0), viz(nor, dy, dx, 0); outro = cheio & (mm > 0) & (pp != parte); mesmo = cheio & (mm > 0)
        esc = np.maximum(esc, np.where(mesmo & (z - zz > corte * 1.4), 3, 0)); esc = np.maximum(esc, np.where(outro & (mm != mat) & (z - zz > .006), 2, 0)); esc = np.maximum(esc, np.where(outro & (mm == mat) & (z - zz > .004) & ((nor * nn).sum(-1) < .90), 1, 0))
        if dy == -1 or dx == -1: cla = np.maximum(cla, np.where(cheio & (zz - z > corte * 1.6) & (v > .42), 1, 0))
    k = np.zeros((H, W), int)
    for n_, i in I.items():
        m = mat == i
        if m.any() and n_ in RAMPA: k[m] = np.searchsorted(cortes_finos(len(RAMPA[n_])), v[m])
    for _ in range(2):
        ig = [np.where((viz(mat, dy, dx, -1) == mat), viz(k, dy, dx, -9), -9) for dy, dx in Q]; so = sum((q == k) for q in ig) == 0; tem = np.max(ig, 0) >= 0; k = np.where(so & tem, np.max(ig, 0), k)
    k = k + np.where(esc > 0, 0, cla) - esc; out = np.zeros((H, W, 4), np.uint8)
    for n_, i in I.items():
        m = mat == i
        if m.any() and n_ in RAMPA: R = fina(RAMPA[n_]); out[m, :3] = R[np.clip(k[m], 0, len(R) - 1)]; out[m, 3] = 255
    if silhueta:
        b = np.zeros((H, W), bool)
        for dy, dx in Q: b |= viz(cheio, dy, dx, False)
        out[b & ~cheio] = (18, 12, 34, 255)
    return out
