import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formas import *
out = os.path.abspath(sys.argv[-1]); raca = sys.argv[-2]; d = math.sqrt(.5)
COR = dict(besta=dict(goblin="couro", humano="azul", elfo="fio", anao="bronze")[raca], fogo="vermelho", veneno="bandeira")
def pe(g, mat, n=9, r=.78):
    for i in range(n): a = i * math.tau / n + g.random() * .4; q = .1 + g.random() * .1; lasca((r * math.cos(a), r * math.sin(a), q * .3), (q, q, q * .9), 101 + i % 3, mat, g, 9)
    tufos([((.8 * math.cos(a), .8 * math.sin(a), 0), (math.cos(a) * .5, math.sin(a) * .5, 1)) for a in [g.random() * 6.28 for _ in range(22)]], .2, .05, "capim", 121)
def base_(g, t):
    if raca == "goblin":
        pe(g, "rocha", 11); torno((0, 0, 0), (0, 0, .5), [(0, .78), (1, .56)], "rocha", 104, None, 9, liso=False)
        for i in range(10): a = i * math.tau / 10; poste((.52 * math.cos(a), .52 * math.sin(a), .3), (.05 + .46 * math.cos(a), .46 * math.sin(a), 1.7), .165, "madeira", 105 + i % 2, 7)
        for z in (.75, 1.38): torno((.02, 0, z), (.03, 0, z + .11), [(0, .67), (1, .65)], "ferrugem", 107, None, 14)
        for i in range(5): caixa((.05, -.56 + i * .28, 1.76), (1.46, .26, .12), "madeira", 108 + i % 2)
        for i in range(8): a = i * math.tau / 8 + .39; cone((.05 + .68 * math.cos(a), .68 * math.sin(a), 1.7), (.05 + .86 * math.cos(a), .86 * math.sin(a), 2.22 + .12 * (i % 2)), .09, "osso" if i % 2 else "madeira", 110 + i % 2, 7)
        caveira((.72, -.72, .42), .2, 112, -45); pano((.62, .08, 1.62), .42, .85, 0, COR[t], 118); pano((-.05, -.62, 1.62), .42, .85, -90, COR[t], 118); return 1.84
    if raca == "humano":
        pe(g, "rocha", 7); caixa((0, 0, .16), (1.32, 1.32, .32), "pedraesc", 104); caixa((0, 0, .85), (1.08, 1.08, 1.7), "pedra", 105); caixa((0, 0, 1.72), (1.3, 1.3, .2), "pedra", 106)
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                if i or j: caixa((i * .52, j * .52, 1.94), (.25, .25, .25), "pedra", 107)
        pano((.55, 0, 1.55), .46, 1.0, 0, COR[t], 118, "losango"); pano((0, -.55, 1.55), .46, 1.0, -90, COR[t], 118, "losango"); return 1.84
    if raca == "elfo":
        pe(g, "marmore", 6, .7); torno((0, 0, 0), (0, 0, .26), [(0, .74), (1, .62)], "marmore", 104, None, 18); torno((0, 0, .2), (0, 0, 1.7), [(0, .5), (.45, .38), (.8, .38), (1, .66)], "marmore", 105, None, 18); torno((0, 0, 1.7), (0, 0, 1.82), [(0, .76), (1, .76)], "fio", 106, None, 22)
        for i in range(8): a = i * math.tau / 8 + .39; torno((.68 * math.cos(a), .68 * math.sin(a), 1.8), (.72 * math.cos(a), .72 * math.sin(a), 2.18), [(0, .06), (.3, .09), (1, .01)], "telhaelfo", 107, None, 8)
        for q in range(30): a = q * .62; r = .47 - .1 * math.sin(min(1, q / 14) * 1.57); tufos([((r * math.cos(a), r * math.sin(a), .25 + q * .045), (math.cos(a), math.sin(a), .1))], .2, .09, "folha", 121)
        for a in (-70, -20): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); caixa((.40 * c, .40 * s, 1.0), (.05, .13, .42), "cristal" if t == "besta" else "lava" if t == "fogo" else "toxico", 119, rot=("Z", a))
        return 1.82
    pe(g, "basalto", 7); caixa((0, 0, .22), (1.46, 1.46, .44), "pedraesc", 104); caixa((0, 0, .9), (1.16, 1.16, 1.4), "basalto", 105); caixa((0, 0, .52), (1.24, 1.24, .1), "bronze", 106); caixa((0, 0, 1.66), (1.38, 1.38, .28), "basalto", 107)
    for i in (-1, 1):
        for j in (-1, 1): caixa((i * .54, j * .54, 1.92), (.32, .32, .28), "basalto", 108); caixa((i * .54, j * .54, 2.08), (.26, .26, .06), "bronze", 109)
    m = "toxico" if t == "veneno" else "lava"
    for q in (lambda l, z: (.595, l, z), lambda l, z: (l, -.595, z)):
        k = q(1, 0)[1] == 1; tt = lambda l, z: (.04, l, z) if k else (l, .04, z); caixa(q(0, 1.05), tt(.09, .7), m, 119); caixa(q(.13, 1.2), tt(.22, .08), m, 119); caixa(q(-.13, .95), tt(.22, .08), m, 119)
    return 1.82
