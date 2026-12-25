Y = .64
junta("raiz", (0, 0, .66)); junta("tronco", (0, 0, .80), "raiz"); junta("cabeca", (.14, 0, 1.40), "tronco")
for l, s in (("e", 1), ("d", -1)):
    junta("ombro" + l, (0, s * Y, 1.32), "tronco"); junta("cotov" + l, (0, s * (Y + .05), .95), "ombro" + l); junta("mao" + l, (0, s * (Y + .05), .56), "cotov" + l)
    junta("coxa" + l, (0, s * .22, .62), "raiz"); junta("canela" + l, (0, s * .24, .34), "coxa" + l)
T_, C_, R_ = "tronco", "cabeca", "raiz"
def leque(c, rx, ry, a0, a1, n, desce, abre=1.0):
    P = []
    for i in range(n):
        a = math.radians(a0 + (a1 - a0) * i / max(1, n - 1)); P.append(((c[0] + rx * math.cos(a), c[1] + ry * math.sin(a), c[2] + g_.uniform(-.02, .02)), (math.cos(a) * abre, math.sin(a) * abre, -desce + g_.uniform(-.15, .15))))
    return P
# ---- tronco: cada musculo e uma peca, para a linha escura desenhar a separacao
elipse((-.05, 0, 1.17), (.30, .48, .30), "pele", 2, T_); elipse((.0, 0, .93), (.27, .35, .22), "pele", 2, T_)
for s in (1, -1):
    elipse((.19, s * .19, 1.20), (.17, .215, .145), "pele", 3 + (s > 0), T_, ("X", s * 12)); elipse((-.03, s * .30, 1.42), (.17, .27, .11), "pele", 5, T_, ("X", s * -24))
    elipse((-.24, s * .20, 1.22), (.13, .21, .20), "pele", 6 + (s > 0), T_); elipse((-.02, s * .37, 1.02), (.18, .11, .18), "pele", 5, T_)
    for i, z in enumerate((1.035, .935)): elipse((.255, s * .085, z), (.07, .082, .055), "pele", 8 + (i + (s > 0)) % 2, T_)
# correia com fivela e osso
v = []; N_ = 24
for i in range(N_):
    a = 2 * math.pi * i / N_; c = Vector((.375 * math.cos(a) - .01, .50 * math.sin(a), 1.13 + .29 * math.sin(a))); n = Vector((math.cos(a), math.sin(a) * .7, 0)); q = Vector((0, 0, .055))
    v += [c + q, c + n * .05 + q, c + n * .05 - q, c - q]
malha(v, [(i * 4 + k, i * 4 + (k + 1) % 4, ((i + 1) % N_) * 4 + (k + 1) % 4, ((i + 1) % N_) * 4 + k) for i in range(N_) for k in range(4)], "couro", 70, T_, False)
caixa((.40, .05, 1.165), (.06, .16, .15), "aco", 71, T_, ("X", 30)); caixa((.43, .05, 1.165), (.04, .07, .06), "couro", 70, T_, ("X", 30))
# cinto largo, placa com caveira, bolsas
torno((0, 0, .70), (0, 0, .87), [(0, .37), (.08, .40), (.92, .39), (1, .36)], "couro", 72, R_, esc=(.86, 1.06))
for z in (.715, .85): torno((0, 0, z), (0, 0, z + .025), [(0, .40), (.5, .425), (1, .40)], "cobre", 73, R_, esc=(.86, 1.06))
elipse((.37, 0, .80), (.07, .12, .13), "osso", 74, R_); caixa((.40, 0, .70), (.06, .11, .07), "osso", 74, R_)
for s in (1, -1): elipse((.43, s * .05, .81), (.03, .035, .04), "boca", 75, R_); torno((.36, s * .10, .88), (.36, s * .22, 1.0), [(0, .04), (1, .006)], "osso", 74, R_, 8)
caixa((.14, .42, .72), (.20, .12, .19), "couro", 76, R_); caixa((.14, .46, .79), (.22, .08, .08), "madeira", 77, R_); caixa((-.12, -.43, .72), (.17, .11, .16), "couro", 76, R_); caixa((-.12, -.47, .78), (.19, .07, .07), "madeira", 77, R_)
# saia de pele por baixo e pano vermelho rasgado com dobras
for k, (n, z, m) in enumerate(((20, .70, .24), (16, .60, .20))): tufos(leque((0, 0, z), .30, .36, 0, 342, n, 2.2), .19, .075, "pelo", 78 + k, R_)
def pano(x, k, larg, comp, parte):
    nx, nz = 10, 7; vs = []
    for j in range(nz):
        for i in range(nx):
            y = (i / (nx - 1) - .5) * larg * (1 + .25 * j / (nz - 1)); z = .76 - comp * j / (nz - 1) * (1 + .22 * ((i * 7) % 5 - 2) / 2 * (j == nz - 1)); vs.append((x + k * (.05 + .10 * j / (nz - 1) + .035 * math.sin(i * 1.9) * j / nz), y, z))
    malha(vs, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], "vermelho", parte, R_, False)
