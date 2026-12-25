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
fre = frente()
def martelo(t, F, ang, Lh, frontal=True):
    d = np.array((math.cos(math.radians(ang)), math.sin(math.radians(ang)))); F = np.array(F, float)
    vara(t, F - d * 38, F + d * (Lh + 6), [(-7, 7, "0b0a10"), (-5, 5, "64402a"), (-5, -2, "8a5f3a"), (3, 5, "3f2519")])
    for q in range(-34, int(Lh), 9): vara(t, F + d * q, F + d * (q + 3), [((q * 7) % 5 - 3, (q * 7) % 5 - 1, "4a2c1c")])
    osso(t, pomo, (366, 244), (350, 254), F - d * 34, F - d * 53)
    if frontal: osso(t, fre, (467, 300), (517, 300), F + d * Lh, F + d * (Lh + 50)); return d
    osso(t, cabeca, (518, 160), (562, 137), F + d * Lh, F + d * (Lh + 49.6)); return d
def base(dy): t = fundo.copy(); cola(t, estica(corpo, dy, 325, 355)); t[Y >= 356] = O[Y >= 356]; return t
def erguido(dx, dy, ang, Lh, corpo_dy=0, atras=False):
    t = base(corpo_dy); F = np.array((398 + dx, 226 + dy), float)
    if not atras: martelo(t, F, ang, Lh)
    cola(t, dobrado, dx, dy); cola(t, ombro, 0, corpo_dy + (dy + 2) // 3)
    if atras: martelo(t, F, ang, Lh, False); c = estica(peca(O, M & ~braco & ~cabo_m & (Y < 218) & (X > 446)), corpo_dy, 325, 355); cola(t, c); cola(t, dobrado, dx, dy)
    a = math.radians(-27.5 + (ang + 27.5) * .6); osso(t, punho, (398, 226), (442, 203), F, F + np.array((math.cos(a), math.sin(a))) * 49.6); return t
def descido(g, ang, Lh, dy=0):
    t = base(dy); a = math.radians(g); r = lambda v: np.array((v[0] * math.cos(a) - v[1] * math.sin(a), v[0] * math.sin(a) + v[1] * math.cos(a))); S = np.array(PV) + (0, dy); em = lambda q: S + r((q[0] - PV[0], q[1] - PV[1])); F = em(MV); W_ = em(PUL); h = math.radians(g - max(0, min(55, g - ang - 8))); rh = lambda q: W_ + np.array(((q[0] - PUL[0]) * math.cos(h) - (q[1] - PUL[1]) * math.sin(h), (q[0] - PUL[0]) * math.sin(h) + (q[1] - PUL[1]) * math.cos(h))); G = rh(CAB)
    osso(t, longo, PV, MV, S, F); o = math.radians(g * .55); C0 = np.array((425, 212 + dy)); osso(t, ombro, (425, 212), (425, 252), C0, C0 + np.array((-math.sin(o), math.cos(o))) * 40); martelo(t, G, ang, Lh); osso(t, mao_l, PUL, (387, 350), W_, rh((387, 350))); return t
def respira(dy): t = O.copy(); cola(t, estica(peca(O, M), dy, 325, 355)); t[Y >= 356] = O[Y >= 356]; return t
P = dict(a=O, a2=respira(-1), w=erguido(0, -3, -44, 118, 0, True), b=erguido(-3, -10, -70, 96, -2), b2=erguido(-3, -14, -80, 98, -4), c=erguido(-14, -6, -52, 116, -1), c2=descido(54, -27, 118, 1), d=descido(34, 0, 118, 3), e=descido(34, 0, 118, 2), r=descido(39, -8, 115, 1), m=descido(54, -30, 116, 0))
bate = [("b", 90), ("b2", 240), ("c", 40), ("c2", 40), ("d", 150), ("e", 130), ("r", 90), ("m", 80), ("c", 60)]
SEQ = [("a", 500), ("a2", 700), ("a", 500), ("w", 110)] + bate * 4 + [("b", 80), ("w", 110)]
if __name__ == "__main__": folha([P[k] for k in ("w", "b2", "c", "c2", "d", "r", "m", "a")], (280, 30, 260, 350), "z_anao.png", 4); i = Image.open("z_anao.png"); i.resize((i.width * 2, i.height * 2), 0).save("z_anao.png")
