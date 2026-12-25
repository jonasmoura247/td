from boneco import *
import math
O = cena("anao"); M = chefe("anao")
braco = poli((333, 248), (352, 239), (372, 231), (373, 218), (384, 206), (402, 203), (412, 210), (452, 187), (453, 206), (444, 214), (445, 250), (436, 262), (435, 284), (415, 293), (400, 297), (384, 289), (374, 272), (375, 251), (355, 270), (338, 270))
cabo_m = poli((505, 113), (540, 91), (549, 91), (569, 96), (571, 108), (574, 121), (581, 121), (587, 130), (586, 142), (593, 160), (599, 167), (599, 177), (565, 197), (554, 194), (536, 187), (534, 172), (524, 173), (514, 156), (522, 146), (526, 143), (515, 128), (505, 122))
pomo = peca(O, poli((334, 250), (338, 245), (355, 240), (364, 254), (352, 268), (340, 269), (335, 262)))
punho = peca(O, poli((374, 226), (378, 215), (388, 208), (400, 204), (410, 207), (414, 218), (421, 225), (420, 233), (412, 240), (405, 247), (385, 249), (382, 243), (384, 238), (376, 232)))
ante = peca(O, poli((377, 248), (396, 252), (412, 244), (418, 262), (427, 262), (432, 272), (425, 285), (412, 293), (400, 297), (386, 290), (380, 281), (375, 272)))
cabeca = peca(O, cabo_m & ~(M & poli((500, 140), (524, 140), (524, 180), (500, 180))))
ombro = espelha(peca(O, poli((532, 222), (536, 206), (546, 199), (556, 197), (578, 210), (592, 224), (593, 236), (580, 241), (557, 257), (546, 254), (532, 243))), 975)
biceps = espelha(peca(O, poli((548, 253), (578, 240), (588, 236), (597, 250), (606, 270), (602, 279), (566, 279), (555, 276))), 975)
corpo = peca(O, M & ~braco & ~cabo_m)
_v = cresce(braco, 3) & (X < 353); _f = liso(O.swapaxes(0, 1), _v.T, 2, 1).swapaxes(0, 1)
fundo = liso(_f, ~_v & cresce(braco | cabo_m | M & (Y < 356) & ~poli((560, 300), (640, 300), (640, 356), (560, 356)), 3) & (Y < 356))
# braco estendido = o outro braco dele, espelhado inteiro; braco erguido = o braco dobrado da propria arte
est = poli((549, 262), (560, 258), (566, 250), (576, 243), (585, 236), (590, 240), (596, 247), (597, 254), (602, 262), (607, 270), (607, 277), (611, 283), (611, 291), (607, 292), (607, 304), (606, 312), (609, 322), (609, 334), (605, 342), (598, 348), (590, 351), (583, 351), (574, 350), (572, 345), (577, 340), (577, 334), (574, 328), (566, 327), (563, 330), (562, 322), (566, 315), (572, 309), (571, 304), (567, 303), (567, 295), (564, 293), (564, 284), (567, 281), (565, 276), (558, 281), (556, 278), (550, 268))
longo = espelha(peca(O, est & (Y < 313)), 975); mao_l = espelha(peca(O, est & (Y > 306)), 975); PUL = (387, 310); CAB = (393, 337); PV = (405, 232); MV = (385, 332)
dobrado = peca(O, poli((378, 243), (396, 252), (412, 244), (420, 236), (430, 246), (444, 250), (445, 262), (436, 270), (432, 284), (415, 293), (400, 297), (384, 289), (374, 272), (376, 250)))
# cabeca vista de frente: painel de runas endireitado e as duas faces de bater, chatas, em cima e embaixo
def frente():
    p = np.zeros((H, W, 4), np.uint8); g = s2x(s2x(peca(O, cabo_m)[90:200, 500:602])); Q = np.array(((537, 127), (569, 112), (591, 164), (561, 178)), float); cx, cy = 500, 300
    r = lambda x, y, w, h, c: p.__setitem__((slice(y, y + h), slice(x, x + w)), (*hx(c), 255))
    r(cx - 24, cy - 34, 48, 68, "0b0a10"); r(cx - 22, cy - 32, 5, 64, "33363f"); r(cx - 17, cy - 32, 39, 64, "5c6064")
    for j in range(58):
        for i in range(35):
            u, v = (i + .5) / 35, (j + .5) / 58; x, y = (Q[0] * (1 - u) + Q[1] * u) * (1 - v) + (Q[3] * (1 - u) + Q[2] * u) * v; q = g[int((y - 90) * 4), int((x - 500) * 4)]
            if q[3]: p[cy - 29 + j, cx - 15 + i] = q
    for y0, cima in ((cy - 50, 1), (cy + 31, 0)):
        r(cx - 30, y0, 60, 20, "0b0a10"); r(cx - 28, y0 + 2, 56, 16, "7d8280"); r(cx - 28, y0 + 2, 56, 4, "b4bab2"); r(cx - 28, y0 + 14, 56, 4, "4a4d55"); r(cx - 28, y0 + 2, 3, 16, "5c6064"); r(cx + 26, y0 + 2, 2, 16, "c98a62")
        for q in range(9): r(cx - 22 + q * 5 + q * q % 3, y0 + 7 + q * 5 % 7, 2, 1, ("979c98", "63676a")[q % 2])
    r(cx - 34, cy - 9, 12, 18, "0b0a10"); r(cx - 33, cy - 7, 9, 14, "6d7274"); r(cx - 33, cy - 7, 9, 4, "aab0aa"); r(cx - 30, cy - 7, 2, 14, "3a3d45"); return p
