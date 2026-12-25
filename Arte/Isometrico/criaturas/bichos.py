import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from base import *; limpar()
from poses import *
import bmesh
bicho, qual, out = sys.argv[sys.argv.index("--") + 1:]; T_, C_, R_ = "tronco", "cabeca", "raiz"; LADOS = (("e", 1), ("d", -1)); ESC = 1.0; CAB = 1.0
def tubo(pts, raios, mat, parte, pai=None, n=8, liso=True):
    P = [Vector(p) for p in pts]; vs = []
    for i, p in enumerate(P):
        d = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); u = d.cross(Vector((.13, .21, 1))).normalized(); w = d.cross(u)
        vs += [p + (u * math.cos(2 * math.pi * k / n) + w * math.sin(2 * math.pi * k / n)) * raios[i] for k in range(n)]
    L = len(P); return malha(vs, [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(L - 1) for k in range(n)] + [tuple(range(n)), tuple(range((L - 1) * n, L * n))], mat, parte, pai, liso)
def anel(c, rx, ry, alt, esp, mat, parte, pai, incl=0, n=22):
    vs = []
    for i in range(n):
        a = 2 * math.pi * i / n; p = Vector((c[0] + rx * math.cos(a), c[1] + ry * math.sin(a), c[2] + incl * math.cos(a))); e = Vector((math.cos(a), math.sin(a), 0)) * esp; z = Vector((0, 0, alt / 2)); vs += [p + z, p + e + z * .6, p + e - z * .6, p - z]
    return malha(vs, [(i * 4 + k, i * 4 + (k + 1) % 4, ((i + 1) % n) * 4 + (k + 1) % 4, ((i + 1) % n) * 4 + k) for i in range(n) for k in range(4)], mat, parte, pai, False)
def bloco(c, t, mat, parte, pai, q=.44, rot=None):              # pedra lascada: caixa de cantos cortados e tortos
    q = max(q, .40); R = Matrix.Rotation(math.radians(rot[1]), 3, rot[0]) if rot else Matrix.Identity(3); bm = bmesh.new()
    for i in (-1, 1):
        for j in (-1, 1):
            for k in (-1, 1):
                for e in range(3): v = [i * t[0] / 2, j * t[1] / 2, k * t[2] / 2]; v[e] *= 1 - q - g_.random() * q; bm.verts.new(Vector(c) + R @ Vector(v))
    bmesh.ops.convex_hull(bm, input=bm.verts); bm.verts.ensure_lookup_table(); us = [v for v in bm.verts if v.link_faces]; n = {v: i for i, v in enumerate(us)}; vs = [v.co.copy() for v in us]; fs = [tuple(n[v] for v in f.verts) for f in bm.faces]; bm.free(); V, F, N = refazer(vs, fs, .032, 5); return malha(relevo(V, N, .035, 3.2, parte).tolist(), F, mat, parte, pai, True)
def trapo(x, k, larg, z0, comp, mat, parte, pai=R_):
    nx, nz = 10, 6; vs = []
    for j in range(nz):
        for i in range(nx): q = j / (nz - 1); vs.append((x + k * (.03 + .09 * q + .03 * math.sin(i * 1.9) * q), (i / (nx - 1) - .5) * larg * (1 + .2 * q), z0 - comp * q * (1 + .24 * ((i * 7) % 5 - 2) / 2 * (j == nz - 1))))
    malha(vs, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], mat, parte, pai, False)
def esqueleto_juntas(Y, cab=(.14, 0, 1.40)):
    junta(R_, (0, 0, .66)); junta(T_, (0, 0, .80), R_); junta(C_, cab, T_)
    for l, s in LADOS:
        junta("ombro" + l, (0, s * Y, 1.32), T_); junta("cotov" + l, (0, s * (Y + .05), .95), "ombro" + l); junta("mao" + l, (0, s * (Y + .05), .56), "cotov" + l); junta("coxa" + l, (0, s * .22, .62), R_); junta("canela" + l, (0, s * .24, .34), "coxa" + l)