pano(.33, 1, .30, .50, 80); pano(-.33, -1, .36, .50, 81)
# ---- cabeca projetada para a frente
elipse((.16, 0, 1.63), (.25, .235, .235), "pele", 1, C_); elipse((.24, 0, 1.485), (.23, .225, .12), "pele", 20, C_); elipse((.05, 0, 1.45), (.20, .22, .16), "pele", 2, C_)
for s in (1, -1):
    elipse((.345, s * .095, 1.695), (.075, .115, .042), "pele", 21, C_, ("X", s * 20)); elipse((.33, s * .14, 1.575), (.08, .07, .055), "pele", 22, C_)
    elipse((.385, s * .10, 1.645), (.032, .05, .028), "olho", 23, C_); elipse((.43, s * .045, 1.585), (.035, .04, .032), "pele", 24, C_)
    torno((.40, s * .135, 1.47), (.44, s * .165, 1.67), [(0, .048), (.45, .044), (1, .006)], "osso", 25, C_, 8)
    v = [(.10, s * .21, 1.70), (.16, s * .22, 1.60), (.06, s * .21, 1.56), (-.02, s * .40, 1.53), (-.16, s * .58, 1.80), (.02, s * .42, 1.83), (.05, s * .30, 1.62)]
    malha(v, [(0, 6, 5), (6, 4, 5), (6, 3, 4), (6, 2, 3), (1, 2, 6), (0, 1, 6), (0, 5, 4, 3, 2)], "pele", 26, C_, False); torno((.0, s * .40, 1.66), (.0, s * .40, 1.60), [(0, .035), (.5, .045), (1, .03)], "cobre", 27, C_, 8)
elipse((.44, 0, 1.61), (.05, .045, .055), "pele", 24, C_); elipse((.435, 0, 1.505), (.045, .15, .022), "boca", 28, C_)
for k in (-1.5, -.5, .5, 1.5): caixa((.465, k * .045, 1.515), (.02, .03, .03), "osso", 25, C_)
# moicano trancado
tufos([((.30 - i * .075, sy * .035, 1.835 + .045 * math.sin(i * .5) - max(0, i - 4) * .055), (-.75 - .1 * i, sy * .62, 1.0 - i * .17 - .25 * abs(sy))) for i in range(9) for sy in (-1, 0, 1)], .23, .055, "cabelo", 29, C_)
for i in range(4): elipse((-.17 - i * .05, 0, 1.50 - i * .10), (.055, .06, .062), "cabelo", 90 + i % 2, C_)
torno((-.33, 0, 1.13), (-.34, 0, 1.08), [(0, .05), (1, .05)], "cobre", 27, C_, 8)
# ---- bracos (os dois iguais)
for l, s, p in (("e", 1, 10), ("d", -1, 40)):
    y = s * (Y + .05); O, Q, M_ = "ombro" + l, "cotov" + l, "mao" + l
    elipse((0, s * (Y + .0), 1.30), (.215, .20, .22), "pele", p, O, ("X", s * 14)); elipse((.07, y, 1.10), (.135, .145, .165), "pele", p + 1, O); elipse((-.08, y, 1.09), (.125, .14, .18), "pele", p + 2, O)
    elipse((.02, y, .86), (.175, .165, .16), "pele", p + 3, Q); capsula((0, y, .84), (0, y, .62), .16, .12, "pele", p + 3, Q)
    torno((0, y, .82), (0, y, .60), [(0, .185), (.06, .205), (.94, .165), (1, .145)], "couro", p + 4, Q, 12, liso=False)
    for z, rr in ((.79, .21), (.64, .182)): torno((0, y, z), (0, y, z - .035), [(0, rr - .01), (.5, rr + .008), (1, rr - .012)], "cobre", p + 5, Q, 14)
    for a in range(0, 360, 60): torno((.17 * math.cos(math.radians(a)), y + .17 * math.sin(math.radians(a)), .715), (.25 * math.cos(math.radians(a)), y + .25 * math.sin(math.radians(a)), .73), [(0, .035), (1, .005)], "aco", p + 6, Q, 6)
    elipse((0, y, .52), (.13, .125, .13), "pele", p + 7, M_)
    for k in range(4): elipse((.095 - k * .0, y + (k - 1.5) * .062, .475), (.075, .036, .075), "pele", p + 8 + k % 2, M_)
    elipse((.06, y - s * .12, .54), (.085, .045, .05), "pele", p + 9, M_)