def arma(g, t, z):
    X = dict(goblin=("madeira", "ferrugem"), humano=("madeira", "ouro"), elfo=("marmore", "fio"), anao=("pedraesc", "bronze"))[raca]; a = math.radians(-72); fx, fy = math.cos(a), math.sin(a); L = lambda f, l, h: (fx * f - fy * l, fy * f + fx * l, z + h)
    if t == "besta":
        poste(L(0, 0, 0), L(0, 0, .42), .13, X[1], 130, 8); poste(L(-.55, 0, .44), L(.62, 0, .56), .10, X[0], 131, 6); n = 9
        arco = [L(.48 - .34 * (abs(i / 4 - 1)) ** 1.7, (i / 4 - 1) * .74, .56) for i in range(n)]
        for i in range(n - 1): poste(arco[i], arco[i + 1], .062, X[1], 132, 7)
        for s in (0, n - 1): capsula(arco[s], L(-.3, 0, .56), .014, .014, "osso", 133)
        poste(L(-.35, 0, .62), L(.78, 0, .68), .035, "osso", 134, 6); cone(L(.74, 0, .68), L(1.02, 0, .70), .10, "cristal" if raca == "elfo" else "aco", 135, 6); caixa(L(-.42, 0, .5), (.2, .26, .2), X[1], 136, rot=("Z", -72))
    elif t == "fogo":
        if raca in ("goblin", "anao"):
            for s in (-1, 1): torno(L(-.05, s * .30, .22), L(-.05, s * .38, .22), [(0, .22), (1, .22)], X[0], 130, None, 12, liso=False)
            torno(L(-.5, 0, .30), L(.62, 0, .52), [(0, .10), (.04, .25), (.5, .22), (.85, .19), (.87, .27), (1, .27)], X[1], 131, None, 14); torno(L(.60, 0, .515), L(.65, 0, .525), [(0, .19), (1, .19)], "lava", 132, None, 12)
            for q in (-.28, .12): torno(L(q, 0, .345 + (q + .28) * .2), L(q + .09, 0, .363 + (q + .28) * .2), [(0, .27), (1, .27)], "aco" if raca == "anao" else "couro", 133, None, 14)
            for i in range(5): b = i * 1.256; cone(L(.62, .1 * math.cos(b), .52 + .1 * math.sin(b)), L(1.0 + .1 * (i % 2), .22 * math.cos(b), .62 + .2 * math.sin(b)), .10, "lava", 134, 6)
        else:
            torno((0, 0, z), (0, 0, z + .5), [(0, .22), (.2, .1), (.5, .12), (.7, .36), (1, .46)], X[1], 130, None, 18); torno((0, 0, z + .45), (0, 0, z + .52), [(0, .38), (1, .38)], "lava", 131, None, 16)
            for i in range(9): b = i * 2.4; r = .27 * math.sqrt(i / 9); h = .85 - r * 1.6 + .1 * (i % 2); torno((r * math.cos(b), r * math.sin(b), z + .44), (r * .7 * math.cos(b) + .05, r * .7 * math.sin(b), z + .5 + h), [(0, .09), (.3, .14), (1, .01)], "lava", 132 + i % 3, None, 7)
            if raca == "elfo":
                for i in range(6): b = i * 1.047; torno((.3 * math.cos(b), .3 * math.sin(b), z + .3), (.62 * math.cos(b), .62 * math.sin(b), z + .78), [(0, .06), (.4, .13), (1, .01)], "telhaelfo", 136, None, 7)
    else:
        if raca == "goblin":
            torno((0, 0, z), (0, 0, z + .62), [(0, .2), (.15, .38), (.5, .46), (.85, .38), (.88, .46), (1, .46)], "ferrugem", 130, None, 16); torno((0, 0, z + .55), (0, 0, z + .6), [(0, .4), (1, .4)], "toxico", 131, None, 16); poste((.1, .1, z + .5), (.35, .35, z + 1.2), .05, "osso", 132, 6); elipse((.36, .36, z + 1.22), (.09, .09, .09), "osso", 132)
        elif raca == "humano":
            torno((0, 0, z), (0, 0, z + .3), [(0, .3), (.3, .16), (1, .24)], "ouro", 130, None, 14); elipse((0, 0, z + .62), (.38, .38, .36), "toxico", 131); torno((0, 0, z + .92), (0, 0, z + 1.2), [(0, .13), (.8, .11), (.82, .16), (1, .16)], "fio", 132, None, 10); capsula((0, 0, z + 1.14), (0, 0, z + 1.26), .08, .08, "madeira", 133)
            for i in range(4): b = i * 1.571 + .785; poste((.22 * math.cos(b), .22 * math.sin(b), z + .2), (.40 * math.cos(b), .40 * math.sin(b), z + .66), .035, "ouro", 134, 6)
        elif raca == "elfo":
            torno((0, 0, z - .1), (0, 0, z + .5), [(0, .16), (1, .10)], "folha", 130, None, 8); elipse((0, 0, z + .66), (.27, .27, .30), "toxico", 131)
            for i in range(7): b = i * math.tau / 7; [torno((.16 * math.cos(b) * e, .16 * math.sin(b) * e, z + .42), (.52 * math.cos(b + o) * e, .52 * math.sin(b + o) * e, z + h), [(0, .05), (.5, .15), (1, .01)], m, p, None, 7) for e, o, h, m, p in ((1, 0, .86, "flor", 132 + i % 2), (1.1, .45, .48, "folha", 134))]
        else:
            for s in (-1, 1): torno(L(-.12, s * .24, 0), L(-.12, s * .24, .78), [(0, .2), (.1, .23), (.85, .23), (1, .12)], "bronze", 130, None, 12); torno(L(-.12, s * .24, .3), L(-.12, s * .24, .5), [(0, .238), (1, .238)], "toxico", 131, None, 12)
            poste(L(-.12, -.24, .8), L(-.12, .24, .8), .05, "aco", 132, 7); poste(L(-.1, 0, .8), L(.45, 0, .56), .07, "aco", 132, 7); torno(L(.4, 0, .58), L(.7, 0, .45), [(0, .08), (1, .2)], "bronze", 133, None, 12); torno(L(.68, 0, .458), L(.72, 0, .44), [(0, .15), (1, .15)], "toxico", 134, None, 10)
        for i in range(7 if raca != "elfo" else 0): b = g.random() * 6.28; elipse((.3 * math.cos(b) * g.random(), .3 * math.sin(b) * g.random(), z + .66 + g.random() * .34), (.05, .05, .05), "toxico", 137) if raca == "goblin" else None
for t in ("besta", "fogo", "veneno"):
    limpar(); PECAS.clear(); PELE.clear(); g = random.Random(3); arma(g, t, base_(g, t)); M = estudio(200, 280, 100, 246); f = os.path.join(out, f"t_{raca}_{t}"); np.savez_compressed(f + ".npz", a=passes(M, f + ".exr")); os.path.exists(f + ".exr") and os.remove(f + ".exr"); print("PRONTO", raca, t)