def esqueleto():
    global CAB, ESC; ESC = 1.10; CAB = 1.12; Y = .40; esqueleto_juntas(Y, (.06, 0, 1.36))
    elipse((.08, 0, 1.64), (.27, .25, .24), "osso", 1, C_); elipse((.17, 0, 1.49), (.17, .18, .10), "osso", 1, C_); elipse((.17, 0, 1.40), (.17, .165, .065), "osso", 2, C_)
    for s in (1, -1): elipse((.31, s * .105, 1.62), (.07, .08, .08), "boca", 3, C_); elipse((.375, s * .10, 1.62), (.03, .042, .042), "olho", 4, C_); elipse((.26, s * .17, 1.52), (.07, .05, .035), "osso", 5, C_)
    elipse((.345, 0, 1.535), (.03, .03, .045), "boca", 3, C_)
    for k in range(5): caixa((.335 - .012 * abs(k - 2), (k - 2) * .052, 1.44), (.03, .036, .05), "osso", 5 + k % 2, C_)
    torno((.0, 0, 1.77), (.0, 0, 2.02), [(0, .272), (.35, .26), (.7, .18), (1, .04)], "ferrugem", 7, C_); anel((.0, 0, 1.77), .262, .255, .06, .03, "aco", 8, C_); torno((.05, 0, 1.98), (.05, 0, 2.18), [(0, .06), (.4, .05), (1, .008)], "aco", 8, C_, 8)
    for a in range(20, 380, 60): elipse((.27 * math.cos(r(a)), .26 * math.sin(r(a)), 1.77), (.025, .025, .025), "cobre", 9, C_)
    for a in (0, 90, 180, 270): tubo([(q * math.cos(r(a)), q * math.sin(r(a)), z) for q, z in ((.26, 1.80), (.25, 1.87), (.17, 1.96), (.04, 2.03))], [.018, .018, .018, .018], "aco", 8, C_, 6)
    elipse((-.02, 0, 1.10), (.15, .20, .22), "boca", 10, T_)
    for i in range(6): elipse((-.10, 0, .76 + i * .105), (.07, .065, .05), "osso", 11 + i % 2, T_)
    for i in range(4): anel((-.0, 0, 1.27 - i * .095), .20 - i * .012, .265 - i * .02, .055, .035, "osso", 13 + i % 2, T_, -.05)
    caixa((.215, 0, 1.15), (.05, .06, .30), "osso", 15, T_); tubo([(-.02, -Y, 1.34), (.10, 0, 1.33), (-.02, Y, 1.34)], [.05, .045, .05], "osso", 16, T_)
    elipse((0, 0, .73), (.17, .25, .10), "osso", 17, R_); anel((0, 0, .80), .22, .28, .11, .04, "couro", 18, R_); caixa((.265, 0, .80), (.05, .15, .13), "cobre", 19, R_); trapo(.23, 1, .26, .76, .40, "couro", 20); trapo(-.23, -1, .30, .76, .36, "couro", 21)
    for l, s in LADOS:
        y, h, p = s * (Y + .05), s * .23, 30 if s > 0 else 50; O, Q, M_ = "ombro" + l, "cotov" + l, "mao" + l
        elipse((0, s * Y, 1.32), (.09, .09, .09), "osso", p, O); capsula((0, y, 1.28), (0, y, .99), .06, .052, "osso", p + 1, O); elipse((0, y, .95), (.075, .075, .075), "osso", p + 2, Q)
        for d in (-.035, .035): capsula((d, y, .92), (d, y, .62), .04, .036, "osso", p + 3 + (d > 0), Q)
        elipse((0, y, .54), (.075, .07, .075), "osso", p + 5, M_)
        for k in range(3): capsula((.05, y + (k - 1) * .05, .52), (.075, y + (k - 1) * .05, .44), .027, .024, "osso", p + 6 + k % 2, M_)
        capsula((0, h, .60), (0, h, .40), .068, .058, "osso", p + 8, "coxa" + l); elipse((.02, h, .35), (.085, .08, .08), "osso", p + 9, "canela" + l); capsula((0, h, .32), (0, h, .10), .055, .05, "osso", p + 10, "canela" + l)
        torno((0, h, .28), (0, h, .08), [(0, .12), (.1, .13), (1, .105)], "ferrugem", p + 11, "canela" + l, 10, liso=False); elipse((.09, h, .05), (.17, .09, .055), "osso", p + 12, "canela" + l)
    elipse((0, -Y - .03, 1.40), (.19, .17, .12), "ferrugem", 70, "ombrod", ("X", 28)); torno((0, -Y - .06, 1.48), (0, -Y - .16, 1.68), [(0, .05), (1, .006)], "aco", 71, "ombrod", 6)
    y = Y + .17; torno((.04, y, .72), (.04, y + .07, .72), [(0, .42), (.6, .42), (1, .37)], "madeira", 72, "cotove", 22, liso=False)
    for a in range(0, 360, 15): q, u = r(a), r(a + 15); tubo([(.04 + .41 * math.cos(q), y + .05, .72 + .41 * math.sin(q)), (.04 + .41 * math.cos(u), y + .05, .72 + .41 * math.sin(u))], [.045, .045], "ferrugem", 73, "cotove", 6)
    elipse((.04, y + .09, .74), (.13, .05, .13), "osso", 74, "cotove"); caixa((.04, y + .09, .61), (.12, .06, .08), "osso", 74, "cotove")
    for d in (-.05, .05): elipse((.04 + d, y + .135, .745), (.032, .02, .036), "boca", 75, "cotove")
    y = -(Y + .05); hx, hz = .06, .50; torno((hx - .16, y, hz), (hx + .16, y, hz), [(0, .04), (1, .04)], "couro", 76, "maod", 8); elipse((hx - .19, y, hz), (.06, .055, .055), "cobre", 77, "maod"); caixa((hx + .18, y, hz), (.07, .10, .34), "cobre", 77, "maod")
    prisma([(hx + .2, hz + .09), (hx + .5, hz + .10), (hx + .52, hz + .06), (hx + .56, hz + .11), (hx + .86, hz + .15), (hx + 1.10, hz - .02), (hx + .8, hz - .04), (hx + .2, hz - .02)], y - .03, y + .03, "aco", 78, "maod")
    prisma([(hx + .2, hz - .02), (hx + .8, hz - .04), (hx + 1.10, hz - .02), (hx + .82, hz - .13), (hx + .62, hz - .11), (hx + .58, hz - .07), (hx + .54, hz - .11), (hx + .2, hz - .09)], y - .02, y + .02, "fio", 79, "maod")
    for q in sum(A.values(), []):
        if "raiz" not in q or q["raiz"] == (0, 0, 0): q["ombroe"] = (16, 24 + q["ombroe"][1] * .25, 0); q["cotove"] = (0, 58, 0)

