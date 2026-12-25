from boneco import *
O = cena("elfo"); M = chefe("elfo")
ante_m = poli((404, 234), (410, 226), (420, 219), (440, 217), (476, 214), (484, 214), (498, 219), (499, 229), (492, 236), (482, 239), (470, 239), (450, 239), (438, 242), (432, 250), (420, 246), (408, 240))
ante = peca(O, ante_m & ~((O[..., 0] > 165) & (O[..., 1] > 125) & (O[..., 2] < 125) & (Y < 219) & (X < 487))); A, B = (411, 232), (494, 226)
flecha_m = poli((499, 220), (638, 220), (645, 218), (662, 222), (662, 227), (645, 231), (640, 228), (499, 227))
flecha = peca(O, flecha_m)
corda = np.zeros((H, W), bool)
for a, b in (((569, 104), (525, 174)), ((498, 232), (569, 356))):
    for k in range(400): x, y = a[0] + (b[0] - a[0]) * k / 399, a[1] + (b[1] - a[1]) * k / 399; corda[round(y), round(x) - 1:round(x) + 2] = True
co = cresce(corda, 2); O0 = O; O = O.copy()
for y in range(219, 229):
    for x in range(516, 540): O[y, x] = O0[217, min(539, x + round((y - 218) * .55))]
L = liso(O, co & ((Y < 176) | (Y > 312) & (X > 540)), 1, 0); L = tapa(L, co & (Y > 229) & (Y <= 314), 4)
L = tapa(L, poli((536, 218), (553, 218), (553, 229), (536, 229)), 5, True)
for y in range(216, 232):
    k = (X[0] >= 553) & (X[0] <= 664) & ((X[0] >= 641) | (y >= 218) & (y <= (226 if 614 < 1 else 227))); L[y, k] = L[215 - (y - 215) % 4 if y > 215 else y][k]
for x in range(535, 560):
    yt = 219 + max(0, x - 538) ** 2 // 42; L[217:yt, x] = L[213, x]; L[yt:yt + 1, x] = hx('1c1410')
def pinta(t, m, cor): t[m & cresce(~m)] = hx("0c1410"); t[m & ~cresce(~m)] = hx(cor)
def copia(t, m, dx, dy): cola(t, peca(O, m), dx, dy)
# o que o antebraco cobria: parede, ombro, gola e cabelo
tira = cresce(ante_m, 2) | poli((432, 238), (468, 238), (466, 262), (432, 262)); C = L.copy()
for y in range(210, 259): x1 = 446 if y < 257 else 425; C[y, 402:x1] = np.median(L[y, 392:400], 0)
z = (X >= 402) & (X < 446) & (Y >= 210) & (Y < 259); C[z] = np.median(np.stack([np.roll(C, k, 0) for k in range(-3, 4)]), 0)[z]
C[poli((447, 222), (482, 216), (484, 250), (474, 258), (451, 258))] = hx("223722"); C[poli((456, 226), (480, 222), (480, 246), (466, 258), (456, 250))] = hx("2c4429"); C[poli((488, 218), (521, 218), (522, 230), (509, 240), (490, 236))] = hx("2c3a2c"); C[poli((500, 218), (519, 218), (517, 221), (502, 221))] = hx("6e4634"); linha(C, (490, 236), (509, 241), "202c24"); linha(C, (509, 241), (522, 231), "202c24"); C[poli((498, 220), (506, 220), (506, 234), (501, 230))] = hx("3a4830"); C[poli((512, 220), (516, 220), (512, 232), (510, 234))] = hx("485632"); linha(C, (509, 219), (508, 239), "202c24"); gola = poli((499, 217), (522, 217), (524, 232), (508, 242), (499, 236)); L[gola & ~cresce(ante_m)] = C[gola & ~cresce(ante_m)]; pass
mecha = poli((476, 241), (490, 241), (493, 254), (490, 262), (484, 272), (477, 272), (476, 262), (481, 252)); rabo = poli((431, 262), (441, 262), (441, 300), (433, 290), (426, 284), (426, 274))
for dx, dy in ((4, -24), (8, -38), (14, -46), (20, -52)): copia(C, rabo, dx, dy)
for dx, dy in ((-24, -30), (-16, -34), (-9, -30), (-14, -20), (-3, -22), (0, -8)): copia(C, mecha, dx, dy)
PAL = [hx(c) for c in ("18180c", "202c24", "2c3a2c", "3a4830", "485632", "56643c", "687648")]; COU = [hx(c) for c in ("16100c", "2c211b", "3c3024", "4c3c2e", "5c4a38", "7a6858", "9a8a78")]
def manga(t, S, E):
    """braco de cima: manga com volume, dobras e ombreira de couro com dois frisos (luz sempre de cima, a esquerda)"""
    S, E = np.array(S, float), np.array(E, float); L = max(14, np.hypot(*(E - S))); u = (E - S) / np.hypot(*(E - S)); v = np.array((-u[1], u[0])); al = (X - S[0]) * u[0] + (Y - S[1]) * u[1]; pe = (X - S[0]) * v[0] + (Y - S[1]) * v[1]
    k = np.clip(al / L, 0, 1); w = 9.2 + 2.6 * np.sin(np.pi * np.clip(k * 1.15 + .12, 0, 1)); dentro = np.where(al < 0, al ** 2 + pe ** 2 <= 10.5 ** 2, np.where(al > L, (al - L) ** 2 + pe ** 2 <= 81, abs(pe) <= w))
    n = np.clip(pe / w, -1, 1); luz = n * (v @ (-.45, -.89)) + np.sqrt(1 - n * n) * .55 + (al < 0) * al / 10 * (u @ (-.45, -.89))
    ruga = np.sin(al * .62 + 1.7 * np.sin(pe * .42)) * .16 + np.sin(al * .27 - pe * .5 + 1) * .13; f = np.clip(np.round((luz + ruga) * 3.1 + 2.1), 1, 6).astype(int)
    q = al - pe * pe * -.045; f = np.where((abs(q - L * .62) < .8) & (abs(pe) < w * .75), np.maximum(1, f - 2), f)      # dobra perto do cotovelo
    c = np.array(PAL)[f]; cap = 4; o = np.where(q < -99, 1, 0) & dentro; fc = np.clip(np.round((luz + .1 * np.sin(al * 1.1 + pe)) * 2.3 + 2), 1, 4).astype(int); fc = np.where((abs(q - cap + 1.5) < .8) | (abs(q - cap + 6.5) < .8), np.clip(fc + 2, 3, 6), fc); fc = np.where((abs(q - cap + .1) < .7) | (abs(q - cap + 5) < .7), 0, fc)
    c = np.where(o[..., None] > 0, np.array(COU)[fc], c); t[cresce(dentro) & (al > 3)] = PAL[0]; t[dentro] = c[dentro]
