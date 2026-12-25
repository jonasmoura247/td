"""Personagens com o mesmo corpo base: raca + roupa + arma. Uso: gente.py -- <nome> <parado|andar|atacar|morrer|teste> <pasta>"""
import sys, os; AQUI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, AQUI); FONTE = open(os.path.join(AQUI, "bichos.py"), encoding="utf8").read().split("globals()[bicho]()"); exec(FONTE[0])
ESCZ = 1.0
def copo(c, r0, r1, alt, mat, p, pai, n=16): torno(c, (c[0], c[1], c[2] + alt), [(0, r0), (1, r1)], mat, p, pai, n)
def corpo(pele, cam, cal, bota="couro", Y=.40, manga=None, ante=None, luva=None, fem=False, bar=0):
    esqueleto_juntas(Y, (.03, 0, 1.36)); L = Y / .40; manga = manga or cam; ante = ante or pele
    elipse((0, 0, 1.18), (.20 + bar * .5, .31 * L, .22), cam, 210, T_); elipse((.02 + bar * .3, 0, .95), (.18 + bar, (.21 if fem else .25) * L + bar * .6, .20), cam, 211, T_)
    if fem: [elipse((.13, s * .11, 1.17), (.11, .115, .10), cam, 212, T_) for s in (1, -1)]
    elipse((0, 0, .74), (.19 + bar * .7, .27 * L + bar * .5, .14), cal, 213, R_); capsula((0, 0, 1.32), (.03, 0, 1.46), .09, .085, pele, 214, T_)
    anel((bar * .2, 0, .82), .20 + bar, .26 * L + bar * .6, .10, .04, "tronco", 215, R_); caixa((.25 + bar * 1.2, 0, .82), (.05, .13, .12), "cobre", 216, R_)
    for l, s in LADOS:
        y, h, p = s * (Y + .05), s * .21, 220 if s > 0 else 240; O, Q, M_, A_, B_ = "ombro" + l, "cotov" + l, "mao" + l, "coxa" + l, "canela" + l
        elipse((0, s * Y, 1.29), (.13, .125, .14), manga, p, O); capsula((0, y, 1.25), (0, y, .98), .105, .09, manga, p + 1, O); capsula((0, y, .94), (0, y, .63), .092, .072, ante, p + 2, Q)
        if luva: torno((0, y, .84), (0, y, .60), [(0, .10), (.1, .13), (.9, .108), (1, .09)], luva, p + 3, Q, 12, liso=False)
        elipse((0, y, .54), (.09, .085, .09), luva or pele, p + 4, M_); elipse((.07, y - s * .05, .55), (.055, .035, .035), luva or pele, p + 5, M_)
        capsula((0, h, .62), (0, h, .38), .135, .105, cal, p + 6, A_); capsula((0, h, .36), (0, h, .14), .10, .085, cal, p + 7, B_)
        if bota: torno((0, h, .33), (0, h, .04), [(0, .13), (.12, .15), (.24, .125), (1, .12)], bota, p + 8, B_, 12, liso=False)
        elipse((.08, h, .06), (.19, .11, .075), bota or pele, p + 9, B_)
def rosto(pele, sob="castanho", olho="boca", orelha=1, branco=True):
    elipse((.04, 0, 1.62), (.235, .225, .24), pele, 200, C_); elipse((.10, 0, 1.50), (.17, .165, .12), pele, 200, C_); elipse((.285, 0, 1.56), (.05, .04, .05) if orelha < 2 else (.10, .045, .05), pele, 201, C_); elipse((.262, 0, 1.462), (.02, .036, .011), "carne" if pele == "gente" else "boca", 202, C_)
    for s in (1, -1):
        if branco: elipse((.262, s * .09, 1.62), (.03, .046, .052), "fio", 203, C_)
        else: elipse((.262, s * .09, 1.622), (.03, .062, .058), "boca", 206, C_)
        elipse((.285, s * (.072 if branco else .083), 1.615), (.02, .034 if branco else .036, .054 if branco else .036), olho, 204, C_); caixa((.268, s * .095, 1.692), (.04, .11, .028), sob, 205, C_, ("X", s * 10))
        if orelha == 1: elipse((.02, s * .235, 1.60), (.045, .035, .06), pele, 206, C_)
        else: q = (.42, 1.74) if orelha == 1.5 else (.64, 1.76); torno((.02, s * .20, 1.60), (-.08, s * q[0], q[1]), [(0, .06), (.35, .085), (1, .008)], pele, 206, C_, 10, (1, .55))