def machado(Y):
    # ---- machado
    hx, hy, hz = .04, -(Y + .05), .52
    torno((hx - .44, hy, hz), (hx + 1.10, hy, hz), [(0, .042), (.03, .05), (.97, .045), (1, .04)], "madeira", 110, "maod", 8)
    for i in range(4): x = hx + .22 + i * .075; torno((x, hy, hz), (x + .045, hy, hz), [(0, .05), (.5, .066), (1, .05)], "couro", 111, "maod", 8)
    torno((hx - .50, hy, hz), (hx - .42, hy, hz), [(0, .03), (.4, .075), (1, .05)], "aco", 112, "maod", 8); torno((hx + .68, hy, hz), (hx + .99, hy, hz), [(0, .07), (.1, .095), (.9, .095), (1, .07)], "aco", 113, "maod", 8, liso=False); torno((hx + 1.08, hy, hz), (hx + 1.32, hy, hz), [(0, .06), (1, .006)], "aco", 113, "maod", 6)
    def lamina(s, k):
        f = lambda q: [(hx + .83 + a * k, hz + s * b * k) for a, b in q]
        corpo = [(-.10, .06), (-.13, .20), (-.27, .36), (-.12, .42), (.02, .44), (.17, .42), (.30, .37), (.15, .21), (.11, .06)]; fio = [(-.27, .36), (-.42, .42), (-.30, .53), (-.13, .585), (-.06, .54), (.0, .60), (.17, .58), (.33, .52), (.44, .40), (.30, .37), (.17, .42), (.02, .44), (-.12, .42)]
        prisma(f(corpo), hy - .055, hy + .055, "aco", 114, "maod"); prisma(f(fio), hy - .035, hy + .035, "fio", 115, "maod"); prisma(f([(-.06, .16), (0, .32), (.06, .16)]), hy - .075, hy + .075, "cobre", 116, "maod")
    lamina(-1, 1.0); lamina(1, .62)
    tufos([((hx + .64, hy + .04 * k, hz - .03), (-.4 - .2 * k, .3 * k, -1)) for k in (-1, 0, 1)], .24, .05, "vermelho", 117, "maod")

def musculos(m, Y):
    # ---- tronco: cada musculo e uma peca, para a linha escura desenhar a separacao
    elipse((-.05, 0, 1.17), (.30, .48, .30), m, 2, T_); elipse((.0, 0, .93), (.27, .35, .22), m, 2, T_)
    for s in (1, -1):
        elipse((.19, s * .19, 1.20), (.17, .215, .145), m, 3 + (s > 0), T_, ("X", s * 12)); elipse((-.03, s * .30, 1.42), (.17, .27, .11), m, 5, T_, ("X", s * -24))
        elipse((-.24, s * .20, 1.22), (.13, .21, .20), m, 6 + (s > 0), T_); elipse((-.02, s * .37, 1.02), (.18, .11, .18), m, 5, T_)
        for i, z in enumerate((1.035, .935)): elipse((.255, s * .085, z), (.07, .082, .055), m, 8 + (i + (s > 0)) % 2, T_)
    # ---- bracos (os dois iguais)
    for l, s, p in (("e", 1, 10), ("d", -1, 40)):
        y = s * (Y + .05); O, Q, M_ = "ombro" + l, "cotov" + l, "mao" + l
        elipse((0, s * (Y + .0), 1.30), (.215, .20, .22), m, p, O, ("X", s * 14)); elipse((.07, y, 1.10), (.135, .145, .165), m, p + 1, O); elipse((-.08, y, 1.09), (.125, .14, .18), m, p + 2, O)
        elipse((.02, y, .86), (.175, .165, .16), m, p + 3, Q); capsula((0, y, .84), (0, y, .62), .16, .12, m, p + 3, Q)
        torno((0, y, .82), (0, y, .60), [(0, .185), (.06, .205), (.94, .165), (1, .145)], "couro", p + 4, Q, 12, liso=False)
        for z, rr in ((.79, .21), (.64, .182)): torno((0, y, z), (0, y, z - .035), [(0, rr - .01), (.5, rr + .008), (1, rr - .012)], "cobre", p + 5, Q, 14)
        for a in range(0, 360, 60): torno((.17 * math.cos(math.radians(a)), y + .17 * math.sin(math.radians(a)), .715), (.25 * math.cos(math.radians(a)), y + .25 * math.sin(math.radians(a)), .73), [(0, .035), (1, .005)], "aco", p + 6, Q, 6)
        elipse((0, y, .52), (.13, .125, .13), m, p + 7, M_)
        for k in range(4): elipse((.095 - k * .0, y + (k - 1.5) * .062, .475), (.075, .036, .075), m, p + 8 + k % 2, M_)
        elipse((.06, y - s * .12, .54), (.085, .045, .05), m, p + 9, M_)