# ---- pose nova: ele fica a direita da bigorna e o martelo de uma mao desce para fora do corpo ----
S = 110; mv = lambda p: np.roll(p, S, 1); ORIG = O; fre = frente()[::-1]; fre = np.roll(fre, 300 - 239, 0)
tz = poli((516, 349), (527, 339), (539, 340), (555, 331), (578, 326), (580, 350), (548, 353), (541, 362), (526, 362), (530, 355), (519, 355))
tenaz = mv(peca(O, tz & (Y >= 325) & ~((O[..., 0] > 150) & (O[..., 1] > 40) & (X < 531))))
M = (M | poli((470, 203), (506, 203), (506, 218), (470, 218))) & ~poli((426, 180), (453, 180), (453, 203), (448, 212), (428, 212))
corpo = mv(peca(O, M & ~braco & ~cabo_m & ~(tz & (X < 562)) & ~((X < 552) & (Y > 349) & (O[..., 0] > 190))))
ombro, biceps, longo, mao_l, dobrado, punho = map(mv, (ombro, biceps, longo, mao_l, dobrado, punho))
PV, MV, PUL, CAB = ((x + S, y) for x, y in ((405, 232), (385, 332), (387, 310), (393, 337))); OMB = (425 + S, 212)
def cenario():
    c = O.copy(); c[Y < 356] = _f[Y < 356]; m = cresce(braco | cabo_m | chefe("anao") | poli((406, 296), (436, 296), (436, 330), (406, 330)), 4) & (Y < 356) & (X > 352); p = c.copy()      # parede refeita: tijolo e molduras copiados do lado limpo
    p[:146] = O[Y, np.clip(X - 130, 0, W - 1)][:146]; p[146:186] = np.median(O[146:186, 418:436], 1)[:, None]; p[186:296] = hx("756556"); esc = np.median(O[180:185, 418:436], (0, 1)); p[(Y >= 186) & poli((398, 186), (566, 186), (556, 206), (520, 216), (452, 222), (408, 208))] = esc
    p[(Y >= 186) & (Y < 296) & poli((372, 262), (430, 244), (560, 250), (604, 266), (604, 296), (372, 296))] = hx("66594f"); p[296:356] = np.median(O[296:356, 394:404], 1)[:, None]; e = (X > 574) & (Y >= 131) & (Y < 200); p[e] = O[Y, np.clip(973 - X, 0, W - 1)][e]
    for x in (450, 520, 588): p[320:356, x] = O[320:356, 388]
    c[m] = p[m]
    AE = [(413, 435), (420, 443), (423, 453), (419, 462), (412, 468), (396, 470), (386, 474)]; AD = [(561, 435), (553, 443), (550, 453), (554, 462), (562, 468), (578, 470), (588, 474)]
    fE, fD = poli(*AE, (381, 470), (383, 456), (395, 447), (401, 435)), poli(*AD, (591, 470), (589, 456), (579, 447), (572, 435)); bp = peca(O, fD)
    c[fE] = O[441, 384]; c[fD] = O[441, 592]
    for A in (AE, AD):
        for a, b in zip(A, A[1:]): vara(c, a, np.array(b) + .01, [(-.8, .8, "0b0a10")])
    chifre = poli((580, 340), (690, 340), (690, 380), (650, 403), (617, 419), (584, 428)); ch = poli((612, 400), (640, 400), (636, 438), (620, 438)) & ~chifre
    c[poli((598, 464), (656, 462), (674, 469), (650, 477), (602, 475))] = hx("5e5048"); c[cresce(ch) & ~chifre & (Y > 405)] = hx("0b0a10"); c[ch] = hx("33241d"); c[ch & (X > 621) & (X < 631)] = hx("4a3428"); cola(c, bp, 62, 1)
    # tampo limpo da bigorna e a lamina nova, em brasa na ponta que apanha
    top = poli((406, 359), (570, 359), (578, 376), (398, 376)); q = top & (O[..., 0].astype(int) - O[..., 2] > 28); c[q] = hx("6a6562"); return c