CHAPEU = "mineiro" in bicho or "bucaneiro" in bicho or "elfo_mago" in bicho or bicho == "pirata"
def cabelo(m, est="curto"):
    if not CHAPEU: elipse((-.035, 0, 1.69), (.25, .245, .20), m, 300, C_)
    P = []
    for k in range(46):
        z = 1 - .95 * (k + .5) / 46; a = k * 2.4; q = math.sqrt(1 - z * z); d = (q * math.cos(a), q * math.sin(a), z)
        if d[0] < .72 and not (CHAPEU and z > .3): P.append(((-.03 + d[0] * .22, d[1] * .22, 1.68 + d[2] * .18), (d[0] - .5, d[1], d[2] - .35)))
    tufos(P, .15, .06, m, 301, C_); CHAPEU or tufos([((.17, y * .06, 1.84 - abs(y) * .02), (.75, .45 + y * .1, -.5)) for y in range(-3, 4)], .15, .055, m, 302, C_)
    if est == "longo": tufos([((-.16 + .04 * (k % 3), (k % 7 - 3) * .07, 1.66 - k // 7 * .11), (-.35, (k % 7 - 3) * .10, -1)) for k in range(35)], .30, .085, m, 303, C_)
    if est == "tranca":
        for s in (1, -1): tubo([(.02, s * .22, 1.52), (.10, s * .28, 1.36), (.17, s * .24, 1.18), (.20, s * .22, 1.04)], [.06, .055, .045, .012], m, 304, C_, 8); elipse((.18, s * .23, 1.12), (.04, .04, .025), "vermelho", 305, C_)
    if est == "rabo": elipse((-.27, 0, 1.78), (.07, .07, .07), "vermelho", 305, C_); tubo([(-.24, 0, 1.78), (-.42, 0, 1.80), (-.52, 0, 1.60), (-.50, 0, 1.32)], [.06, .10, .10, .015], m, 304, C_, 9); tufos([((-.50, y * .05, 1.55 - .06 * abs(y)), (-.4, y * .2, -1)) for y in (-1, 0, 1)], .26, .06, m, 304, C_)
    if est == "moicano": tufos([((.16 - k * .07, 0, 1.86 + .03 * math.sin(k)), (-.35, 0, 1)) for k in range(7)], .26, .075, m, 304, C_)
def barba(m, g=1):
    elipse((.15, 0, 1.44), (.15, .18, .11), m, 310, C_); tufos([((.265, s * .06, 1.505), (.3, s, -.35)) for s in (1, -1)], .15, .045, m, 311, C_)
    for k in range(1 + g * 2): tufos(leque((.10, 0, 1.44 - k * .075), .15 - k * .01, .17 - k * .022, -80, 80, 9 - k, 1.6), .19, .065, m, 312 + k % 2, C_)
def saia(m, comp=.34, n=16):
    for x, k, w in ((.20, 1, .40), (-.20, -1, .44)): trapo(x, k, w, .80, comp, m, 320 + (k > 0))
    for s in (1, -1):
        vs = [(-.17 + .34 * i / 5, s * (.27 + .10 * j / 3), .80 - comp * j / 3 * (1 + .12 * (i % 2))) for j in range(4) for i in range(6)]; malha(vs, [(j * 6 + i, j * 6 + i + 1, j * 6 + i + 7, j * 6 + i + 6) for j in range(3) for i in range(5)], m, 322, R_, False)
def tunica(m, r1=.36, z=.10): torno((0, 0, .86), (0, 0, z), [(0, .24), (.35, .28), (.8, r1), (1, r1 + .03)], m, 325, R_, 20, (1, 1.12))
def capa(m, larg=.66, comp=1.05): trapo(-.22, -1, larg, 1.36, comp, m, 330, T_); anel((0, 0, 1.36), .19, .25, .09, .05, m, 331, T_); elipse((.21, 0, 1.33), (.045, .06, .06), "cobre", 332, T_)
def ombreiras(m, r=.17):
    for l, s in LADOS: elipse((0, s * .47, 1.40), (r, r * .95, r * .62), m, 335, "ombro" + l, ("X", s * -26)); anel((0, s * .50, 1.33), r * .9, r * .8, .03, .02, "cobre", 336, "ombro" + l)
def elmo(m="aco", pico=True, chifre=False):
    torno((0, 0, 1.68), (0, 0, 1.95), [(0, .262), (.4, .25), (.75, .17), (1, .03)], m, 340, C_); anel((0, 0, 1.715), .252, .247, .06, .03, "cobre" if m == "aco" else "aco", 341, C_); caixa((.285, 0, 1.66), (.04, .045, .12), m, 342, C_)
    for s in (1, -1): caixa((.02, s * .235, 1.56), (.18, .04, .18), m, 343, C_)
    if pico: torno((0, 0, 1.92), (0, 0, 2.03), [(0, .05), (1, .02)], "aco", 344, C_, 8)
    if chifre: [tubo([(0, s * .25, 1.78), (.02, s * .42, 1.84), (.05, s * .46, 2.06)], [.075, .06, .006], "osso", 345, C_, 9) for s in (1, -1)]
def capuz(m, mascara=None):
    elipse((-.05, 0, 1.66), (.285, .28, .29), m, 350, C_); tubo([(.17, .235 * math.cos(a), 1.625 + .255 * math.sin(a)) for a in [2 * math.pi * k / 18 for k in range(19)]], [.05] * 19, m, 351, C_, 8); torno((-.18, 0, 1.80), (-.42, 0, 1.80), [(0, .15), (1, .01)], m, 350, C_, 10); anel((0, 0, 1.38), .20, .27, .14, .07, m, 352, T_)
    if mascara: elipse((.115, 0, 1.50), (.185, .175, .105), mascara, 353, C_)
def aba(m, r, z, p, tri=0):
    n = 24; vs = [(0, 0, z + .02)] + [(math.cos(a) * r * (1 + tri * .28 * math.cos(3 * a)), math.sin(a) * r * (1 + tri * .28 * math.cos(3 * a)), z + tri * .16 * (1 - math.cos(3 * a)) / 2 - (1 - tri) * .04 + .03 * math.sin(a * 5) * (1 - tri)) for a in [2 * math.pi * k / n for k in range(n)]]
    vs += [(x, y, h - .035) for x, y, h in vs]; malha(vs, [(0, 1 + k, 1 + (k + 1) % n) for k in range(n)] + [(n + 1, n + 2 + (k + 1) % n, n + 2 + k) for k in range(n)] + [(1 + k, n + 2 + k, n + 2 + (k + 1) % n, 1 + (k + 1) % n) for k in range(n)], m, p, C_, False)
def chapeu(t, m):
    if t == "mago": aba(m, .39, 1.78, 360); tubo([(0, 0, 1.76), (-.02, 0, 1.94), (-.08, 0, 2.12), (-.20, 0, 2.27), (-.36, 0, 2.26)], [.27, .21, .14, .07, .012], m, 361, C_, 14); anel((0, 0, 1.82), .255, .255, .07, .03, "cobre", 362, C_)
    if t == "palha": aba(m, .39, 1.82, 360); torno((0, 0, 1.80), (-.05, 0, 2.08), [(0, .25), (.7, .19), (1, .10)], m, 361, C_, 14); anel((0, 0, 1.85), .245, .245, .07, .03, "vermelho", 362, C_)
    if t == "tricornio": aba(m, .34, 1.79, 360, 1); torno((0, 0, 1.76), (0, 0, 1.96), [(0, .255), (.8, .21), (1, .14)], m, 361, C_, 14); elipse((.27, 0, 1.90), (.03, .06, .06), "osso", 362, C_)
    if t == "mineiro": torno((0, 0, 1.70), (0, 0, 1.96), [(0, .28), (.5, .25), (.85, .14), (1, .03)], m, 361, C_); aba(m, .33, 1.72, 360); elipse((.285, 0, 1.83), (.06, .075, .075), "larluz", 363, C_); torno((.20, 0, 1.83), (.29, 0, 1.83), [(0, .09), (1, .095)], "cobre", 362, C_, 12)
    if t == "bandana": elipse((-.02, 0, 1.73), (.262, .255, .175), m, 361, C_); tufos([((-.26, .03, 1.68), (-1, .4, -.4)), ((-.26, -.03, 1.66), (-1, -.2, -.8))], .26, .06, m, 362, C_)
    if t == "faixa": anel((-.0, 0, 1.755), .235, .23, .06, .03, m, 361, C_)
# ---- armas: (junta, y) da mao; o eixo x e para onde a arma aponta
HX, HZ = .04, .52
def cabo(M_, y, a, b, r_=.036, m="madeira", p=400): torno((HX + a, y, HZ), (HX + b, y, HZ), [(0, r_), (.03, r_ * 1.2), (.97, r_ * 1.1), (1, r_)], m, p, M_, 8)
def espada(M_, y, k=1.0, curva=0, p=402):
    cabo(M_, y, -.16, .14, .034, "tronco", p - 2); elipse((HX - .18, y, HZ), (.05, .05, .05), "cobre", p - 1, M_); caixa((HX + .16, y, HZ), (.055, .08, .26), "cobre", p - 1, M_); X = lambda t, w: (HX + .18 + t * k, HZ + w + curva * t * t * k)
    prisma([X(0, .065), X(.7, .06), X(.95, .015), X(.7, 0), X(0, 0)], y - .028, y + .028, "aco", p, M_); prisma([X(0, 0), X(.7, 0), X(.95, .015), X(.7, -.055), X(0, -.06)], y - .018, y + .018, "fio", p + 1, M_)
def machadinha(M_, y, k=1.0, p=410):
    cabo(M_, y, -.34, .72 * k); X = HX + .58 * k; F_ = lambda P: [(X + a * k, HZ + b * k) for a, b in P]; prisma(F_([(-.07, -.06), (-.09, .10), (-.18, .30), (.0, .34), (.18, .30), (.09, .10), (.07, -.06)]), y - .045, y + .045, "aco", p, M_); prisma(F_([(-.18, .30), (-.24, .37), (0, .45), (.24, .37), (.18, .30), (0, .34)]), y - .025, y + .025, "fio", p + 1, M_)
def picareta(M_, y, p=414): cabo(M_, y, -.34, .74); X = HX + .70; tubo([(X - .20, y, HZ - .46), (X - .04, y, HZ - .22), (X, y, HZ), (X - .04, y, HZ + .22), (X - .20, y, HZ + .46)], [.008, .05, .07, .05, .008], "aco", p, M_, 7); torno((X - .07, y, HZ), (X + .07, y, HZ), [(0, .08), (1, .08)], "cobre", p + 1, M_, 8, liso=False)
def lanca(M_, y, k=1.0, pt="aco", p=418):
    cabo(M_, y, -.70 * k, .98 * k); X = HX + .96 * k; torno((X - .06, y, HZ), (X + .04, y, HZ), [(0, .055), (1, .05)], "couro", p, M_, 8); prisma([(X, HZ - .035), (X + .10, HZ - .10), (X + .42, HZ), (X + .10, HZ + .10), (X, HZ + .035)], y - .022, y + .022, "fio" if pt == "aco" else pt, p + 1, M_); tufos([((X - .05, y, HZ - .03), (-.3, d, -1)) for d in (-.4, 0, .4)], .18, .04, "vermelho", p + 2, M_)
def garfo(M_, y, p=424):
    cabo(M_, y, -.70, .84); X = HX + .84; caixa((X, y, HZ), (.05, .05, .34), "ferrugem", p, M_)
    for z in (-.15, 0, .15): torno((X, y, HZ + z), (X + .38, y, HZ + z), [(0, .028), (.7, .024), (1, .004)], "aco", p + 1, M_, 6)
def cajado(M_, y, luz, p=428):
    cabo(M_, y, -.78, .78); X = HX + .92; elipse((X, y, HZ), (.13, .10, .10), luz, p, M_)
    for a in range(0, 360, 90): c, s = math.cos(r(a)), math.sin(r(a)); tubo([(X - .18, y + .02 * c, HZ + .02 * s), (X - .06, y + .13 * c, HZ + .13 * s), (X + .10, y + .09 * c, HZ + .09 * s)], [.035, .03, .008], "madeira", p + 1, M_, 6)
def clava(M_, y, p=432):
    cabo(M_, y, -.40, .72, .055); bloco((HX + .80, y, HZ), (.40, .36, .40), "rocha", p, M_); anel((HX + .80, y, HZ), .22, .20, .06, .04, "couro", p + 1, M_)
def arco(M_, y, p=436):
    tubo([(-.56, y, .70), (-.40, y, .54), (-.18, y, .47), (0, y, .50), (.18, y, .47), (.40, y, .54), (.56, y, .70)], [.012, .032, .038, .045, .038, .032, .012], "madeira", p, M_, 7); tubo([(-.55, y, .70), (.55, y, .70)], [.009, .009], "fio", p + 1, M_, 4); tubo([(0, y, .74), (0, y, .14)], [.014, .014], "tronco", p + 2, M_, 5); torno((0, y, .16), (0, y, .04), [(0, .045), (1, .004)], "fio", p + 3, M_, 5)
def pistola(M_, y, p=442):
    torno((.0, y, .56), (0, y, .06), [(0, .055), (.5, .045), (.9, .05), (1, .075)], "aco", p, M_, 10); torno((0, y, .10), (0, y, .05), [(0, .04), (1, .045)], "boca", p + 1, M_, 8); caixa((.07, y, .56), (.20, .07, .10), "madeira", p + 2, M_, ("Y", 30)); torno((0, y, .30), (0, y, .27), [(0, .06), (1, .06)], "cobre", p + 3, M_, 10)
def escudo(y, m="madeira", p=446):
    torno((.04, y + .10, .74), (.04, y + .17, .74), [(0, .36), (.6, .36), (1, .30)], m, p, "cotove", 22, liso=False); tubo([(.04 + .36 * math.cos(a), y + .14, .74 + .36 * math.sin(a)) for a in [2 * math.pi * k / 20 for k in range(21)]], [.042] * 21, "aco", p + 1, "cotove", 6); elipse((.04, y + .18, .74), (.11, .06, .11), "cobre", p + 2, "cotove")
def lampiao(luz="larluz"): x, y = .10, -.33; torno((x, y, .74), (x, y, .56), [(0, .05), (.2, .07), (.8, .07), (1, .05)], luz, 450, R_, 8); anel((x, y, .56), .06, .06, .03, .02, "cobre", 451, R_, n=8); anel((x, y, .75), .05, .05, .03, .02, "cobre", 451, R_, n=8)
def bolsa(m="couro"): caixa((-.02, .34, .70), (.20, .10, .18), m, 453, R_); caixa((-.02, .395, .76), (.18, .02, .07), "tronco", 454, R_)
def correia(m="tronco", Y=.40):
    v = []; n_ = 20
    for i in range(n_): a = 2 * math.pi * i / n_; c = Vector((.225 * math.cos(a), .335 * Y / .4 * math.sin(a), 1.10 + .22 * math.sin(a))); n = Vector((math.cos(a), math.sin(a) * .7, 0)); q = Vector((0, 0, .04)); v += [c + q, c + n * .035 + q, c + n * .035 - q, c - q]
    malha(v, [(i * 4 + k, i * 4 + (k + 1) % 4, ((i + 1) % n_) * 4 + (k + 1) % 4, ((i + 1) % n_) * 4 + k) for i in range(n_) for k in range(4)], m, 456, T_, False)
# ---- poses por tipo de arma
def total(q): return q["tronco"][1] + q["ombrod"][1] + q["cotovd"][1]
def empunha(ang):
    for q in A["andar"] + A["parado"]: q["maod"] = (0, ang - total(q), 0)
def estocada():
    T = [(-10, 50, 0, 0, 0), (-28, 74, 6, -8, -.05), (-44, 92, 9, -16, -.10), (-50, 98, 10, -20, -.12), (-50, 98, 10, -20, -.12), (10, 50, -6, 4, .08), (62, 14, -18, 18, .20), (66, 8, -20, 20, .24), (60, 12, -18, 16, .22), (24, 32, -8, 6, .10)]
    A["atacar"] = [dict(pernas(-p + 4, 8 + abs(p) * .5, p + 4, 8 + abs(p) * .5), dx=dx, tronco=(0, le, g), cabeca=(0, -le * .6, -g * .6), ombrod=(-10, o, 0), cotovd=(0, c, 0), maod=(0, 2 - o - c - le, 0), ombroe=(10, 30 + o * .3, 0), cotove=(0, 40, 0)) for o, c, le, g, dx in T for p in [dx * -70]]
def magia():
    T = [(20, 40, 90, 0), (60, 50, 96, 3), (100, 40, 104, 6), (125, 30, 112, 8), (128, 28, 114, 8), (100, 16, 70, -4), (78, 6, 34, -12), (74, 6, 26, -14), (72, 8, 28, -13), (40, 26, 66, -5)]
    A["atacar"] = [dict(pernas(6, 8, -6, 8), tronco=(0, le, 0), cabeca=(0, -le * .5, 0), ombrod=(-12, o, 0), cotovd=(0, c, 0), maod=(0, w - o - c - le, 0), ombroe=(14, 20 + o * .5, 0), cotove=(0, 30, 0)) for o, c, w, le in T]
def flechada():
    for q in A["andar"] + A["parado"]: q["ombroe"] = (10, 14, 0); q["cotove"] = (0, 30, 0)
    T = [(40, 20, 30, 40, 0), (76, 8, 56, 60, 0), (88, 2, 70, 90, 4), (90, 0, 74, 118, 6), (90, 0, 74, 122, 6), (90, 0, 72, 124, 7), (92, 0, 64, 70, 3), (90, 2, 40, 60, 2), (80, 8, 30, 50, 0), (50, 20, 20, 40, 0)]
    A["atacar"] = [dict(pernas(12, 10, -12, 10), tronco=(0, 0, -24), cabeca=(0, 0, 22), ombroe=(-10, a, 0), cotove=(0, b, 0), ombrod=(8, c, 0), cotovd=(0, d, 0)) for a, b, c, d, _ in T]
def tiro():
    for q in A["andar"] + A["parado"]: q["maod"] = (0, 0, 0); q["ombrod"] = (-10, q["ombrod"][1] + 6, 0)
    T = [(30, 30), (60, 20), (80, 8), (86, 2), (88, 0), (88, 0), (112, 16), (104, 12), (94, 6), (50, 22)]
    A["atacar"] = [dict(pernas(12, 10, -12, 10), tronco=(0, 3 if i == 6 else -2, 0), ombrod=(8, a, 0), cotovd=(0, b, 0), ombroe=(-8, a * .92, 0), cotove=(0, b, 0)) for i, (a, b) in enumerate(T)]
def voa(alt=.24):
    for n_ in ("parado", "andar", "atacar"):
        for i, q in enumerate(A[n_]):
            k = 2 * math.pi * i / len(A[n_]) * (2 if n_ != "atacar" else 1); q.update(coxae=(0, -8 + 6 * math.sin(k), 0), coxad=(0, -20 + 6 * math.cos(k), 0), canelae=(0, -26, 0), canelad=(0, -34, 0), dz=alt + .035 * math.sin(k)); f = 34 * math.sin(k * 1.0 + .6)
            q["asae"] = (0, 0, -f); q["asad"] = (0, 0, f)
# ---- racas x classes
RACA = dict(humano=dict(pele="gente", Y=.40, orelha=1, esc=.92), elfo=dict(pele="gente", Y=.37, orelha=1.5, esc=.96), anao=dict(pele="gente", Y=.50, orelha=1, esc=.86, z=.84, bar=.07), goblin=dict(pele="pele", Y=.40, orelha=2, esc=.80, z=.92, bar=.03))
def pessoa(raca, classe, fem):
    global ESC, CAB, ESCZ; R = RACA[raca]; ESC = R["esc"]; ESCZ = R.get("z", 1); CAB = 1.62; Y = R["Y"] * (.90 if fem else 1); pl = R["pele"]; hc = dict(humano=("loiro", "castanho"), elfo=("castanho", "loiro"), anao=("ruivo", "ruivo"), goblin=("ruivo", "castanho"))[raca][fem]; b = R.get("bar", 0) * (.5 if fem else 1); yd, ye = -(Y + .05), Y + .05
    k = dict(Y=Y, fem=fem, bar=b); olho = "olho" if raca == "goblin" else "boca"; F_ = lambda sob=hc: rosto(pl, sob, olho, R["orelha"], raca != "goblin"); longo = "tranca" if fem else "curto"
    def dentes():
        if raca == "goblin": [torno((.235, s * .075, 1.455), (.27, s * .08, 1.545), [(0, .022), (1, .004)], "osso", 460, C_, 5) for s in (1, -1)]
    if classe == "guerreiro":
        m = "ferrugem" if raca == "goblin" else "aco"; corpo(pl, "couro" if raca != "anao" else "cinza", "cinza" if raca != "goblin" else "couro", "tronco", manga="cinza" if raca != "goblin" else pl, luva="aco" if raca != "goblin" else "couro", **k); F_()
        if raca != "goblin": torno((0, 0, 1.36), (0, 0, .94), [(0, .20 + b), (.2, .235 + b), (.8, .225 + b), (1, .20 + b)], "aco", 461, T_, 18, (1, 1.42 * Y / .40)); ombreiras("aco", .19)
        saia("couro" if raca != "humano" else "vermelho", .30)
        if raca == "anao": cabelo(hc, longo); chapeu("faixa", "couro"); fem or barba(hc, 2)
        else: elmo(m if raca == "goblin" else "aco"); fem and cabelo_baixo(hc)
        espada("maod", yd, .95 if raca != "goblin" else .62, .10 if raca == "goblin" else 0); raca != "goblin" and escudo(ye, "madeira" if not fem else "azul"); empunha(46); dentes()
    elif classe == "lanceiro": corpo(pl, "couro", "couro", "tronco", manga=pl, luva="couro", **k); F_(); elmo("ferrugem"); saia("tronco", .28); lanca("maod", yd, .92); empunha(24); estocada(); dentes()
    elif classe == "arqueiro": corpo(pl, "creme", "couro", "tronco", luva="couro", **k); F_(); cabelo(hc, longo); correia(); saia("creme", .26); arco("maoe", ye); aljava(); flechada()
    elif classe == "mago":
        c1, c2 = ("azul", "verde") if raca == "humano" else ("azul", "roxo"); corpo(pl, c1, c1, "tronco", manga=c1, ante=c1, **k); F_(); cabelo(hc, "longo" if fem else "curto"); (raca == "humano" and not fem) and barba(hc, 0); tunica(c1, .34, .14); capa(c2); raca == "elfo" and chapeu("mago", "azul"); bolsa(); cajado("maod", yd, "azulluz"); empunha(90); magia()
    elif classe == "curandeiro":
        c1 = "azul" if raca == "elfo" else "verde"; corpo(pl, "creme" if raca == "elfo" else "couro", c1, "tronco", manga=c1, ante=c1, **k); F_(); cabelo(hc, longo); (raca == "humano" and not fem) and barba(hc, 0); tunica(c1, .35, .14); capa("creme" if raca == "elfo" else "verde", .56, .8); bolsa(); cajado("maod", yd, "verdeluz" if raca == "elfo" else "larluz"); empunha(90); magia()
    elif classe == "ladino":
        corpo(pl, "preto", "cinza", "tronco", manga="preto", ante="couro", luva="couro", **k); F_(); capuz("preto", "verde" if raca == "humano" else None); capa("preto", .60, .95); correia(); saia("preto", .28); espada("maod", yd, .58, .12); espada("maoe", ye, .58, .12, 406); empunha(30)
        for q in A["andar"] + A["parado"]: q["maoe"] = (0, 20 - q["ombroe"][1], 0)
        for q in A["atacar"]: q["ombroe"] = (12, q["ombrod"][1] * .7, 0); q["cotove"] = (0, q["cotovd"][1], 0); q["maoe"] = q["maod"]
    elif classe == "lenhador": corpo(pl, "creme" if raca == "humano" else "verde" if raca != "anao" else "couro", "couro", "tronco", manga=pl if raca == "anao" else None, luva="couro", **k); F_(); cabelo(hc, longo if raca != "goblin" or fem else "moicano"); (raca == "anao" and not fem) and barba(hc, 1); (raca == "goblin" and not fem) and barba("ruivo", 0); raca == "elfo" and capa("creme", .5, .7); correia(Y=Y); saia("couro", .30); bolsa("tronco"); machadinha("maod", yd, 1.12); empunha(50); dentes()
    elif classe == "mineiro": corpo(pl, "couro", "tronco" if raca == "humano" else "cinza", "tronco", manga="creme" if raca != "goblin" else pl, luva="couro", **k); F_(); cabelo(hc if raca != "goblin" else "verdecab", longo); chapeu("mineiro", "ferrugem"); (raca == "anao" and not fem) and barba(hc, 2); torno((0, 0, 1.36), (0, 0, 1.27), [(0, .15), (1, .26)], "vermelho", 462, T_, 14); lampiao(); bolsa(); picareta("maod", yd); empunha(50); dentes()
    elif classe == "bucaneiro": corpo(pl, "creme", "tronco", "couro", manga="couro", ante="couro", luva="tronco", **k); F_(); cabelo(hc, longo); chapeu("tricornio", "couro"); fem or barba(hc, 2); capa("couro", .70, .85); anel((.02, 0, .90), .23 + b, .28 * Y / .4 + b * .6, .10, .045, "vermelho", 463, T_); correia("tronco", Y); pistola("maod", yd); pistola("maoe", ye, 470); tiro()
    elif classe == "bruxo":
        corpo(pl, "preto", "couro", None, manga="preto", **k); F_(); tunica("preto", .36, .16); saia("tronco", .44); fem and cabelo("castanho", "longo"); capa("couro", .6, .7); lampiao("cristal"); cajado("maod", yd, "cristal"); empunha(90); magia(); dentes(); [elipse((.23 * math.cos(r(a)), .29 * math.sin(r(a)), 1.29 - .04 * math.cos(r(a))), (.03, .03, .035), "osso", 464, T_) for a in range(-80, 81, 20)]; elipse((.28, 0, .84), (.06, .07, .08), "osso", 465, R_)
    elif classe == "chefe":
        ESC = 1.12; corpo(pl, "couro", "tronco", "tronco", manga=pl, luva="couro", Y=.46, bar=.05); F_(); elmo("ferrugem"); capa("roxo", .95, 1.15); ombreiras("ferrugem", .20); saia("vermelho", .34); correia(Y=.46); elipse((.30, 0, .84), (.06, .09, .10), "osso", 465, R_); espada("maod", -.51, .92, .14); espada("maoe", .51, .92, .14, 406); empunha(34); dentes()
        for q in A["andar"] + A["parado"]: q["ombroe"] = (22, 10, 0); q["cotove"] = (0, 30, 0); q["maoe"] = (0, -6, 0)
        for q in A["atacar"]: q["ombroe"] = (16, q["ombrod"][1] * .8, 0); q["cotove"] = q["cotovd"]; q["maoe"] = q["maod"]
def cabelo_baixo(m):
    for s in (1, -1): tubo([(.02, s * .24, 1.50), (.12, s * .27, 1.34), (.18, s * .22, 1.16)], [.055, .05, .012], m, 304, C_, 8)
def aljava(): torno((-.22, -.10, .98), (-.30, .14, 1.42), [(0, .07), (1, .09)], "couro", 470, T_, 10); [torno((-.30 + dx, .14 + dy, 1.40), (-.34 + dx, .22 + dy, 1.60), [(0, .012), (.5, .035), (1, .02)], c, 471 + i, T_, 5) for i, (dx, dy, c) in enumerate(((0, 0, "vermelho"), (.04, .03, "creme"), (-.04, .02, "vermelho")))]
def asa(lado, m1, m2, comp, alt, pontas, base=(-.20, .10, 1.24)):
    s = 1 if lado == "e" else -1; n_ = "asa" + lado; junta(n_, (base[0], s * base[1], base[2]), T_); b = Vector((base[0], s * base[1], base[2]))
    for k in range(pontas):
        t = k / (pontas - 1); a = r(62 - 112 * t); L = comp * (1 - .38 * t); d = Vector((-.42, s * math.cos(a), math.sin(a))); d.normalize(); u = Vector((-.1, s * -math.sin(a), math.cos(a))).normalized() * alt * (1 - .2 * t); e = b + d * L; m = b + d * L * .62; z = Vector((-.012 * k, 0, 0))
        malha([b + z, m + u * .5 + z, e + z, m - u * .5 + z, m + Vector((-.03, 0, 0)) + z], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], m1 if k % 2 else m2, 480 + k, n_, False)
# ---- inimigos
def amazona():
    global ESC, CAB; ESC = 1.0; CAB = 1.28; corpo("gente", "verde", "gente", "couro", Y=.37, manga="gente", luva="couro", fem=True); rosto("gente", "castanho", "boca", 1); cabelo("castanho", "rabo"); cabelo_baixo("castanho"); saia("verde", .34); saia("couro", .20); correia(Y=.37); lanca("maod", -.42, 1.05, "osso"); empunha(26); estocada(); anel((0, 0, 1.36), .13, .15, .05, .03, "osso", 465, T_); tufos([((-.16, .10 * s, 1.84), (-.6, s * .5, .8)) for s in (-1, 0, 1)], .24, .05, "creme", 466, C_)
def espantalho():
    global ESC, CAB; ESC = 1.0; CAB = 1.30; corpo("palha", "verde", "couro", None, Y=.38, manga="verde", ante="palha"); elipse((.03, 0, 1.60), (.25, .24, .26), "areia", 200, C_)
    for s in (1, -1): elipse((.262, s * .10, 1.61), (.03, .07, .07), "boca", 206, C_); elipse((.285, s * .10, 1.61), (.02, .036, .036), "olho", 204, C_)
    tubo([(.225, y * .045, 1.50 + .012 * abs(y) + .012 * (y % 2)) for y in range(-4, 5)], [.02] * 9, "boca", 202, C_, 5); [caixa((.255, y * .06, 1.51 + .012 * abs(y)), (.02, .016, .07), "boca", 205, C_) for y in range(-2, 3)]
    chapeu("palha", "palha"); saia("lona", .36); correia("madeira", .38); torno((0, 0, 1.42), (0, 0, 1.34), [(0, .15), (1, .24)], "palha", 467, T_, 12)
    for l, s in LADOS: y = s * .43; tufos(leque((0, y, .62), .07, .07, 0, 330, 10, 1.6), .20, .045, "palha", 468, "cotov" + l); tufos(leque((0, s * .21, .16), .08, .08, 0, 330, 10, .8), .20, .045, "palha", 469, "canela" + l)
    tufos(leque((.02, 0, 1.40), .16, .16, 0, 340, 14, .9), .20, .045, "palha", 470, T_); garfo("maod", -.43); empunha(24); estocada()
def zumbi():
    global ESC, CAB; ESC = 1.0; CAB = 1.30; corpo("zumbi", "creme", "cinza", None, Y=.39, manga="couro"); rosto("zumbi", "zumbi", "verdeluz", 1, False); [elipse((.265, s * .09, 1.62), (.03, .06, .06), "boca", 203, C_) for s in (1, -1)]; [elipse((.29, s * .09, 1.62), (.016, .035, .038), "verdeluz", 204, C_) for s in (1, -1)]; [caixa((.275, y * .035, 1.468), (.02, .022, .05), "osso", 460, C_) for y in (-2, 0, 1)]
    elmo("ferrugem"); saia("couro", .36); correia("tronco", .39); [elipse((.17, y, z), (.06, .06, .05), "vermelho", 466, T_) for y, z in ((.12, 1.14), (-.08, .98))]
    for q in A["andar"] + A["parado"]: w = q["tronco"][0]; q["ombroe"] = (4, 84 + w * 2, 0); q["ombrod"] = (-4, 72 - w * 2, 0); q["cotove"] = (0, 24, 0); q["cotovd"] = (0, 30, 0); q["maod"] = q["maoe"] = (0, -30, 0); q["cabeca"] = (10, -4, 0); q["tronco"] = (q["tronco"][0] * 2, -12, q["tronco"][2])
    for q in A["atacar"]: q["ombroe"] = (8, q["ombrod"][1] * .92, 0); q["cotove"] = q["cotovd"]; q["maod"] = q["maoe"] = (0, -10, 0)
def tigre():
    global ESC, CAB; ESC = 1.02; CAB = 1.24; Y = .56; esqueleto_juntas(Y, (.12, 0, 1.40)); m = "tigre"; musculos(m, Y); elipse((.20, 0, 1.10), (.16, .22, .24), "tigreb", 9, T_)
    elipse((.12, 0, 1.64), (.25, .25, .23), m, 1, C_); elipse((.33, 0, 1.53), (.15, .165, .105), "tigreb", 120, C_); [elipse((.20, s * .20, 1.55), (.12, .09, .13), "tigreb", 119, C_) for s in (1, -1)]; elipse((.47, 0, 1.60), (.04, .065, .045), "vermelho", 121, C_); caixa((.445, 0, 1.52), (.03, .13, .018), "boca", 122, C_)
    for s in (1, -1): elipse((.335, s * .118, 1.728), (.035, .072, .048), "boca", 206, C_); elipse((.352, s * .115, 1.722), (.03, .052, .042), "larluz", 204, C_); elipse((.382, s * .105, 1.722), (.012, .016, .036), "boca", 203, C_); elipse((.05, s * .20, 1.86), (.05, .09, .09), m, 125, C_); elipse((.085, s * .20, 1.86), (.03, .055, .055), "tigreb", 126, C_); torno((.42, s * .06, 1.51), (.43, s * .065, 1.42), [(0, .022), (1, .003)], "osso", 127, C_, 5); tufos([((.12, s * .23, 1.56 - k * .05), (-.3, s, -.5)) for k in range(3)], .16, .06, "tigreb", 128, C_)
    anel((0, 0, .78), .30, .36, .12, .05, "couro", 135, R_); caixa((.35, 0, .78), (.05, .14, .13), "cobre", 136, R_); trapo(.31, 1, .36, .76, .40, "verde", 137); trapo(-.31, -1, .40, .76, .42, "verde", 138); junta("cauda", (-.28, 0, .78), R_); tubo([(-.28, 0, .78), (-.50, 0, .62), (-.72, 0, .70), (-.86, 0, .94)], [.055, .055, .055, .045], m, 139, "cauda", 9); elipse((-.87, 0, .98), (.06, .06, .07), "cabelo", 140, "cauda")
    for l, s in LADOS: h, p = s * .22, 150 if s > 0 else 160; elipse((.01, h, .50), (.16, .15, .19), m, p, "coxa" + l); capsula((0, h, .36), (0, h, .12), .11, .085, m, p + 1, "canela" + l); elipse((.10, h, .06), (.20, .12, .075), "tigreb", p + 2, "canela" + l)
    lanca("maod", -(Y + .05), 1.10, "osso"); empunha(24); estocada()
    for n_ in A: [q.__setitem__("cauda", (0, 0, 16 * math.sin(2 * math.pi * i / len(A[n_])))) for i, q in enumerate(A[n_])]
def rato():
    global ESC, CAB, ESCZ; ESC = .84; CAB = 1.34; corpo("rato", "vermelho", "couro", None, Y=.36, manga="rato"); elipse((.04, 0, 1.60), (.22, .19, .19), "rato", 200, C_); torno((.14, 0, 1.58), (.52, 0, 1.50), [(0, .17), (.5, .11), (.9, .05), (1, .03)], "rato", 200, C_, 12); elipse((.53, 0, 1.51), (.04, .04, .035), "gente", 201, C_)
    for s in (1, -1): elipse((-.02, s * .23, 1.82), (.04, .14, .14), "rato", 206, C_, ("X", s * 20)); elipse((.015, s * .23, 1.82), (.03, .095, .095), "gente", 207, C_, ("X", s * 20)); elipse((.215, s * .125, 1.665), (.05, .035, .06), "boca", 206, C_); elipse((.23, s * .14, 1.665), (.035, .03, .036), "olho", 204, C_); [tubo([(.44, s * .04, 1.50), (.50, s * .20, 1.50 + z)], [.008, .004], "fio", 208, C_, 4) for z in (-.05, .03)]
    for s in (1, -1): caixa((.475, s * .014, 1.445), (.02, .022, .06), "osso", 460, C_)
    junta("cauda", (-.18, 0, .74), R_); tubo([(-.18, 0, .74), (-.42, 0, .44), (-.70, 0, .30), (-.96, .06, .42), (-1.08, .12, .62)], [.05, .042, .034, .024, .008], "gente", 139, "cauda", 8); capa("vermelho", .58, .72); saia("couro", .26); lanca("maod", -.41, .84, "osso"); empunha(20); estocada()
    for n_ in A:
        for i, q in enumerate(A[n_]):
            q["cauda"] = (0, 0, 18 * math.sin(2 * math.pi * i / len(A[n_])))
            if n_ in ("andar", "parado"): q["tronco"] = (q["tronco"][0], q["tronco"][1] - 12, q["tronco"][2]); q["cabeca"] = (0, q["cabeca"][1] + 10, 0)
def ogro():
    global ESC, CAB; ESC = 1.24; CAB = 1.10; Y = .70; esqueleto_juntas(Y, (.16, 0, 1.36)); m = "ogro"; musculos(m, Y); elipse((.10, 0, .98), (.38, .44, .30), m, 9, T_)
    elipse((.14, 0, 1.60), (.27, .26, .26), m, 1, C_); elipse((.24, 0, 1.44), (.21, .22, .12), m, 120, C_); elipse((.37, 0, 1.68), (.07, .12, .11), "fio", 121, C_); elipse((.425, 0, 1.68), (.035, .06, .065), "olho", 122, C_); elipse((.45, 0, 1.68), (.02, .025, .04), "boca", 123, C_); elipse((.36, 0, 1.80), (.09, .16, .04), m, 124, C_); elipse((.43, 0, 1.55), (.06, .07, .05), m, 125, C_); caixa((.43, 0, 1.45), (.03, .24, .025), "boca", 126, C_)
    for s in (1, -1): torno((.42, s * .11, 1.43), (.45, s * .13, 1.58), [(0, .035), (1, .006)], "osso", 127, C_, 7); torno((.10, s * .24, 1.60), (.02, s * .42, 1.66), [(0, .06), (1, .01)], m, 128, C_, 8)
    anel((.04, 0, .76), .38, .44, .15, .05, "couro", 135, R_); caixa((.45, 0, .76), (.05, .18, .16), "osso", 136, R_); trapo(.40, 1, .42, .74, .40, "couro", 137); trapo(-.35, -1, .46, .74, .42, "couro", 138); correia_ = [(-.30, -.44, 1.36), (.16, -.16, 1.34), (.40, .16, 1.10), (.20, .44, .92), (-.26, .30, 1.0)]; tubo(correia_, [.05] * 5, "tronco", 133, T_, 7)
    y = Y + .02; elipse((0, y + .06, 1.44), (.28, .26, .18), "couro", 140, "ombroe", ("X", -26)); [torno((-.14 + k * .14, y + .10, 1.56), (-.18 + k * .18, y + .20, 1.90 - .05 * abs(k - 1)), [(0, .07), (1, .008)], "osso", 142 + k, "ombroe", 8) for k in range(3)]
    for l, s in LADOS: h, p = s * .24, 150 if s > 0 else 160; elipse((.01, h, .50), (.20, .19, .21), m, p, "coxa" + l); capsula((0, h, .36), (0, h, .12), .15, .12, m, p + 1, "canela" + l); torno((0, h, .30), (0, h, .12), [(0, .16), (.5, .175), (1, .15)], "couro", p + 2, "canela" + l, 12, liso=False); elipse((.10, h, .07), (.23, .15, .085), m, p + 3, "canela" + l)
    clava("maod", -(Y + .05)); empunha(48)
def fada():
    global ESC, CAB; ESC = .80; CAB = 1.44; corpo("gente", "verde", "gente", "roxo", Y=.34, manga="gente", fem=True); rosto("gente", "verdecab", "roxo", 1.5); cabelo("verdecab", "longo"); saia("verde", .30); saia("verdecab", .20); [elipse((.14 * math.cos(a) - .02, .22 * math.sin(a), 1.86), (.045, .045, .035), "cristal", 466, C_) for a in (-1.2, -.5, .5, 1.2)]
    for l, _ in LADOS: asa(l, "asa", "asa", 1.25, .52, 3)
    cajado("maod", -.39, "cristal"); empunha(84); magia(); voa(.20)
def harpia():
    global ESC, CAB; ESC = 1.0; CAB = 1.28; corpo("gente", "couro", "pena", None, Y=.35, manga="gente", fem=True); rosto("gente", "pena", "olho", 1.5, False); cabelo("pena", "longo"); tufos([((.02 - k * .06, 0, 1.86), (-.5, 0, 1)) for k in range(4)], .28, .06, "pena", 466, C_); saia("pena", .30); tufos(leque((0, 0, .72), .19, .25, 0, 340, 16, 1.6), .26, .07, "pena", 467, R_); tufos([((-.18, y * .06, .74), (-1, y * .18, -.5)) for y in range(-2, 3)], .48, .08, "pena", 468, R_)
    for l, s in LADOS:
        asa(l, "pena", "verdecab", 1.15, .36, 8)
        for a in (-24, 0, 24): torno((.10, s * .21, .05), (.10 + .20 * math.cos(r(a)), s * .21 + .20 * math.sin(r(a)), 0), [(0, .035), (1, .006)], "cobre", 469, "canela" + l, 6)
    espada("maod", -.40, .6, .16); empunha(20); voa(.30)
def pirata():
    global ESC, CAB; ESC = 1.10; CAB = 1.26; corpo("gente", "gente", "tronco", "couro", Y=.50, manga="gente", luva="couro"); [elipse((.17, s * .15, 1.22), (.11, .16, .11), "gente", 212, T_) for s in (1, -1)]; rosto("gente", "branco", "boca", 1); cabelo("branco", "longo"); chapeu("bandana", "tronco"); barba("branco", 2); capa("vermelho", .95, 1.10); correia(Y=.5); anel((.0, 0, .88), .22, .33, .10, .045, "vermelho", 463, T_); saia("vermelho", .40); lanca("maod", -.55, 1.05); empunha(30)
def formiga():
    global ESC; ESC = 1.10; Q, D = "formiga", "formiga2"; junta(R_, (0, 0, .66)); junta(T_, (0, 0, .62), R_); junta("abd", (-.24, 0, .66), R_); junta(C_, (.34, 0, .70), T_); junta("mand", (.62, 0, .66), C_)
    elipse((-.66, 0, .82), (.48, .36, .34), Q, 1, "abd", ("Y", 14), 24, 16); [anel((-.42 - k * .20, 0, .82 - k * .02), .02, .345 - abs(k - .8) * .05, .05, .03, D, 3 + k % 2, "abd") for k in range(3)]; torno((-1.10, 0, .72), (-1.30, 0, .62), [(0, .09), (1, .006)], "boca", 2, "abd", 8); elipse((-.22, 0, .68), (.12, .10, .11), D, 5, R_); elipse((.05, 0, .70), (.28, .20, .19), Q, 10, T_); elipse((.02, 0, .86), (.18, .12, .07), D, 11, T_)
    tufos([((.14 - k * .11, s * .08, .88), (-.4, s * .3, 1)) for k in range(4) for s in (1, -1)], .20, .05, "osso", 12, T_); tufos([((-.40 - k * .15, s * .10, 1.12 - k * .04), (-.5, s * .3, 1)) for k in range(4) for s in (1, -1)], .15, .045, "osso", 13, "abd")
    elipse((.54, 0, .78), (.24, .24, .20), Q, 14, C_); elipse((.66, 0, .70), (.14, .17, .12), D, 15, C_)
    for s in (1, -1):
        elipse((.66, s * .17, .85), (.09, .065, .085), "larluz", 16, C_); tubo([(.66, s * .08, .94), (.80, s * .16, 1.20), (1.02, s * .22, 1.18), (1.14, s * .26, 1.02)], [.03, .026, .024, .008], D, 17, C_, 7); tubo([(.74, s * .10, .66), (.94, s * .17, .62), (1.04, s * .06, .56)], [.055, .045, .006], "osso", 18, C_, 7)
        for k, ang in enumerate((46, 90, 136)):
            n = f"p{k}{'e' if s > 0 else 'd'}"; c, q = math.cos(r(ang)), s * math.sin(r(ang)); L = (.95, .90, 1.05)[k]; b = Vector((.16 - k * .13, s * .14, .64)); e = Vector((c, q, 0)); p = 30 + k * 6 + (s < 0) * 30; junta(n, b, T_); j = b + e * .42 * L + Vector((0, 0, .32)); f = b + e * .95 * L + Vector((0, 0, -.64)); m = j.lerp(f, .5) + e * .06; junta(n + "t", j, n); tubo([b, b.lerp(j, .5) + Vector((0, 0, .04)), j], [.05, .062, .045], Q, p, n); elipse(j, (.06, .06, .06), D, p + 1, n + "t"); tubo([j, m, m.lerp(f, .2)], [.05, .048, .034], Q, p + 2, n + "t"); tubo([m.lerp(f, .1), m.lerp(f, .6), f], [.038, .028, .010], D, p + 3, n + "t")
    A.clear(); S = lambda x: math.sin(2 * math.pi * x)
    def pt(fn):
        o = {}
        for k in range(3):
            for l, s in LADOS: sw, li, ti = fn(k, s); o[f"p{k}{l}"] = (li * s, 0, -s * sw); o[f"p{k}{l}t"] = (ti * s, 0, 0)
        return o
    A["parado"] = [dict(pt(lambda k, s: (0, 1.5 * S(i / 6), -1.5 * S(i / 6))), dz=.012 * S(i / 6), abd=(0, 3 * S(i / 6), 0), cabeca=(0, 3 * S(i / 6 + .3), 6 * S(i / 6))) for i in range(6)]
    A["andar"] = [dict(pt(lambda k, s: (lambda f: (20 * S(f), 20 * max(0, S(f + .25)), 6 * max(0, S(f + .25))))(i / 8 + ((k + (s > 0)) % 2) * .5)), dz=.02 * S(i / 4), abd=(0, 3 * S(i / 4), 5 * S(i / 8)), cabeca=(0, 3 * S(i / 4), 0)) for i in range(8)]
    V = [(0, 0, 2, 4), (-.06, 0, 8, 14), (-.12, .02, 14, 26), (-.14, .03, 16, 30), (-.14, .03, 16, 30), (.14, 0, 2, -6), (.34, -.04, -8, -22), (.36, -.05, -9, -24), (.28, -.04, -6, -14), (.10, -.01, -2, 0)]
    A["atacar"] = [dict(pt(lambda k, s: (8 if k == 0 else 0, c if k == 0 else -c * .3, 0)), dx=x, dz=z, raiz=(0, c, 0), cabeca=(0, h, 0), abd=(0, -c, 0)) for x, z, c, h in V]
    A["morrer"] = [dict(pt(lambda k, s: (0, u, -u * 1.25)), raiz=(a, 0, 0), dz=z) for a, z, u in ((10, .02, 6), (40, .10, 14), (90, .06, 24), (140, -.06, 34), (172, -.16, 38), (180, -.18, 42), (180, -.18, 47), (180, -.18, 45))]
GENTE = {f"{r_}_{c}_{s}": (r_, c, s == "f") for r_, cs in dict(humano="guerreiro arqueiro mago curandeiro ladino lenhador mineiro", elfo="mago curandeiro ladino lenhador mineiro", anao="guerreiro bucaneiro lenhador mineiro", goblin="guerreiro lanceiro bruxo lenhador mineiro").items() for c in cs.split() for s in "mf"}; GENTE["goblin_chefe"] = ("goblin", "chefe", False)

# ---- acessorios: o detalhe que conta a historia de cada um
def cicatriz(p, q, parte, pai, n=4, m="carne", r_=.013):
    p, q = Vector(p), Vector(q); tubo([p, p.lerp(q, .5) + Vector((.006, 0, 0)), q], [r_, r_ * 1.4, r_], m, parte, pai, 5); d = (q - p).cross(Vector((1, 0, 0))).normalized() * .035
    for k in range(n): c = p.lerp(q, (k + .5) / n); tubo([c - d, c + d], [.009, .009], "creme", parte + 1, pai, 4)
def colar(z, rx, ry, m="osso", n=9, parte=600):
    for k in range(n): a = r(-80 + 160 * k / (n - 1)); c = Vector((rx * math.cos(a), ry * math.sin(a), z - .07 * math.cos(a))); torno(c, c + Vector((.02, 0, -.085 - .03 * (k == n // 2))), [(0, .02), (1, .004)], m, parte, T_, 5)
    tubo([(rx * math.cos(r(a)), ry * math.sin(r(a)), z - .07 * math.cos(r(a))) for a in range(-90, 91, 15)], [.014] * 13, "tronco", parte + 1, T_, 5)
def faixas(junta_, c, r_, z0, z1, n=5, m="creme", parte=605):
    for k in range(n): anel((c[0], c[1], z0 + (z1 - z0) * k / (n - 1)), r_, r_, .035, .012, m, parte + k % 2, junta_, .012 * (-1) ** k, 14)
def remendo(c, t, parte, pai, m="ferrugem", eixo=0): caixa(c, t, m, parte, pai, ("X", 14)); [caixa((c[0] + .012, c[1] + i * t[1] * .5, c[2] + j * t[2] * .3), (.014, .035, .012), "creme", parte + 1, pai) for i in (-1, 1) for j in (-1, 0, 1)]
def corrente(p, q, parte, pai, n=9, cai=.10):
    p, q = Vector(p), Vector(q)
    for k in range(n): t = k / (n - 1); c = p.lerp(q, t) - Vector((0, 0, cai * 4 * t * (1 - t))); elipse(c, (.022, .034, .026) if k % 2 else (.022, .022, .036), "aco", parte + k % 2, pai, None, 8, 6)
def caveira(c, s, parte, pai): x, y, z = c; elipse(c, (.05 * s, .06 * s, .06 * s), "osso", parte, pai); caixa((x + .012, y, z - .06 * s), (.05 * s, .06 * s, .045 * s), "osso", parte, pai); [elipse((x + .042 * s, y + i * .024 * s, z), (.014 * s, .017 * s, .019 * s), "boca", parte + 1, pai) for i in (-1, 1)]
def detalhes():
    b = bicho
    if b == "ogro":
        cicatriz((.475, -.16, 1.10), (.485, .10, .94), 610, T_, 5); colar(1.33, .36, .36, "osso", 9); [caveira((.44, y, .74), 1.15, 614, R_) for y in (-.24, .24)]; corrente((.42, -.20, .80), (.42, .20, .80), 616, R_)
        for a in range(0, 360, 60): c = Vector((HX + .80, -.75, HZ)); d = Vector((.25 * math.cos(r(a)), .10, .25 * math.sin(r(a)))) * .9; torno(c + d * .75, c + d * 1.45, [(0, .035), (1, .004)], "aco", 618, "maod", 6)
        for x, y, z in ((.30, .20, 1.30), (.22, .33, 1.22), (.36, -.28, 1.20), (.22, .14, 1.80), (.20, -.13, 1.81)): elipse((x, y, z), (.030, .030, .026), "ogro", 620, C_ if z > 1.5 else T_)
        elipse((.37, .0, 1.68), (.06, .15, .135), "ogro", 124, C_); faixas("cotovd", (0, -.75), .135, .60, .72, 4)
    if b == "tigre":
        colar(1.32, .30, .30, "osso", 9); elipse((0, .60, 1.42), (.22, .20, .14), "couro", 622, "ombroe", ("X", -26)); [torno((-.10 + k * .10, .66, 1.50), (-.13 + k * .13, .74, 1.68), [(0, .035), (1, .005)], "osso", 624, "ombroe", 6) for k in range(3)]; correiaT(.30, .42); faixas("canelae", (0, .22), .115, .16, .30, 4, "couro"); faixas("canelad", (0, -.22), .115, .16, .30, 4, "couro")
        for s in (1, -1):
            for z in (1.56, 1.53): tubo([(.42, s * .10, z), (.44, s * .26, z - .02 + (z - 1.53))], [.008, .004], "fio", 626, C_, 4)
            for k in range(3): torno((.10, s * .61 + (k - 1) * .055, .46), (.16, s * .61 + (k - 1) * .06, .40), [(0, .022), (1, .004)], "osso", 627, "mao" + ("e" if s > 0 else "d"), 5)
    if b == "minotauro": cicatriz((.40, -.30, 1.26), (.40, -.12, 1.10), 610, T_, 4); corrente((.36, -.26, .82), (.36, .26, .82), 616, R_, 11, .16); caveira((.43, .0, .80), 1.3, 614, R_); faixas("cotovd", (0, -.71), .13, .60, .72, 4)
    if b == "orc": cicatriz((.36, -.30, 1.30), (.38, -.12, 1.14), 610, T_, 4); corrente((.38, -.30, .72), (.38, -.02, .72), 616, R_, 7, .10); faixas("cotovd", (0, -.69), .13, .60, .70, 3)
    if b == "zumbi":
        for k in range(3): tubo([(.10, -.20, 1.20 - k * .075), (.205, -.10, 1.19 - k * .075), (.20, .0, 1.18 - k * .075)], [.020, .024, .016], "osso", 628, T_, 6)
        torno((-.10, .12, 1.30), (-.34, .22, 1.62), [(0, .014), (1, .014)], "madeira", 630, T_, 6); tufos([((-.33, .22, 1.60), (-.4, s * .5, .6)) for s in (-1, 0, 1)], .10, .03, "vermelho", 631, T_); faixas("cotove", (0, .44), .092, .66, .84, 5); remendo((.21, .10, .56), (.02, .12, .12), 632, R_, "creme"); anel((0, -.21, .16), .11, .11, .05, .03, "aco", 634, "canelad"); corrente((.10, -.24, .14), (.26, -.34, .03), 635, "canelad", 5, .02); caixa((.16, .10, 1.86), (.10, .02, .03), "boca", 637, C_, ("X", 30))
    if b == "rato": cabo("maod", -.41, -.66, -.60, .05, "cobre", 638); bolsa("tronco"); anel((0, 0, 1.36), .17, .19, .10, .05, "vermelho", 640, T_); correia("tronco", .36); faixas("cotovd", (0, -.41), .088, .64, .84, 5); anel((-.02, .23, 1.93), .03, .035, .03, .014, "cobre", 641, C_, n=10); espadinha((.10, .30, .74)); remendo((.24, -.08, .60), (.02, .10, .10), 632, R_, "verde")
    if b == "espantalho":
        remendo((.235, .10, 1.10), (.02, .13, .13), 632, T_, "vermelho"); remendo((.20, -.10, .98), (.02, .11, .11), 634, T_, "azul"); [tubo([(.27, .16 + i * .02, 1.56 - i * .025), (.27, .20 + i * .02, 1.53 - i * .025)], [.008, .008], "boca", 642, C_, 4) for i in range(2)]
        elipse((0, .46, 1.47), (.10, .06, .07), "cabelo", 643, "ombroe"); elipse((.09, .46, 1.54), (.05, .045, .045), "cabelo", 643, "ombroe"); torno((.12, .46, 1.54), (.20, .46, 1.52), [(0, .022), (1, .004)], "cobre", 644, "ombroe", 5); torno((-.08, .46, 1.47), (-.24, .46, 1.44), [(0, .05), (1, .015)], "cabelo", 643, "ombroe", 6); elipse((.125, .43, 1.555), (.012, .012, .012), "olho", 204, "ombroe")
        corda = [(.21 * math.cos(r(a)), .26 * math.sin(r(a)), .84) for a in range(0, 361, 24)]; tubo(corda, [.028] * len(corda), "areia", 646, R_, 6); tufos([((-.02, .16, 1.95), (-.3, .5, .8)), ((-.05, -.12, 1.97), (-.4, -.4, .8))], .20, .035, "palha", 647, C_)
    if b == "amazona":
        colar(1.36, .20, .22, "osso", 7); elipse((0, .40, 1.38), (.17, .16, .11), "couro", 622, "ombroe", ("X", -24)); tufos(leque((0, .42, 1.33), .15, .15, -20, 200, 9, .9), .13, .045, "creme", 623, "ombroe"); faixas("cotovd", (0, -.42), .088, .62, .70, 3); [caixa((.255, s * .13, 1.555), (.02, .075, .022), "vermelho", 650, C_, ("X", s * -14)) for s in (1, -1)]; espadinha((.06, .29, .72)); anel((0, .42, 1.12), .10, .10, .045, .02, "cobre", 651, "ombroe", n=14); tufos([((-.20, -.20, 1.70), (-.5, -.6, -.8)), ((-.22, -.16, 1.68), (-.7, -.4, -.9))], .30, .045, "vermelho", 652, C_); aljava()
    if b == "harpia": colar(1.34, .18, .20, "cobre", 7); [anel((0, s * .40, z), .10, .10, .035, .02, "cobre", 651, "ombro" + l, n=14) for l, s in LADOS for z in (1.13, 1.06)]; [faixas("canela" + l, (0, s * .21), .10, .14, .30, 4, "cobre") for l, s in LADOS]; elipse((.265, 0, 1.76), (.03, .04, .045), "cristal", 653, C_); anel((0, 0, 1.75), .24, .235, .035, .02, "cobre", 654, C_); [tufos([((0, s * .43, 1.36), (-.3, s, .3 + k * .3)) for k in range(4)], .20, .05, "pena", 655, "ombro" + l) for l, s in LADOS]; correia("couro", .35)
    if b == "fada": [tufos([((0, s * .36, 1.36), (k * .5, s, .2)) for k in (-1, 0, 1)], .18, .07, "verdecab", 655, "ombro" + l) for l, s in LADOS]; colar(1.33, .17, .19, "cristal", 5); [elipse((.22, y, .80 - abs(y) * .1), (.035, .04, .035), "flor", 656, R_) for y in (-.14, 0, .14)]; [faixas("canela" + l, (0, s * .21), .10, .14, .30, 3, "verdecab") for l, s in LADOS]; anel((0, 0, 1.76), .235, .23, .03, .02, "madeira", 654, C_)
    if b == "pirata": cicatriz((.262, -.13, 1.70), (.268, -.07, 1.54), 610, C_, 3); caveira((.27, 0, .84), 1.3, 614, R_); espadinha((.0, .36, .78), 1.7); lampiao(); [elipse((.13, s * .47, 1.12), (.05, .06, .07), "azul", 657, "ombro" + l) for l, s in LADOS]; elipse((0, .245, 1.52), (.03, .02, .035), "cobre", 658, C_); corrente((.24, -.18, 1.22), (.24, .18, 1.22), 616, T_, 9, .10); faixas("cotovd", (0, -.55), .088, .62, .70, 3)
    if b == "goblin_chefe": colar(1.32, .22, .25, "osso", 9); corrente((.24, -.24, .86), (.24, .24, .86), 616, R_, 11, .12); [torno((x, s * .50, 1.48), (x, s * .60, 1.64), [(0, .03), (1, .004)], "osso", 624, "ombro" + l, 6) for l, s in LADOS for x in (-.08, .06)]; [anel((-.05, s * .50, 1.69), .035, .02, .05, .014, "cobre", 641, C_, n=8) for s in (1, -1)]; remendo((.24, .10, 1.08), (.02, .12, .12), 632, T_, "ferrugem"); espadinha((.0, .34, .74), .8); caveira((.255, 0, 1.80), 1.0, 660, C_)
    if b == "esqueleto": colar(1.34, .22, .25, "ferrugem", 7); corrente((.22, -.20, .82), (.22, .20, .82), 616, R_, 9, .10); tufos([((-.02 - k * .05, 0, 2.02 - k * .02), (-.6, 0, 1)) for k in range(4)], .20, .05, "vermelho", 661, C_); trapo(-.20, -1, .52, 1.34, .70, "vermelho", 662, T_); caixa((.27, .09, 1.74), (.012, .012, .10), "boca", 663, C_, ("X", 25))
    if b == "golem":
        for x, y, z, a, l_ in ((.375, -.24, 1.36, 30, .22), (.375, .26, 1.24, -40, .20), (.30, .14, .95, 20, .22), (.30, -.16, .92, -30, .18)): tubo([(x, y - .5 * l_ * math.cos(r(a)), z - .5 * l_ * math.sin(r(a))), (x + .01, y, z + .02), (x, y + .5 * l_ * math.cos(r(a)), z + .5 * l_ * math.sin(r(a)))], [.008, .020, .008], "lava", 664, T_, 5)
        for l, s in LADOS: tufos([((g_.uniform(-.14, .14), s * .79, .96), (g_.uniform(-.6, .6), s * .4, .9)) for _ in range(9)], .13, .045, "capim", 665, "cotov" + l); elipse((.10, s * .80, 1.66), (.04, .04, .03), "flor", 666, "ombro" + l); [tubo([(.10 - k * .12, s * 1.0, 1.52 - k * .02), (.12 - k * .12, s * 1.045, 1.30), (.09 - k * .12, s * 1.03, 1.12)], [.022, .02, .006], "capim", 667, "ombro" + l, 5) for k in range(2)]
    if b == "lobo": elipse((.60, 0, .86), (.20, .23, .22), "lobo", 6, T_); [elipse((.70, s * .115, 1.00), (.12, .075, .10), "lobo2", 12, C_) for s in (1, -1)]; tufos([((.55, sy * .13, .92 - k * .10), (.35, sy * .9, -.7)) for k in range(3) for sy in (-1.5, -.8, .8, 1.5)], .20, .065, "lobo2", 24, T_); cicatriz((.84, .05, 1.10), (.90, .10, 1.03), 610, C_, 2); anel((.50, 0, .88), .22, .235, .03, .03, "aco", 668, T_)
    if b == "aranha": [elipse((-.62, 0, 1.31), (.12, .09, .03), "osso", 670, "abd")] and [elipse((-.56, s * .035, 1.335), (.025, .022, .015), "boca", 671, "abd") for s in (1, -1)]; [tubo([(-1.28, y, .74), (-1.40, y * 2, .50), (-1.42, y * 3, .22)], [.010, .008, .004], "fio", 672, "abd", 4) for y in (-.03, .03)]
    if b == "formiga": [cicatriz((-.50, .22, 1.08), (-.72, .20, 1.10), 610, "abd", 3, "formiga2")]; anel((.02, 0, .70), .02, .215, .07, .025, "couro", 674, T_); [elipse((.05, s * .18, .80), (.05, .03, .05), "cobre", 675, T_) for s in (1, -1)]; tufos([((.60, s * .10, .98), (-.2, s * .3, 1)) for s in (1, 0, -1)], .10, .035, "osso", 676, C_)
def espadinha(c, k=1.0): x, y, z = c; torno((x, y, z + .10), (x, y, z + .02), [(0, .024), (1, .024)], "madeira", 680, R_, 6); caixa((x, y, z + .01), (.09, .04, .025), "cobre", 681, R_); torno((x, y, z), (x - .06, y, z - .24 * k), [(0, .045), (.8, .035), (1, .01)], "couro", 682, R_, 8, (1, .5)); elipse((x - .055 * .9, y, z - .23 * k), (.022, .016, .025), "cobre", 683, R_)
def correiaT(rx, ry): tubo([(-.20, -ry, 1.40), (rx * .7, -ry * .55, 1.38), (rx + .10, 0, 1.18), (rx * .8, ry * .75, .98), (-.15, ry, .90)], [.035] * 5, "couro", 684, T_, 7); caveira((rx + .14, 0, 1.18), 1.0, 685, T_)
exec(compile(open(os.path.join(AQUI, 'td.py'), encoding='utf8').read(), 'td.py', 'exec'))
exec(compile(open(os.path.join(AQUI, 'cinco.py'), encoding='utf8').read(), 'cinco.py', 'exec'))
exec(compile(open(os.path.join(AQUI, 'doze.py'), encoding='utf8').read(), 'doze.py', 'exec'))
if bicho in GENTE and bicho not in globals(): pessoa(*GENTE[bicho])
else: globals()[bicho]()
detalhes()
if bicho not in ("formiga", "tigre", "ogro", "rato", "aranha", "lobo"):
    for n_ in ("parado", "andar", "atacar"):
        for q in A[n_]: a = q["cabeca"]; q["cabeca"] = (a[0], a[1] + 17, a[2])
# ---- proporcao e pose de combate
HUMANO = bicho not in ("tigre", "lobo", "orc", "ogro", "minotauro", "golem", "aranha", "formiga")
if HUMANO: ESC *= .92
FINO = dict(ombroe=.86, ombrod=.86) if HUMANO else {}
def guarda():
    if "maod" not in J or bicho in ("golem", "zumbi"): return
    dois = "bucaneiro" in bicho or "arqueiro" in bicho or bicho == "zumbi"
    for n_ in ("parado", "andar"):
        for i, q in enumerate(A[n_]):
            w = total(q) + q["maod"][1]; e_ = q.get("maoe"); we = q["tronco"][1] + q["ombroe"][1] + q["cotove"][1] + e_[1] if e_ else 0; s_ = math.sin(2 * math.pi * i / len(A[n_])); b = q["ombroe"][1] * .5
            if n_ == "parado" and bicho not in ("fada", "harpia"):
                q.update(pernas(20, 30, -14, 24)); q["coxae"] = (13, 20, 0); q["coxad"] = (-13, -14, 0); q["dz"] -= .02 + .012 * s_; q["raiz"] = (0, 0, 0); q["tronco"] = (0, -11 - 1.5 * s_, 12)
                q["cabeca"] = (0, (24 if HUMANO else 8) + 2 * s_, -10)
            if dois: continue
            q["ombrod"] = (-24, (4 if n_ == "parado" else 4 + q["ombrod"][1] * .5), 0); q["cotovd"] = (0, 62, 0); q["maod"] = (0, w - total(q), 0)
            q["ombroe"] = (24, 12 if n_ == "parado" else 8 + b, 0); q["cotove"] = (0, 66, 0)
            if e_: q["maoe"] = (0, we - (q["tronco"][1] + 78), 0)
guarda()
for n_ in ("parado", "andar"):
    for q in A[n_]:
        if bicho == "fada": q["ombrod"] = (-34, 10, 0); q["cotovd"] = (0, 40, 0); q["maod"] = (22, 84 - total(q), 0)
        if bicho == "esqueleto": q["ombroe"] = (30, 4, -40); q["cotove"] = (0, 40, -20)
if bicho in ("tigre", "orc", "minotauro", "ogro"):
    for n_ in ("parado", "andar"):
        for q in A[n_]: q["ombroe"] = (20, -22, 0); q["cotove"] = (0, 34, 0)
POSE = globals().get('POSE'); ajustar(); GIRO = globals().get('GIRO', 20) if qual == 'teste' else 0; import pickle; from pinta2 import pintar; F = FONTE[1]; ta = "CW, CH = 256 * E, 224 * E; M = estudio(CW, CH, 128 * E, 146 * E)"; assert ta in F; F = F.replace(ta, "CW, CH = 800, 760; M = estudio(CW, CH, 400, 480)\nfor n_, f_ in FINO.items(): J[n_].scale = (f_,) * 3\n").replace("(ESC,) * 3", "(ESC, ESC, ESC * ESCZ)").replace("res = np.zeros((8, len(A[qual]), CH, CW, 10), np.float32)", "ITENS = []")
i0 = F.index("res[d, i] = passes("); i1 = F.index("np.savez("); i2 = F.index("if qual ==", i1); F = F[:i0] + 'ITENS.append(quadro(d, i, passes(M, os.path.join(out, f"{bicho}_{qual}.exr"))))\n' + 'pickle.dump(ITENS, open(os.path.join(out, f"{bicho}_{qual}.pkl"), "wb")); os.remove(os.path.join(out, f"{bicho}_{qual}.exr"))\n' + F[i2:]
def quadro(d, i, P):
    ys, xs = np.where(P[..., 0] > 0); H, W = P.shape[:2]; corte = xs.min() < 2 or ys.min() < 2 or xs.max() > W - 3 or ys.max() > H - 3; X0, X1, Y0, Y1 = max(0, xs.min() - 8), min(W, xs.max() + 9), max(0, ys.min() - 8), min(H, ys.max() + 9)
    a = pintar(P[Y0:Y1, X0:X1]); q, p = np.where(a[..., 3] > 0); x0, x1, y0, y1 = p.min(), p.max() + 1, q.min(), q.max() + 1; return d, i, a[y0:y1, x0:x1], int(X0 + x0 - 400), int(Y0 + y0 - 480), bool(corte)
F = F.replace("[0, 7, 6, 2] if", "[0] if").replace("d * math.pi / 4)", "d * math.pi / 4 - math.radians(GIRO))"); i_ = F.index("if qual == \"teste\": A["); F = F[:i_] + "A['teste'] = [POSE or A['parado'][0]]" + F[F.index(chr(10), i_):]
exec(F)