def minotauro():
    global ESC, CAB; ESC = 1.12; CAB = 1.12; Y = .66; esqueleto_juntas(Y, (.16, 0, 1.42)); musculos("mino", Y)
    elipse((.14, 0, 1.64), (.24, .22, .22), "mino", 1, C_); elipse((.36, 0, 1.55), (.20, .15, .135), "mino", 120, C_); elipse((.50, 0, 1.51), (.10, .135, .10), "mino2", 121, C_); elipse((.38, 0, 1.43), (.17, .11, .055), "mino", 122, C_)
    for s in (1, -1):
        elipse((.585, s * .06, 1.54), (.025, .03, .028), "boca", 123, C_); elipse((.31, s * .135, 1.675), (.045, .05, .036), "olho", 124, C_); elipse((.27, s * .14, 1.73), (.10, .08, .04), "mino", 125, C_, ("X", s * 18))
        tubo([(.10, s * .16, 1.80), (.10, s * .34, 1.84), (.14, s * .50, 1.90), (.20, s * .57, 2.05), (.24, s * .53, 2.24)], [.085, .082, .066, .045, .006], "osso", 126, C_, 9); anel((.10, s * .24, 1.82), .07, .02, .06, .02, "cobre", 127, C_)
        malha([(.06, s * .20, 1.70), (.10, s * .20, 1.62), (.0, s * .42, 1.60), (-.04, s * .40, 1.70)], [(0, 1, 2, 3)], "mino2", 128, C_, False); torno((.46, s * .10, 1.45), (.49, s * .13, 1.57), [(0, .028), (1, .005)], "osso", 129, C_, 6)
    tubo([(.60, .05 * math.cos(a), 1.46 + .055 * math.sin(a)) for a in [2 * math.pi * k / 10 for k in range(11)]], [.018] * 11, "cobre", 127, C_, 6)
    tufos([((.10 - i * .085, sy * .10, 1.83 - max(0, i - 2) * .09), (-.8, sy * .5, .7 - i * .22)) for i in range(7) for sy in (-1, 0, 1)], .22, .07, "cabelo", 130, C_); tufos([((-.20 + g_.uniform(-.06, .1), g_.uniform(-.36, .36), 1.50 - g_.random() * .25), (-.8, g_.uniform(-.6, .6), -.5)) for _ in range(34)], .24, .075, "cabelo", 131, T_); tufos(leque((.30, 0, 1.40), .06, .10, -80, 80, 6, 2.0), .20, .05, "cabelo", 132, C_)
    N_ = 24; v = []
    for i in range(N_): a = 2 * math.pi * i / N_; c = Vector((.375 * math.cos(a) - .01, .50 * math.sin(a), 1.13 + .29 * math.sin(a))); n = Vector((math.cos(a), math.sin(a) * .7, 0)); q = Vector((0, 0, .055)); v += [c + q, c + n * .05 + q, c + n * .05 - q, c - q]
    malha(v, [(i * 4 + k, i * 4 + (k + 1) % 4, ((i + 1) % N_) * 4 + (k + 1) % 4, ((i + 1) % N_) * 4 + k) for i in range(N_) for k in range(4)], "couro", 133, T_, False); elipse((.42, .05, 1.16), (.05, .10, .10), "aco", 134, T_)
    anel((0, 0, .78), .33, .40, .15, .05, "couro", 135, R_); caixa((.39, 0, .78), (.05, .17, .15), "cobre", 136, R_); trapo(.35, 1, .36, .74, .46, "lona", 137); trapo(-.35, -1, .42, .74, .46, "lona", 138); trapo(.10, 0, .84, .74, .26, "lona", 139)
    y = Y + .02; elipse((.02, y + .08, 1.44), (.25, .22, .17), "osso", 140, "ombroe", ("X", -30)); elipse((.20, y + .16, 1.38), (.12, .13, .09), "osso", 140, "ombroe")
    for d in (-.07, .07): elipse((.235, y + .15 + d, 1.45), (.035, .045, .045), "boca", 141, "ombroe")
    for k in range(4): torno((-.16 + k * .10, y + .10, 1.56), (-.20 + k * .13, y + .20, 1.84 - .05 * abs(k - 1.5)), [(0, .055), (1, .006)], "osso", 142 + k % 2, "ombroe", 7)
    for l, s in LADOS:
        h, p = s * .23, 150 if s > 0 else 160; A_, B_ = "coxa" + l, "canela" + l
        elipse((.01, h, .50), (.19, .175, .21), "mino", p, A_); capsula((.0, h, .34), (-.05, h, .16), .125, .09, "mino", p + 1, B_); tufos(leque((-.03, h, .26), .10, .10, 0, 330, 12, 1.5), .17, .06, "cabelo", p + 2, B_)
        for d in (-1, 1): torno((.02, h + d * .055, .13), (.08, h + d * .06, 0), [(0, .075), (1, .105)], "unha", p + 3 + (d > 0), B_, 8, liso=False)
    machado(Y)
    for q in A["andar"] + A["parado"]: q["tronco"] = (q["tronco"][0], q["tronco"][1] - 7, q["tronco"][2])