# pernas: calca, bota com pele e bico de ferro
for l, s, p in (("e", 1, 50), ("d", -1, 60)):
    h = s * .23; A_, B_ = "coxa" + l, "canela" + l
    capsula((0, h, .60), (.02, h, .40), .185, .165, "couro", p, A_); elipse((.12, h, .37), (.09, .11, .09), "aco", p + 1, B_)
    torno((0, h, .36), (0, h, .06), [(0, .14), (.5, .155), (1, .15)], "couro", p + 2, B_, 14); tufos(leque((0, h, .33), .14, .14, 0, 330, 11, 1.6), .13, .06, "pelo", p + 3, B_)
    elipse((.09, h, .075), (.22, .135, .095), "couro", p + 4, B_); elipse((.23, h, .07), (.10, .12, .08), "aco", p + 5, B_)
    for z in (.13, .20): torno((0, h, z), (0, h, z + .035), [(0, .15), (.5, .172), (1, .15)], "madeira", p + 6, B_, 12)
# ---- ombreira: tres placas sobrepostas, gola de pele, espinhos
y = Y + .02
tufos(leque((0, y - .02, 1.36), .21, .24, -20, 200, 13, .9) + leque((0, y - .02, 1.36), .21, .24, 200, 340, 7, .5), .18, .07, "pelo", 100, "ombroe")
for k, (dz, dy, rr) in enumerate(((.0, .13, .215), (.075, .06, .225), (.15, -.02, .20))): elipse((0, y + dy, 1.33 + dz), (rr * 1.08, rr, rr * .62), "aco", 101 + k, "ombroe", ("X", -32))
for k in (-1, 0, 1): torno((k * .15, y + .08, 1.50 - abs(k) * .03), (k * .20, y + .20, 1.72 - abs(k) * .05), [(0, .05), (.3, .042), (1, .005)], "osso", 105, "ombroe", 7)
# ---- machado
y = Y + .05; hx, hy, hz = .04, -y, .52
torno((hx - .44, hy, hz), (hx + 1.10, hy, hz), [(0, .042), (.03, .05), (.97, .045), (1, .04)], "madeira", 110, "maod", 8)
for i in range(4): x = hx + .22 + i * .075; torno((x, hy, hz), (x + .045, hy, hz), [(0, .05), (.5, .066), (1, .05)], "couro", 111, "maod", 8)
torno((hx - .50, hy, hz), (hx - .42, hy, hz), [(0, .03), (.4, .075), (1, .05)], "aco", 112, "maod", 8); torno((hx + .68, hy, hz), (hx + .99, hy, hz), [(0, .07), (.1, .095), (.9, .095), (1, .07)], "aco", 113, "maod", 8, liso=False); torno((hx + 1.08, hy, hz), (hx + 1.32, hy, hz), [(0, .06), (1, .006)], "aco", 113, "maod", 6)
def lamina(s, k):
    f = lambda q: [(hx + .83 + a * k, hz + s * b * k) for a, b in q]
    corpo = [(-.10, .06), (-.13, .20), (-.27, .36), (-.12, .42), (.02, .44), (.17, .42), (.30, .37), (.15, .21), (.11, .06)]; fio = [(-.27, .36), (-.42, .42), (-.30, .53), (-.13, .585), (-.06, .54), (.0, .60), (.17, .58), (.33, .52), (.44, .40), (.30, .37), (.17, .42), (.02, .44), (-.12, .42)]
    prisma(f(corpo), hy - .055, hy + .055, "aco", 114, "maod"); prisma(f(fio), hy - .035, hy + .035, "fio", 115, "maod"); prisma(f([(-.06, .16), (0, .32), (.06, .16)]), hy - .075, hy + .075, "cobre", 116, "maod")
lamina(-1, 1.0); lamina(1, .62)
tufos([((hx + .64, hy + .04 * k, hz - .03), (-.4 - .2 * k, .3 * k, -1)) for k in (-1, 0, 1)], .24, .05, "vermelho", 117, "maod")