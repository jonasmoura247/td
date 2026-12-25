from boneco import *
O = cena("goblin"); M = chefe("goblin")
mao_m = poli((428, 318), (446, 316), (456, 334), (464, 338), (472, 348), (472, 362), (464, 368), (454, 366), (446, 354), (443, 342), (434, 332)); mao = peca(O, mao_m)
C = tapa(O, cresce(mao_m, 1) & (Y > 333), 7)                  # joelho e tunica atras da mao
jo = poli((446, 346), (453, 352), (455, 366), (452, 378), (446, 378)); C[jo & cresce(mao_m, 1)] = hx("4f8a32"); C[jo & cresce(mao_m, 1) & (Y > 357)] = hx("3f7030"); k = poli((454, 350), (456, 356), (456, 376), (455, 376), (455, 358)) & cresce(mao_m, 1); C[k] = hx("0c0a10")
ore_m = poli((431, 212), (446, 214), (468, 226), (477, 234), (476, 262), (470, 262), (462, 250), (448, 236), (434, 218)); ore = peca(O, ore_m); Csem = tapa(C, cresce(ore_m, 1) & (X < 474), 8)
def gira(p, piv, g):
    import math; b = (piv[0] + 40, piv[1]); return lambda t: osso(t, p, piv, b, piv, (piv[0] + 40 * math.cos(math.radians(g)), piv[1] + 40 * math.sin(math.radians(g))))
def pose(g=0, dy=0, olho=0, o=0):
    t = (Csem if o else C if g else O).copy()
    if o: gira(ore, (474, 250), o)(t)
    if olho:
        for m in (poli((484, 247), (490, 247), (498, 251), (498, 255), (488, 255)), poli((517, 254), (531, 254), (531, 259), (519, 260))): t[m] = hx("4f8530"); ys = np.where(m.any(1))[0].max(); t[m & (Y >= ys - 1)] = hx("16301a")
    if dy: c = estica(peca(t, M & ~mao_m), dy, 322, 338); b = t.copy(); cola(b, c); t = b
    if g: gira(mao, (437, 322), g)(t)
    elif o: cola(t, mao)
    return t
P = dict(a=O, ar=pose(0, 1), p=pose(0, 1, 1), u1=pose(-12, 1), u2=pose(-26, 1), o=pose(0, 0, 0, -7), o2=pose(0, 0, 0, 5))
toque = [("u1", 60), ("u2", 100), ("u1", 45), ("ar", 170)]
SEQ = [("a", 500), ("ar", 500)] + toque * 4 + [("ar", 350), ("p", 130), ("ar", 200), ("a", 700), ("o", 90), ("o2", 90), ("o", 90), ("a", 500), ("ar", 300)] + toque * 2 + [("p", 420), ("ar", 300), ("a", 500)]
if __name__ == "__main__": folha(list(P.values()), (415, 200, 160, 190), "f_goblin.png", 4); i = Image.open("f_goblin.png"); i.resize((i.width * 2, i.height * 2), 0).save("f_goblin.png")