def golem():
    global ESC; ESC = 1.16; Y = .74; esqueleto_juntas(Y, (.16, 0, 1.38)); G = "golem"
    bloco((0, 0, 1.24), (.68, 1.10, .50), G, 1, T_); bloco((.04, 0, .92), (.50, .70, .26), G, 2, T_); bloco((.26, .27, 1.30), (.26, .46, .34), G, 3, T_, rot=("X", 8)); bloco((.26, -.27, 1.30), (.26, .46, .34), G, 4, T_, rot=("X", -8)); bloco((-.28, .1, 1.36), (.30, .60, .36), G, 5, T_)
    bloco((0, 0, .72), (.44, .58, .22), G, 6, R_); elipse((.40, 0, 1.17), (.07, .10, .11), "runa", 7, T_, None, 6, 4)
    for a in (35, 100, 150, 215, 270, 330): c, s = math.cos(r(a)), math.sin(r(a)); tubo([(.385, .11 * c, 1.17 + .11 * s), (.375, .19 * c + .02, 1.17 + .20 * s), (.33, .30 * c, 1.17 + .28 * s)], [.022, .018, .006], "runa" if a % 20 else "lava", 8, T_, 5)
    bloco((.16, 0, 1.68), (.44, .44, .36), G, 10, C_); bloco((.26, 0, 1.47), (.34, .38, .16), G, 11, C_); bloco((.30, 0, 1.78), (.24, .50, .10), G, 12, C_, .12); bloco((.14, 0, 1.92), (.40, .12, .20), G, 13, C_); bloco((.41, 0, 1.63), (.08, .09, .13), G, 14, C_)
    for s in (1, -1): caixa((.385, s * .115, 1.675), (.05, .10, .075), "lava", 15, C_); caixa((.425, s * .16, 1.78), (.02, .10, .025), "runa", 16, C_)
    for k in range(4): caixa((.435, (k - 1.5) * .075, 1.51), (.02, .05, .04), "boca", 17, C_)
    for l, s in LADOS:
        y, h, p = s * (Y + .05), s * .24, 30 if s > 0 else 50; O, Q, M_, A_, B_ = "ombro" + l, "cotov" + l, "mao" + l, "coxa" + l, "canela" + l
        bloco((0, s * (Y + .04), 1.42), (.58, .46, .44), G, p, O, .2, ("X", s * -16)); bloco((0, s * (Y + .06), 1.20), (.44, .40, .18), G, p + 1, O); elipse((0, y, 1.04), (.12, .12, .14), "lava", p + 2, O); bloco((0, y, 1.04), (.26, .25, .20), G, p + 3, O)
        bloco((.02, y, .82), (.46, .42, .30), G, p + 4, Q, .2); bloco((.02, y, .62), (.38, .36, .16), G, p + 5, Q); bloco((.02, y, .42), (.36, .36, .26), G, p + 6, M_)
        for k in range(3): bloco((.17, y + (k - 1) * .125, .37), (.17, .12, .22), G, p + 7 + k % 2, M_, .16)
        for dx, dz, t in ((-.08, .06, .16), (.08, .06, .16), (0, 0, .12)): caixa((dx, s * (Y + .285), 1.44 + dz), (.03, .03, t), "runa", p + 9, O, ("X", s * -16)); caixa((dx, y + s * .215, .82 + dz * .6), (.028, .03, t * .8), "runa", p + 9, Q)
        tufos([((g_.uniform(-.2, .2), s * (Y + g_.uniform(-.14, .16)), 1.62), (g_.uniform(-.7, .7), g_.uniform(-.7, .7), .8)) for _ in range(16)], .12, .055, "capim", p + 10, O)
        bloco((0, h, .50), (.34, .32, .28), G, p + 11, A_); bloco((.01, h, .27), (.32, .32, .20), G, p + 12, B_); bloco((.07, h, .10), (.48, .38, .20), G, p + 13, B_); caixa((.18, h, .27), (.02, .13, .03), "lava", p + 14, B_)
    for q in A["atacar"]: a, b, c = q["ombrod"], q["cotovd"], q["maod"]; q["ombrod"] = (-4, a[1], 0); q["ombroe"] = (4, a[1], 0); q["cotove"] = q["cotovd"] = (0, b[1] * .6, 0); q["maod"] = (0, 0, 0); q["tronco"] = (0, q["tronco"][1] * 1.15, 0)
    for q in A["andar"] + A["parado"]: q["maod"] = (0, 0, 0); q["cotovd"] = q["cotove"] = (0, 14, 0); q["tronco"] = (q["tronco"][0] * 2, q["tronco"][1], q["tronco"][2])