CEN = cenario()
def lamina(t):
    for esc, cor in ((1, "b8502a"), (.72, "e8703a"), (.45, "ff9a48")): t[((X - 446) / (52 * esc)) ** 2 + ((Y - 368) / (9 * esc)) ** 2 + ((X * 7 + Y * 13) % 5) * .03 < 1] = hx(cor)
    y = lambda x: 370 - (x - 408) * .075; xs = X[0]; mei = y(X)
    esp = np.where(X < 420, (X - 404) * .32, 5.0); k = (X >= 405) & (X < 636)
    t[k & (abs(Y - mei) < esp + 1.4)] = hx("1a0f10"); cores = [(452, "fff3b0", "ffd84a"), (478, "ffd84a", "ffa52e"), (502, "ff9a34", "f0642a"), (524, "e8502a", "b8342a"), (548, "9a3430", "6e2c34"), (637, "7d8280", "4e525a")]; a = 404
    for b, c1, c2 in cores: z = k & (X >= a) & (X < b); t[z & (abs(Y - mei) < esp)] = hx(c2); t[z & (Y - mei < -.5) & (abs(Y - mei) < esp)] = hx(c1); a = b
def inclina(p, k): d = np.round(k * np.clip((345 - Y[:, 0]) / 180, 0, 1.2)).astype(int); return p[Y, np.clip(X - d[:, None], 0, W - 1)]
def base(k, dy):
    t = CEN.copy(); c = inclina(estica(corpo, dy, 325, 355), k); cola(t, c)
    saia = c[np.clip(Y - 13, 0, H - 1), X]; z = (Y >= 356) & (Y < 367) & (X > 580) & (X < 664) & (saia[..., 3] > 0) & ~poli((570, 359), (614, 360), (616, 362), (650, 363), (680, 365), (680, 380), (570, 380)); t[z] = saia[z][:, :3]
    t[(Y >= 356) & (X <= 578)] = CEN[(Y >= 356) & (X <= 578)]; lamina(t); cola(t, tenaz); return t
def martelo(t, F, ang, Lh=40):
    d = np.array((math.cos(math.radians(ang)), math.sin(math.radians(ang)))); F = np.array(F, float)
    vara(t, F - d * 24, F + d * (Lh + 4), [(-6, 6, "0b0a10"), (-4, 4, "64402a"), (1, 4, "8a5f3a"), (-4, -2, "3f2519")])
    for q in range(-20, Lh, 8): vara(t, F + d * q, F + d * (q + 3), [((q * 7) % 4 - 2, (q * 7) % 4, "4a2c1c")])
    osso(t, pomo, (366, 244), (350, 254), F - d * 20, F - d * 34, .8); osso(t, fre, (467, 300), (517, 300), F + d * Lh, F + d * (Lh + 42), .84)
def erguido(dx, dy, ang, k=0, cy=0):
    t = base(k, cy); F = np.array((398 + S + dx + k, 226 + dy), float); martelo(t, F, ang); cola(t, dobrado, dx + k, dy); cola(t, ombro, k, cy + (dy + 2) // 3)
    a = math.radians(-27.5 + (ang + 60) * .5); osso(t, punho, (398 + S, 226), (442 + S, 203), F, F + np.array((math.cos(a), math.sin(a))) * 49.6); return t
def descido(g, ang, k=0, dy=0, gm=None):
    t = base(k, dy); gm = g if gm is None else gm; R = lambda v, a: np.array((v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))); P0 = np.array(PV); A = P0 + (k, dy); a, h = math.radians(g), math.radians(gm); em = lambda q: A + R(np.array(q) - P0, a)
    F, U = em(MV), em(PUL); rh = lambda q: U + R(np.array(q) - PUL, h); G = rh(CAB); osso(t, longo, PV, MV, A, F); o = a * .55; C0 = np.array(OMB) + (k, dy); osso(t, ombro, OMB, (OMB[0], 252), C0, C0 + np.array((-math.sin(o), math.cos(o))) * 40); martelo(t, G, ang); osso(t, mao_l, PUL, (PUL[0], 350), U, rh((PUL[0], 350))); return t
P = dict(a=descido(-3, 180, 0, 0), a2=descido(-3, 180, 0, -1), w=descido(38, 212, 1, 0, 55), b=erguido(-4, -8, -92, 3, -1), b2=erguido(-2, -14, -72, 5, -3), c=erguido(-14, -2, -122, 0, 0), c2=descido(46, 212, -3, 1, 62), d=descido(-3, 180, -7, 4), e=descido(-3, 180, -7, 3), r=descido(12, 188, -4, 2))
O = P["a"]
bate = [("w", 70), ("b", 80), ("b2", 260), ("c", 40), ("c2", 40), ("d", 150), ("e", 120), ("r", 90)]
SEQ = [("a", 500), ("a2", 700), ("a", 400)] + bate * 4
if __name__ == "__main__": folha([P[k] for k in ("a", "w", "b", "b2", "c", "c2", "d", "r")], (340, 60, 400, 430), "z_anao.png", 4); Image.fromarray(np.hstack([P["a"][80:490, 330:760], P["d"][80:490, 330:760]])).resize((1720, 820), 0).save("z1.png")