def disco(t, c, r, cor): t[(X - c[0]) ** 2 + (Y - c[1]) ** 2 <= r * r] = hx(cor)
cachos = (X > 453) & (X < 494) & (Y > 211) & (Y < 266) & (C[..., 0] > 100) & (C[..., 0].astype(int) - C[..., 2] > 45) & (C[..., 1] > 60); cachos = cresce(cachos) & (X > 453) & ((C.max(-1) < 60) | cachos)
T1, T2 = (568, 103), (568, 356); cabeca = M & (Y < 219) & (X > 455)
def fle(t, base, ang, corte=None):
    import math; d = np.array((math.cos(math.radians(ang)), math.sin(math.radians(ang)))); b = np.array(base, float)
    vara(t, b, b + d * 142, [(-3, 3, "14100e"), (-1, 1, "6b5440")], corte); pass
    if corte is None: osso(t, flecha, (642, 224), (662, 224), b + d * 142, b + d * 162)
def pose(E, H_, corda=None, voa=None, na_mao=None, corte=None, S=(462, 246), braco=True):
    """corda: ponto puxado, ou numero = tremor da corda solta"""
    t = (C if braco else L).copy()
    if corda is None: corda = 0
    if isinstance(corda, tuple): linha(t, T1, corda, "e8e2cc", ~cabeca); linha(t, corda, T2, "e8e2cc")
    else: k = ~((Y > 229) & (Y < 262)); linha(t, T1, (568 + corda, 229), "e8e2cc", k); linha(t, (568 + corda, 229), T2, "e8e2cc", k)
    if na_mao and corte is not None: fle(t, *na_mao, corte)
    if braco: manga(t, S, E)
    if braco: t[cachos] = C[cachos]
    if na_mao and corte is None: fle(t, *na_mao)
    if braco: osso(t, ante, A, B, E, H_)
    if voa: fle(t, (voa, 224), 0); [vara(t, (voa - 34 - 14 * i, 221 + 6 * i), (voa - 6, 221 + 6 * i), [(0, 1, "8fb0a0")]) for i in range(2)]
    return t
R = lambda x, E: pose(E, (x, 226), (x + 3, 224), None, ((x + 1, 224), 0)); alj = Y < 206
P = dict(a=O, s1=pose(0, 0, 5, 560, braco=False), s2=pose(0, 0, -4, 760, braco=False), s3=pose(0, 0, 2, 930, braco=False), s4=pose(0, 0, braco=False), g1=pose((408, 226), (464, 200)), g2=pose((406, 208), (442, 178)), g3=pose((406, 206), (438, 172)),
    p1=pose((408, 196), (436, 150), None, None, ((436, 146), 84), alj), p2=pose((412, 188), (440, 118), None, None, ((440, 114), 80), alj), v1=pose((424, 196), (478, 140), None, None, ((474, 138), 48)), v2=pose((446, 218), (520, 178), None, None, ((514, 176), 22)), n1=pose((476, 246), (556, 218), None, None, ((552, 216), 4)), n2=R(562, (480, 248)), t1=R(546, (464, 246)), t2=R(526, (444, 242)), t3=R(508, (426, 237)))
SEQ = [("a", 1100), ("s1", 50), ("s2", 50), ("s3", 60), ("s4", 260), ("g1", 90), ("g2", 90), ("g3", 170), ("p1", 90), ("p2", 130), ("v1", 90), ("v2", 90), ("n1", 100), ("n2", 200), ("t1", 90), ("t2", 90), ("t3", 100)]
if __name__ == "__main__": folha([P[k] for k in ("s4", "g1", "g3", "p1", "p2", "v1", "v2", "n1", "n2", "t2")], (395, 80, 200, 220), "z_elfo.png", 5); i = Image.open("z_elfo.png"); i.resize((i.width * 2, i.height * 2), 0).save("z_elfo.png")