def lobo():
    global ESC, CAB; ESC = 1.38; CAB = 1.22; L, B = "lobo", "lobo2"; junta(R_, (0, 0, .66)); junta(T_, (.10, 0, .76), R_); junta(C_, (.52, 0, .92), T_); junta("queixo", (.66, 0, .92), C_); junta("cauda", (-.58, 0, .84), R_); junta("cauda2", (-.86, 0, .92), "cauda")
    elipse((.28, 0, .78), (.34, .25, .29), L, 1, T_); elipse((-.10, 0, .78), (.40, .20, .22), L, 2, R_); elipse((-.42, 0, .77), (.26, .22, .24), L, 3, R_); elipse((.36, 0, .66), (.24, .19, .20), B, 4, T_); elipse((-.05, 0, .66), (.36, .15, .13), B, 5, R_); elipse((.47, 0, .92), (.20, .19, .22), L, 6, T_)
    elipse((.66, 0, 1.06), (.19, .185, .17), L, 10, C_); torno((.74, 0, 1.02), (1.04, 0, .97), [(0, .135), (.3, .115), (.8, .085), (1, .05)], L, 11, C_, 12); torno((.72, 0, .975), (1.0, 0, .935), [(0, .10), (.6, .08), (1, .04)], B, 12, C_, 10); elipse((1.05, 0, 1.0), (.045, .05, .04), "boca", 13, C_)
    torno((.68, 0, .91), (.96, 0, .88), [(0, .09), (.6, .065), (1, .03)], B, 14, "queixo", 10); caixa((.84, 0, .925), (.24, .09, .02), "vermelho", 15, "queixo")
    for s in (1, -1):
        elipse((.80, s * .095, 1.085), (.04, .04, .032), "olho", 16, C_); elipse((.765, s * .11, 1.13), (.085, .06, .03), L, 17, C_, ("X", s * 22)); malha([(.56, s * .03, 1.17), (.73, s * .12, 1.15), (.53, s * .22, 1.08), (.57, s * .19, 1.44)], [(0, 1, 3), (1, 2, 3), (2, 0, 3), (0, 1, 2)], L, 18, C_, False); malha([(.675, s * .08, 1.20), (.68, s * .165, 1.15), (.60, s * .178, 1.37)], [(0, 1, 2)], "pintura", 19, C_, False)
        for x, z in ((.98, .915), (.90, .925), (.82, .93)): torno((x, s * .062, z), (x + .01, s * .066, z - .085), [(0, .022), (1, .003)], "osso", 20, C_, 5)
        torno((.93, s * .05, .89), (.94, s * .055, .97), [(0, .02), (1, .003)], "osso", 20, "queixo", 5); tufos([((.62 - k * .05, s * .16, 1.04 - k * .06), (-.8, s * .7, -.4)) for k in range(4)], .19, .065, B, 21, C_)
    tufos([((.52 - i * .10, sy * .11, 1.10 - .02 * i - .05 * abs(sy)), (-1, sy * .6, .75)) for i in range(5) for sy in (-1.4, -.7, 0, .7, 1.4)], .24, .075, L, 22, T_); tufos([((-.12 - i * .10, sy * .08, .98 - .01 * i), (-1, sy * .5, .5)) for i in range(5) for sy in (-1, 0, 1)], .18, .06, L, 23, R_); tufos([((.56, sy * .10, .80 - k * .08), (.4, sy * .4, -1)) for k in range(3) for sy in (-1, 0, 1)], .17, .06, B, 24, T_); tufos([((-.52, s * .18, .74 - k * .07), (-.7, s * .5, -.8)) for k in range(3) for s in (-1, 1)], .16, .06, L, 25, R_)
    tubo([(-.58, 0, .84), (-.74, 0, .87), (-.90, 0, .93)], [.08, .12, .13], L, 26, "cauda"); tubo([(-.86, 0, .92), (-1.04, 0, 1.03), (-1.18, 0, 1.18)], [.13, .11, .02], L, 27, "cauda2"); tufos([((-.80 - k * .07, (k % 3 - 1) * .07, .92 + k * .045), (-.9, (k % 3 - 1) * .5, .1)) for k in range(6)], .17, .06, B, 28, "cauda2")
    for x, p, pai in ((.10, 30, T_), (-.10, 33, R_)): elipse((x, 0, .83), (.155, .275, .235), "couro", p, pai); anel((x + .07, 0, .82), .02, .275, .05, .02, "cobre", p + 1, pai)
    for s in (1, -1):
        caixa((.02, s * .285, .84), (.30, .05, .22), "madeira", 36, R_, ("X", s * -12)); [elipse((.02 + d, s * .315, .84 + e), (.024, .02, .024), "aco", 37, R_) for d in (-.11, .11) for e in (-.07, .07)]
    anel((.50, 0, .84), .21, .20, .05, .03, "couro", 38, T_); [torno((.50 + .235 * math.cos(r(a)), .225 * math.sin(r(a)), .83), (.52 + .25 * math.cos(r(a)), .235 * math.sin(r(a)), .70), [(0, .03), (1, .004)], "osso", 39, T_, 5) for a in (-60, -30, 0, 30, 60)]
    for n, x in (("f", .36), ("t", -.44)):
        for l, s in LADOS:
            p = 40 + (n == "t") * 20 + (s < 0) * 10; A_, B_ = "coxa" + n + l, "canela" + n + l; junta(A_, (x, s * .17, .66), T_ if n == "f" else R_); tr = n == "t"; junta(B_, (x - (.10 if tr else 0), s * .18, .34), A_)
            elipse((x - .01, s * .18, .60), (.14 if tr else .115, .095, .19), L, p, A_); capsula((x, s * .18, .50), (x - (.10 if tr else 0), s * .18, .34), .095, .068, L, p + 1, A_); capsula((x - (.10 if tr else 0), s * .18, .33), (x - (.04 if tr else -.01), s * .18, .09), .062, .052, L, p + 2, B_); elipse((x + .05 - (.04 if tr else 0), s * .18, .055), (.115, .08, .055), B, p + 3, B_)
            for k in range(3): torno((x + .13 - (.04 if tr else 0), s * .18 + (k - 1) * .045, .05), (x + .20 - (.04 if tr else 0), s * .18 + (k - 1) * .05, .02), [(0, .02), (1, .004)], "unha", p + 4, B_, 5)
    A.clear(); pn = lambda fe, fd, te, td, j=(0, 0, 0, 0): {f"{a}{b}": (0, v, 0) for a, V in (("coxa", (fe, fd, te, td)), ("canela", [-q for q in j])) for b, v in zip(("fe", "fd", "te", "td"), V)}
    S = lambda i, n, f=0: math.sin(2 * math.pi * i / n + f)
    A["parado"] = [dict(pn(0, 0, 0, 0), tronco=(0, 1.5 * S(i, 6), 0), cabeca=(0, -4 + 3 * S(i, 6, -.8), 0), cauda=(0, 0, 14 * S(i, 6)), cauda2=(0, 0, 18 * S(i, 6, -.7)), queixo=(0, -6 - 5 * S(i, 6), 0)) for i in range(6)]
    A["andar"] = [dict(pn(36 * S(i, 8), 36 * S(i, 8, 3.6), 34 * S(i, 8, 3.14), 34 * S(i, 8, 6.7), [max(0, 48 * S(i, 8, 1.57 + f)) for f in (0, 3.6, 3.14, 6.7)]), dz=.035 * S(2 * i, 8), raiz=(0, 4 * S(i, 8, .8), 0), tronco=(0, -3 * S(i, 8), 0), cabeca=(0, 4 * S(i, 8, 2), 0), cauda=(0, -8 + 8 * S(i, 8), 8 * S(i, 8)), cauda2=(0, 0, 12 * S(i, 8, -.8)), queixo=(0, -10, 0)) for i in range(8)]
    #      dx   dz  corpo cab queixo frente tras joelhos
    V = [(-.03, -.03, -2, 4, 0, 8, -6, 12), (-.12, -.09, -5, 8, -8, 24, -12, 34), (-.16, -.12, -6, 10, -14, 28, -14, 42), (-.16, -.12, -6, 12, -18, 28, -14, 42), (.04, .04, 14, 8, -38, 50, -34, 30), (.24, .13, 13, 0, -44, 62, -46, 16), (.36, .06, 2, -10, -6, 40, -40, 8), (.38, .0, -4, -12, 0, 22, -26, 10), (.30, -.02, -3, -4, -4, 12, -16, 12), (.12, -.02, 0, 2, -4, 4, -6, 10)]
    A["atacar"] = [dict(pn(f, f - 7, t, t + 7, (j, j, j * .8, j * .8)), dx=x, dz=z, raiz=(0, c, 0), cabeca=(0, h, 0), queixo=(0, q, 0), cauda=(0, 10, 0)) for x, z, c, h, q, f, t, j in V]
    A["morrer"] = [dict(pn(k, k * .4, -k * .6, -k, (k, k * .7, k, k * .5)), raiz=(a, 0, 0), dz=z, cabeca=(0, -h, 0), queixo=(0, -h * .6, 0), cauda=(0, -h, 0)) for a, z, h, k in ((8, -.04, 6, 10), (22, -.12, 14, 20), (42, -.22, 20, 28), (64, -.32, 22, 32), (82, -.41, 20, 28), (90, -.43, 24, 24), (88, -.42, 26, 22), (90, -.43, 26, 22))]

def aranha():
    global ESC; ESC = 1.14; Q, D = "quitina", "quitina2"; junta(R_, (0, 0, .66)); junta(T_, (0, 0, .62), R_); junta("abd", (-.18, 0, .66), R_)
    elipse((-.62, 0, .86), (.56, .50, .44), Q, 1, "abd", ("Y", 12), 24, 16); torno((-1.14, 0, .80), (-1.32, 0, .74), [(0, .12), (1, .02)], D, 2, "abd", 8)
    for k in range(5): x = -.30 - k * .17; w = .30 * math.sin(math.pi * (k + 1) / 6.2) + .05; [elipse((x, s * w * .62, .86 + .42 * math.sqrt(max(.05, 1 - ((x + .62) / .56) ** 2 - (w * .62 / .5) ** 2)) - .02), (.055, w * .62, .05), D, 3 + k % 2, "abd", ("Z", s * 28)) for s in (1, -1)]
    P = []
    for k in range(70): z = 1 - 1.5 * (k + .5) / 70; a = k * 2.4; q = math.sqrt(max(0, 1 - z * z)); d = Vector((q * math.cos(a), q * math.sin(a), z)); P.append(((-.62 + d.x * .54, d.y * .48, .86 + d.z * .42), (d.x - .6, d.y, d.z)))
    tufos(P, .13, .032, Q, 6, "abd")
    elipse((.12, 0, .64), (.34, .30, .21), Q, 10, T_); elipse((.02, 0, .78), (.18, .16, .08), D, 11, T_); elipse((.36, 0, .62), (.17, .21, .17), Q, 12, T_)
    for s in (1, -1):
        elipse((.475, s * .095, .69), (.075, .082, .082), "olho", 13 + (s > 0), T_); elipse((.53, s * .075, .72), (.022, .022, .022), "fio", 15, T_)
        for x, y, z, q in ((.44, .20, .72, .036), (.38, .15, .80, .036), (.43, .055, .80, .032), (.36, .235, .64, .03)): elipse((x, s * y, z), (q, q, q), "olho", 16, T_)
        elipse((.50, s * .075, .52), (.085, .07, .10), D, 17, T_); tubo([(.54, s * .075, .46), (.60, s * .08, .36), (.57, s * .06, .24)], [.05, .036, .004], "osso", 18, T_, 7); elipse((.57, s * .06, .20), (.018, .018, .035), "capim", 19, T_)
        tubo([(.40, s * .20, .54), (.62, s * .27, .60), (.72, s * .22, .40)], [.045, .042, .025], D, 20, T_, 7)
        for k, ang in enumerate((48, 80, 112, 142)):
            n = f"p{k}{'e' if s > 0 else 'd'}"; c, q = math.cos(r(ang)), s * math.sin(r(ang)); L = (1.0, .9, .92, 1.08)[k]; b = Vector((.14 - k * .07, s * .18, .62)); e = Vector((c, q, 0)); p = 30 + k * 6 + (s < 0) * 30
            junta(n, b, T_); j = b + e * .46 * L + Vector((0, 0, .40)); f = b + e * .98 * L + Vector((0, 0, -.62)); m = j.lerp(f, .48) + e * .07; junta(n + "t", j, n)
            tubo([b, b.lerp(j, .5) + Vector((0, 0, .05)), j], [.065, .075, .055], Q, p, n); elipse(j, (.075, .075, .07), D, p + 1, n + "t"); tubo([j, m, m.lerp(f, .2)], [.058, .055, .04], Q, p + 2, n + "t"); tubo([m.lerp(f, .1), m.lerp(f, .6), f], [.045, .034, .010], D, p + 3, n + "t"); tufos([(j.lerp(m, w), (e.x * .6, e.y * .6, .5)) for w in (.1, .4, .7, 1)], .11, .03, D, p + 4, n + "t")
    A.clear()
    def pt(fn):
        o = {}
        for k in range(4):
            for l, s in LADOS: sw, li, ti = fn(k, s); o[f"p{k}{l}"] = (li * s, 0, -s * sw); o[f"p{k}{l}t"] = (ti * s, 0, 0)
        return o
    S = lambda x: math.sin(2 * math.pi * x)
    A["parado"] = [dict(pt(lambda k, s: (0, 1.5 * S(i / 6), -1.5 * S(i / 6))), dz=-.02 + .015 * S(i / 6), abd=(0, 3 * S(i / 6), 0)) for i in range(6)]
    A["andar"] = [dict(pt(lambda k, s: (lambda f: (19 * S(f), 20 * max(0, S(f + .25)), 6 * max(0, S(f + .25))))(i / 8 + ((k + (s > 0)) % 2) * .5 + k * .04)), dz=.02 * S(i / 4), abd=(0, 3 * S(i / 4), 5 * S(i / 8)), tronco=(0, 0, 3 * S(i / 8))) for i in range(8)]
    V = [(0, 0, 4, 10), (-.06, .02, 14, 40), (-.10, .04, 22, 62), (-.10, .05, 25, 70), (-.08, .05, 25, 72), (.18, .04, 6, 30), (.34, -.06, -12, -4), (.36, -.07, -13, -6), (.28, -.05, -9, 0), (.10, -.02, -3, 4)]
    A["atacar"] = [dict(pt(lambda k, s: (10 if k == 0 else 0, u if k == 0 else (c * .4 if k == 1 else -c * .35), -u * .35 if k == 0 else 0)), dx=x, dz=z, raiz=(0, c, 0), abd=(0, -c * .5, 0)) for x, z, c, u in V]
    A["morrer"] = [dict(pt(lambda k, s: (0, u, -u * 1.25)), raiz=(a, 0, 0), dz=z) for a, z, u in ((10, .02, 6), (40, .10, 14), (90, .08, 24), (140, -.04, 34), (172, -.14, 38), (180, -.16, 42), (180, -.16, 47), (180, -.16, 45))]

globals()[bicho]()
CW, CH = 256 * E, 224 * E; M = estudio(CW, CH, 128 * E, 146 * E)
if C_ in J: J[C_].scale = (CAB,) * 3
giro = bpy.data.objects.new("giro", None); bpy.context.collection.objects.link(giro); J[R_].parent = giro; giro.scale = (ESC,) * 3
if qual == "teste": A["teste"] = [A["parado"][0], A["andar"][1], A["atacar"][4], A["atacar"][7], A["morrer"][7]]
import time; t0 = time.time(); res = np.zeros((8, len(A[qual]), CH, CW, 10), np.float32)
for d in ([0, 7, 6, 2] if qual == "teste" else range(8)):
    giro.rotation_euler = (0, 0, d * math.pi / 4)
    for i, p in enumerate(A[qual]): pose(**p); res[d, i] = passes(M, os.path.join(out, f"{bicho}_{qual}.exr"))
np.savez(os.path.join(out, f"{bicho}_{qual}.npz"), a=res)
if qual == "parado": bpy.context.view_layer.material_override = None; bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, bicho + "3d.blend"))
print("PRONTO", bicho, qual, round(time.time() - t0, 1), "s")
