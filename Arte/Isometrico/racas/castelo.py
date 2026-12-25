import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from formas import *
raca, est, out = sys.argv[sys.argv.index("--") + 1:]; est = int(est); out = os.path.abspath(out); limpar(); g = random.Random(7); H = 3.0; vazio = raca == "chao"
malha([(-40, -40, 0), (40, -40, 0), (40, 40, 0), (-40, 40, 0)], [(0, 1, 2, 3)], "grama", 1, liso=False)
CANTOS = ((H, -H), (H, H), (-H, -H), (-H, H))                       # 0 = canto da frente, o primeiro a cair
MAT1 = dict(goblin="madeira", humano="pedra", elfo="marmore", anao="basalto", chao="pedra")[raca]; TEL = dict(goblin="telhaverde", humano="telhaazul", elfo="telhaelfo", anao="cobre", chao="telha")[raca]
def fator(k, l):
    q = g.random()
    if est == 0: return 1
    if est == 1: return .45 + .3 * q if (k == 0 and -2.2 < l < -.95) or (k == 3 and .95 < l < 2.2) else 1
    return .12 + .42 * q
def inteiro(n): return est == 0 or (est == 1 and n)
def entulho(x, y, n, r, mat=None, t=.26):
    for _ in range(n):
        a, d, s = g.random() * 6.28, g.random() * r, t * (.6 + g.random()); lasca((x + math.cos(a) * d, y + math.sin(a) * d, s * .3), (s * .7, s * .6, s * .5), 160 + g.randrange(4), mat or MAT1, g, 9)
def tabuas(x, y, n, r, mat="madeira"):
    for _ in range(n): a, d, q = g.random() * 6.28, g.random() * r, g.random() * 6.28; X, Y = x + math.cos(a) * d, y + math.sin(a) * d; poste((X, Y, .08), (X + .7 * math.cos(q), Y + .7 * math.sin(q), .1 + g.random() * .3), .06, mat, 164, 6)
fatias = lambda n: [-2.4 + 4.8 * (i + .5) / n for i in range(n)]
# ================================================================ GOBLIN
def goblin():
    for k in range(4):
        for i, l in enumerate(fatias(22)):
            f = fator(k, l); h = (1.75 + g.random() * .5) * f; porta = abs(l) < .62
            if porta and est < 2: continue
            x, y, _ = P(k, H + g.uniform(-.05, .05), l); estaca(x, y, h, .125, 101 + i % 2, g)
        for i, l in enumerate(fatias(11)):
            if abs(l) > .8 or est == 2: q = .2 + g.random() * .14; lasca(P(k, H + .16, l + g.uniform(-.1, .1), q * .4), (q, q, q), 103 + i % 2, "rocha", g)
        if est < 2:
            for z in (.62, 1.3):
                for s in (-1, 1):
                    if est == 1 and ((k == 0 and s < 0) or (k == 3 and s > 0)): continue
                    caixa(P(k, H + .13, s * 1.55, z), T(k, .06, 1.75, .13), "ferrugem", 105)
            for s in (-1, 1): poste(P(k, H + .1, s * .72), P(k, H + .1, s * .72, 2.3), .17, "madeira", 106); cone(P(k, H + .1, s * .72, 2.25), P(k, H + .16, s * .66, 2.95), .15, "osso", 107)
            caixa(P(k, H + .02, 0, .8), T(k, .14, 1.25, 1.6), "porta", 108)
            for z in (.35, 1.15): caixa(P(k, H + .12, 0, z), T(k, .05, 1.25, .11), "ferrugem", 109)
            poste(P(k, H + .12, -.9, 1.85), P(k, H + .12, .9, 1.92), .10, "madeira", 110)
            caveira(P(k, H + .28, 0, 2.05), .30, 111, k * 90)
            for s in (-1, 1):
                if not (est == 1 and ((k == 0 and s < 0) or (k == 3 and s > 0))): pano(P(k, H + .17, s * 1.6, 1.72), .52, 1.15, k * 90, "vermelho", 117, None)
                cone(P(k, H + .1, s * 2.0, .5), P(k, H + .75, s * 2.05, .95), .10, "madeira", 120, 7)
        if est: tabuas(*P(k, H + .7, .6)[:2], 3 if est == 1 else 9, 1.4)
    for n, (x, y) in enumerate(CANTOS):
        if inteiro(n):
            torno((x, y, 0), (x, y, .8), [(0, .88), (1, .66)], "rocha", 126, None, 8, liso=False); t = (g.uniform(-.1, .1), g.uniform(-.1, .1))
            for i in range(9): a = i * math.tau / 9; poste((x + .62 * math.cos(a), y + .62 * math.sin(a), .5), (x + t[0] + .52 * math.cos(a), y + t[1] + .52 * math.sin(a), 2.7), .19, "madeira", 127 + i % 2, 7)
            for z in (1.2, 2.1): torno((x + t[0] * z / 3, y + t[1] * z / 3, z), (x + t[0] * z / 3, y + t[1] * z / 3, z + .13), [(0, .76), (1, .74)], "ferrugem", 129, None, 14)
            x, y = x + t[0], y + t[1]
            for i in range(5): caixa((x, y - .6 + i * .3, 2.78), (1.62, .28, .13), "madeira", 130 + i % 2)
            for i in range(8): a = i * math.tau / 8 + .39; cone((x + .74 * math.cos(a), y + .74 * math.sin(a), 2.7), (x + .95 * math.cos(a), y + .95 * math.sin(a), 3.45 + .12 * (i % 2)), .11, "osso" if i % 2 else "madeira", 132 + i % 2, 7)
            torno((x, y, 2.8), (x, y, 3.3), [(0, .14), (.5, .2), (1, .34)], "ferrugem", 134, None, 10)
            pano((x + .66, y, 2.55), .5, 1.05, 0, "vermelho", 135); pano((x, y - .66, 2.55), .5, 1.05, -90, "vermelho", 135)
        else: torno((x, y, 0), (x, y, .7), [(0, .88), (1, .7)], "rocha", 126, None, 8, liso=False); [estaca(x + .55 * math.cos(i), y + .55 * math.sin(i), .6 + g.random() * .9, .15, 127 + i % 2, g) for i in range(6)]; tabuas(x + .4, y - .4, 7, 1.2); entulho(x + .5, y - .5, 8, 1.2, "rocha")
    torno((0, 0, 0), (0, 0, 1.5), [(0, 1.85), (.5, 1.55), (1, 1.45)], "rocha", 136, None, 11, liso=False)
    if est == 2:
        for i in range(12): a = i * .52; estaca(1.2 * math.cos(a), 1.2 * math.sin(a), 1.5 + g.random() * 1.1, .2, 137 + i % 2, g)
        tabuas(0, 0, 16, 2.2); entulho(0, 0, 16, 2.3, "rocha"); entulho(.4, -.4, 14, 2.1, "telhaverde", .3); caveira((1.5, -1.5, .45), .6, 111, -60); return
    def torre(x, y, r, z0, z1, topo, p, dx, dy, teto=True):
        for i in range(12): a = i * math.tau / 12; poste((x + r * math.cos(a), y + r * math.sin(a), z0), (x + dx * .4 + r * .92 * math.cos(a), y + dy * .4 + r * .92 * math.sin(a), z1), r * .30, "madeira", p + i % 2, 7)
        for z in (z0 + (z1 - z0) * .3, z1 - .1): torno((x + dx * .2, y + dy * .2, z), (x + dx * .2, y + dy * .2, z + .13), [(0, r * 1.3), (1, r * 1.28)], "ferrugem", p + 2, None, 16)
        if teto: telhado((x + dx * .4, y + dy * .4, z1 - .05), (x + dx, y + dy, topo), r * 1.62, "telhaverde", p + 3, 14, 7, 1.15, .07); cone((x + dx, y + dy, topo - .15), (x + dx * 1.15, y + dy * 1.15, topo + .5), .07, "osso", p + 4, 6)
        else: [cone((x + r * math.cos(i), y + r * math.sin(i), z1 - .2), (x + r * math.cos(i), y + r * math.sin(i), z1 + .3 + .3 * g.random()), .13, "madeira", p, 6) for i in range(6)]
    torre(-.25, .25, .84, 1.3, 4.0, 6.5, 140, .30, .10); torre(1.15, .75, .46, 1.0, 2.75, 4.5, 146, .12, .10); torre(-.75, -1.15, .46, 1.0, 2.75, 4.5, 152, -.12, -.10, est == 0)
    caveira((.86, -.86, 3.12), .70, 111, -45); d = math.sqrt(.5)
    caixa((1.22 * d, -1.22 * d, .95), (.9, 1.0, 1.7), "porta", 158, rot=("Z", -45)); torno((1.0, -1.0, 1.75), (1.45, -1.45, 1.55), [(0, .1), (1, .1)], "madeira", 159, None, 6)
    malha([(1.75, -.75, 1.72), (.75, -1.75, 1.72), (.45, -1.3, 2.1), (1.3, -.45, 2.1)], [(0, 1, 2, 3)], "vermelho", 165, None, False)
    for s in (-1, 1): X, Y = 1.45 + s * .55, -1.45 + s * .55; poste((X, Y, 0), (X, Y, 1.25), .10, "madeira", 166, 7); torno((X, Y, 1.2), (X, Y, 1.45), [(0, .1), (1, .24)], "ferrugem", 167, None, 9)
# ================================================================ HUMANO
def humano():
    hm = 1.9
    for k in range(4):
        for i, l in enumerate(fatias(8)):
            f = fator(k, l); h = hm * f; caixa(P(k, H, l, h / 2), T(k, .5, .602, h), "pedra", 101)
            if f == 1: caixa(P(k, H + .12, l, hm + .15), T(k, .24, .34, .32), "pedra", 102)
        if est < 2:
            caixa(P(k, H + .14, 0, hm + .05), T(k, .42, 5.0, .10), "pedraesc", 103) if est == 0 or k in (1, 2) else None
            for s in (-1, 1): torno(P(k, H + .16, s * .86), P(k, H + .16, s * .86, 2.35), [(0, .36), (.06, .31), (1, .30)], "pedra", 104, None, 14); telhado(P(k, H + .16, s * .86, 2.3), P(k, H + .16, s * .86, 3.15), .38, "telhaazul", 105, 14, 4, 1.1, .05); elipse(P(k, H + .16, s * .86, 3.18), (.06, .06, .08), "ouro", 106)
            caixa(P(k, H + .1, 0, 1.05), T(k, .5, 1.3, 2.1), "pedra", 107); caixa(P(k, H + .36, 0, .68), T(k, .06, .92, 1.36), "porta", 108); elipse(P(k, H + .36, 0, 1.36), T(k, .035, .46, .30), "porta", 108)
            for l in (-.28, 0, .28): caixa(P(k, H + .41, l, .7), T(k, .04, .05, 1.4), "ouro", 109)
            malha([P(k, H + .42, -.24, 2.28), P(k, H + .42, .24, 2.28), P(k, H + .42, .24, 1.98), P(k, H + .42, 0, 1.72), P(k, H + .42, -.24, 1.98)], [(0, 1, 2, 3, 4)], "azul", 110, None, False); elipse(P(k, H + .43, 0, 2.06), (.09, .09, .10), "ouro", 111)
            for s in (-1, 1):
                if not (est == 1 and ((k == 0 and s < 0) or (k == 3 and s > 0))): pano(P(k, H + .26, s * 1.72, 1.68), .5, 1.2, k * 90, "azul", 112, "losango")
        entulho(*P(k, H + .6, .9)[:2], 0 if est == 0 else 5 if est == 1 else 14, 1.5)
    for n, (x, y) in enumerate(CANTOS):
        ok = inteiro(n); a = 2.9 if ok else 1.5 if est == 1 else .6 + g.random() * .8
        caixa((x, y, .2), (1.42, 1.42, .4), "pedraesc", 116); caixa((x, y, a / 2), (1.18, 1.18, a), "pedra", 117)
        if ok:
            caixa((x, y, a + .08), (1.46, 1.46, .26), "pedra", 118)
            for i in (-1, 0, 1):
                for j in (-1, 0, 1):
                    if i or j: caixa((x + i * .58, y + j * .58, a + .36), (.29, .29, .32), "pedra", 119)
            torno((x, y, a + .1), (x, y, a + .62), [(0, .13), (.6, .18), (1, .32)], "ouro", 120, None, 12)
            pano((x + .6, y, 2.6), .56, 1.35, 0, "azul", 126, "losango"); pano((x, y - .6, 2.6), .56, 1.35, -90, "azul", 126, "losango")
        else:
            for i in range(5): caixa((x + g.uniform(-.4, .4), y + g.uniform(-.4, .4), a + .1), (.4, .4, .3 + g.random() * .5), "pedra", 119)
            entulho(x + .5, y - .5, 14, 1.4)
    caixa((0, 0, .05), (5.4, 5.4, .1), "terra", 129); b = 1.28
    if est == 2:
        caixa((0, 0, .5), (2.6, 2.6, 1.0), "pedra", 130)
        for i in range(12): caixa((b * math.cos(i * .53), b * math.sin(i * .53), 1.0 + g.random() * .4), (.5, .5, .6 + g.random() * .9), "pedra", 131, rot=("Z", i * 9))
        entulho(0, 0, 34, 2.3); entulho(.4, -.4, 16, 2.1, "telhaazul", .32); tabuas(0, 0, 8, 2.2); return
    caixa((0, 0, 1.4), (2.6, 2.6, 2.8), "pedra", 130); caixa((0, 0, 2.86), (2.86, 2.86, .2), "pedraesc", 131)
    for i in range(6):
        for k in range(4): caixa(P(k, 1.32, -1.2 + i * .48, 3.1), T(k, .2, .28, .3), "pedra", 132)
    torno((0, 0, 2.8), (0, 0, 4.7), [(0, .92), (1, .88)], "pedra", 133, None, 24); torno((0, 0, 4.6), (0, 0, 4.85), [(0, .92), (.4, 1.05), (1, 1.05)], "pedraesc", 134, None, 24); telhado((0, 0, 4.8), (0, 0, 7.2), 1.08, "telhaazul", 135, 24, 9, 1.25); elipse((0, 0, 7.22), (.10, .10, .12), "ouro", 136)
    poste((0, 0, 7.2), (0, 0, 8.0), .035, "ouro", 137, 6); caixa((.24, .24, 7.78), (.62, .03, .34), "azul", 138, rot=("Z", 45))
    for i, (x, y) in enumerate(((b, -b), (b, b), (-b, -b), (-b, b))):
        q = est == 1 and i == 0; h = 2.3 if q else 3.55; torno((x, y, 0), (x, y, h), [(0, .5), (.05, .44), (1, .43)], "pedra", 140 + i, None, 18)
        if q: [caixa((x + .3 * math.cos(j), y + .3 * math.sin(j), h), (.25, .25, .3 + .3 * g.random()), "pedra", 145) for j in range(5)]; continue
        torno((x, y, h - .1), (x, y, h + .1), [(0, .45), (.4, .54), (1, .54)], "pedraesc", 145, None, 18); telhado((x, y, h + .06), (x, y, h + 1.5), .55, "telhaazul", 146 + i, 18, 6, 1.2, .05); elipse((x, y, h + 1.52), (.07, .07, .09), "ouro", 136)
        d = .44 * math.sqrt(.5); caixa((x + d, y - d, 2.7), (.06, .17, .42), "janela", 150, rot=("Z", -45))
    for k in (0, 3):
        for l in (-.42, .42): caixa(P(k, 1.31, l, 2.1), T(k, .04, .2, .46), "janela", 151); caixa(P(k, 1.32, l, 1.85), T(k, .1, .32, .07), "pedraesc", 152)
        pano(P(k, 1.32, 0, 2.55), .44, 1.3, k * 90, "azul", 153, "losango")
    for a in (-80, -45, -10): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); caixa((.9 * c, .9 * s, 4.0), (.06, .2, .5), "janela", 156, rot=("Z", a))
# ================================================================ ELFO
def elfo():
    hm = 1.45
    for k in range(4):
        for i, l in enumerate(fatias(8)):
            f = fator(k, l); h = hm * f; caixa(P(k, H, l, h / 2), T(k, .34, .602, h), "marmore", 101)
            if f == 1 and abs(l) > .7: torno(P(k, H, l, hm), P(k, H, l, hm + .55), [(0, .10), (.3, .17), (1, .01)], "telhaelfo", 102, None, 8)
        if est < 2:
            for s in (-1, 1):
                if est == 1 and ((k == 0 and s < 0) or (k == 3 and s > 0)): continue
                caixa(P(k, H, s * 1.6, hm), T(k, .46, 1.7, .09), "fio", 103)
                for l in (1.25, 1.95): caixa(P(k, H + .18, s * l, .72), T(k, .03, .22, .62), "cristal", 104); elipse(P(k, H + .18, s * l, 1.03), T(k, .02, .11, .16), "cristal", 104)
            for s in (-1, 1): torno(P(k, H + .05, s * .68), P(k, H + .05, s * .68, 2.5), [(0, .26), (.06, .19), (.9, .15), (1, .22)], "marmore", 105, None, 12); torno(P(k, H + .05, s * .68, 2.45), P(k, H + .05, s * .68, 3.5), [(0, .2), (.25, .3), (.6, .16), (1, .01)], "telhaelfo", 106, None, 12)
            n = 9
            for j in range(n): a0, a1 = math.pi * j / n, math.pi * (j + 1) / n; q = lambda a: P(k, H + .05, .66 * math.cos(a), 1.75 + .62 * math.sin(a) ** .8); poste(q(a0), q(a1), .10, "fio", 107, 8)
            caixa(P(k, H, 0, .9), T(k, .10, 1.1, 1.8), "porta", 108); elipse(P(k, H + .02, 0, 1.78), T(k, .05, .52, .42), "porta", 108); caixa(P(k, H + .07, 0, 1.0), T(k, .03, .05, 2.0), "fio", 109); cristal(P(k, H + .12, 0, 2.15), .5, .13, 110)
        Q = [(P(k, H + .19, l, z), (P(k, 1, 0)[0], P(k, 1, 0)[1], -.6)) for l, z in ((g.choice((-1, 1)) * g.uniform(.95, 2.4), g.random() ** 1.6 * 1.3) for _ in range(60 if est < 2 else 20))]; tufos(Q, .2, .085, "folha", 121)
        entulho(*P(k, H + .6, .9)[:2], 0 if est == 0 else 5 if est == 1 else 13, 1.5)
    for n, (x, y) in enumerate(CANTOS):
        torno((x, y, 0), (x, y, .3), [(0, .72), (1, .6)], "marmore", 126, None, 16)
        if inteiro(n):
            torno((x, y, .2), (x, y, 3.2), [(0, .46), (.5, .36), (.88, .36), (1, .58)], "marmore", 127, None, 16); torno((x, y, 3.2), (x, y, 3.32), [(0, .66), (1, .66)], "fio", 128, None, 18)
            for i in range(6): a = i * math.tau / 6; poste((x + .42 * math.cos(a), y + .42 * math.sin(a), 3.3), (x + .42 * math.cos(a), y + .42 * math.sin(a), 3.95), .05, "marmore", 129, 6)
            cristal((x, y, 3.32), .6, .2, 130); torno((x, y, 3.92), (x, y, 5.5), [(0, .5), (.1, .62), (.3, .5), (.6, .2), (1, .012)], "telhaelfo", 131, None, 18)
            for q in range(26): a = q * .75; tufos([((x + .43 * math.cos(a), y + .43 * math.sin(a), .2 + q * .09), (math.cos(a), math.sin(a), .1))], .24, .10, "folha", 121)
            for a, k in ((0, 0), (-90, 3)): pano((x + (.4 if k == 0 else 0), y - (.4 if k else 0), 2.75), .36, 1.2, a, "bandeira", 132, None)
        else: torno((x, y, .2), (x, y, 1.1), [(0, .46), (1, .4)], "marmore", 127, None, 16); [caixa((x + .25 * math.cos(i * 1.3), y + .25 * math.sin(i * 1.3), 1.15), (.25, .25, .5 * g.random() + .2), "marmore", 129) for i in range(5)]; entulho(x + .4, y - .4, 13, 1.3); entulho(x + .5, y - .5, 4, 1.2, "telhaelfo", .3)
    malha([(1.0 * r_ * math.cos(a), r_ * math.sin(a), .06) for r_ in (2.35,) for a in [i * math.tau / 24 for i in range(24)]], [tuple(range(24))], "capim", 135, None, False)
    for k in range(9): a = k * .698 + .2; torno((.55 * math.cos(a), .55 * math.sin(a), 1.0), (1.75 * math.cos(a), 1.75 * math.sin(a), -.05), [(0, .36), (.5, .2), (1, .04)], "tronco", 136, None, 8)
    if est == 2:
        torno((0, 0, 0), (.15, 0, 1.7), [(0, 1.05), (.5, .82), (1, .74)], "tronco", 137, None, 14); [cone((.15 + .6 * math.cos(i), .6 * math.sin(i), 1.4), (.2 + .75 * math.cos(i), .75 * math.sin(i), 2.0 + g.random() * .8), .2, "tronco", 138, 6) for i in range(7)]
        torno((.2, -1.2, .45), (2.2, -1.6, .35), [(0, .42), (1, .28)], "tronco", 139, None, 10); [folhas((a, b, .35), .5, 40, .28, 140 + i, g) for i, (a, b) in enumerate(((1.9, -.9), (-1.5, -1.4), (1.3, 1.5)))]; entulho(0, 0, 18, 2.3); entulho(.3, -.6, 8, 2.1, "telhaelfo", .3); return
    torno((0, 0, 0), (0, 0, 3.4), [(0, 1.05), (.2, .82), (.6, .62), (1, .66)], "tronco", 137, None, 16)
    for z, r in ((1.75, 1.18), (3.0, 1.02)):
        torno((0, 0, z), (0, 0, z + .14), [(0, r * .9), (.4, r), (1, r)], "marmore", 141, None, 26)
        for i in range(16): a = i * math.tau / 16; poste((r * .93 * math.cos(a), r * .93 * math.sin(a), z + .1), (r * .93 * math.cos(a), r * .93 * math.sin(a), z + .4), .035, "fio", 142, 6)
        torno((0, 0, z + .38), (0, 0, z + .44), [(0, r * .96), (1, r * .96)], "fio", 143, None, 26, liso=False) if False else None
    for a in (-78, -45, -12):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        for z, r in ((2.28, .69), (3.5, .64)):
            if z < 3 or a == -45: caixa((r * c, r * s, z), (.10, .24, .42), "janela", 144, rot=("Z", a)); elipse((r * c, r * s, z + .22), (.09, .12, .14), "janela", 144)
    d = math.sqrt(.5); caixa((.92 * d, -.92 * d, .62), (.2, .62, 1.15), "porta", 145, rot=("Z", -45)); elipse((.9 * d, -.9 * d, 1.2), (.3, .3, .3), "porta", 145)
    for k in range(6): a = k * 1.047 + .3; torno((.3 * math.cos(a), .3 * math.sin(a), 3.2), (1.35 * math.cos(a), 1.35 * math.sin(a), 4.5), [(0, .3), (1, .12)], "tronco", 146, None, 8)
    if est == 0: C = [(0, 0, 6.0, 1.15)] + [(1.28 * math.cos(k * 1.047 + .3), 1.28 * math.sin(k * 1.047 + .3), 4.95 + .3 * (k % 2), .86) for k in range(6)]
    else: C = [(-.2, .2, 5.7, .95)] + [(1.25 * math.cos(k * 1.047 + .3), 1.25 * math.sin(k * 1.047 + .3), 4.9, .7) for k in (1, 2, 3)]
    for i, (x, y, z, r) in enumerate(C): folhas((x, y, z), r, 95, .32, 150 + i, g); cristal((x * 1.05, y * 1.05, z - r - .32), .45, .10, 158)
    for x, y, h in ((1.5, .75, 2.9), (-.75, -1.5, 2.9)):
        torno((x, y, 0), (x, y, h), [(0, .42), (.5, .31), (.9, .31), (1, .44)], "marmore", 160, None, 16); torno((x, y, h), (x, y, h + 1.35), [(0, .42), (.1, .52), (.35, .4), (.65, .15), (1, .01)], "telhaelfo", 161, None, 16); c = .32 * d; caixa((x + c, y - c, h - .75), (.05, .16, .46), "cristal", 162, rot=("Z", -45))
# ================================================================ ANAO
def anao():
    hm = 1.75
    for k in range(4):
        for i, l in enumerate(fatias(6)):
            f = fator(k, l); h = hm * f; caixa(P(k, H, l, h / 2), T(k, .72, .802, h), "basalto", 101); caixa(P(k, H + .26, l, .28 * min(1, f * 2)), T(k, .5, .802, .56 * min(1, f * 2)), "pedraesc", 102)
            if f == 1: caixa(P(k, H + .14, l, hm + .18), T(k, .5, .46, .38), "basalto", 103); caixa(P(k, H + .14, l, hm + .40), T(k, .42, .36, .08), "bronze", 104)
        if est < 2:
            for s in (-1, 1):
                if not (est == 1 and ((k == 0 and s < 0) or (k == 3 and s > 0))):
                    caixa(P(k, H + .37, s * 1.62, 1.42), T(k, .06, 1.45, .13), "bronze", 105)
                    for j, l in enumerate((1.15, 1.62, 2.09)): caixa(P(k, H + .37, s * l, .98), T(k, .03, .07, .42), "lava", 106); caixa(P(k, H + .37, s * l + (.09 if j % 2 else -.09), 1.06), T(k, .03, .16, .07), "lava", 106)
            for s in (-1, 1): caixa(P(k, H + .25, s * .86, 1.15), T(k, .72, .46, 2.3), "basalto", 107); caixa(P(k, H + .25, s * .86, 2.36), T(k, .84, .58, .16), "bronze", 108)
            caixa(P(k, H + .2, 0, 2.05), T(k, .7, 1.4, .56), "basalto", 109); torno(P(k, H + .1, 0, .82), P(k, H + .46, 0, .82), [(0, .74), (1, .72)], "bronze", 110, None, 20, liso=False); torno(P(k, H + .4, 0, .82), P(k, H + .52, 0, .82), [(0, .56), (1, .54)], "aco", 111, None, 20, liso=False)
            for j in range(4): a = j * math.pi / 4; q = lambda s: P(k, H + .54, s * .5 * math.cos(a), .82 + s * .5 * math.sin(a)); poste(q(-1), q(1), .05, "pedraesc", 112, 6)
            elipse(P(k, H + .55, 0, .82), (.13, .13, .13), "lava", 113); caixa(P(k, H + .57, 0, 2.1), T(k, .05, .66, .26), "bronze", 114); caixa(P(k, H + .57, 0, 1.92), T(k, .05, .10, .5), "bronze", 114)
        entulho(*P(k, H + .7, .9)[:2], 0 if est == 0 else 5 if est == 1 else 13, 1.5, None, .32)
    for n, (x, y) in enumerate(CANTOS):
        caixa((x, y, .3), (1.66, 1.66, .6), "pedraesc", 116)
        if inteiro(n):
            caixa((x, y, 1.25), (1.36, 1.36, 2.5), "basalto", 117); caixa((x, y, 2.1), (1.44, 1.44, .14), "bronze", 118); caixa((x, y, 2.62), (1.62, 1.62, .34), "basalto", 119)
            for i in (-1, 1):
                for j in (-1, 1): caixa((x + i * .6, y + j * .6, 2.98), (.42, .42, .44), "basalto", 120); caixa((x + i * .6, y + j * .6, 3.22), (.34, .34, .08), "bronze", 126)
            torno((x, y, 2.75), (x, y, 3.2), [(0, .3), (.5, .34), (1, .46)], "bronze", 127, None, 8, liso=False); torno((x, y, 3.1), (x, y, 3.22), [(0, .36), (1, .36)], "lava", 128, None, 8, liso=False)
            for a, k in ((0, 0), (-90, 3)):
                q = lambda l, z: (x + (.70 if k == 0 else l), y + (l if k == 0 else -.70), z); caixa(q(0, 1.25), T(k, .04, .10, .95), "lava", 129); caixa(q(.15, 1.45), T(k, .04, .26, .09), "lava", 129); caixa(q(-.15, 1.1), T(k, .04, .26, .09), "lava", 129)
        else: caixa((x, y, .7), (1.36, 1.36, 1.4 if est == 1 else 1.0), "basalto", 117); [caixa((x + g.uniform(-.4, .4), y + g.uniform(-.4, .4), 1.2), (.5, .5, .4 + g.random() * .6), "basalto", 120) for _ in range(4)]; entulho(x + .5, y - .5, 12, 1.4, None, .34); entulho(x + .5, y - .5, 3, 1.3, "bronze", .3)
    caixa((0, 0, .06), (5.2, 5.2, .12), "pedraesc", 130)
    N = [(3.5, 0, 1.25), (2.75, 1.15, 2.45), (2.0, 2.35, 3.75)]
    if est == 2:
        caixa((0, 0, .5), (3.4, 3.4, 1.0), "basalto", 131); caixa((-.4, .4, 1.3), (1.9, 1.9, 1.1), "basalto", 132); torno((-.3, .3, 1.6), (-.3, .3, 2.5), [(0, .62), (1, .56)], "basalto", 137, None, 8, liso=False); torno((-.3, .3, 2.42), (-.3, .3, 2.52), [(0, .42), (1, .42)], "lava", 138, None, 8)
        entulho(0, 0, 30, 2.3, None, .38); entulho(.5, -.5, 9, 2.1, "bronze", .34); malha([(1.75 + .35 * math.cos(i * .8) * (1 + .3 * (i % 2)), -1.9 + .6 * math.sin(i * .8), .14) for i in range(8)], [tuple(range(8))], "lava", 139, None, False); return
    for i, (w, z0, z1) in enumerate(N):
        caixa((0, 0, (z0 + z1) / 2), (w, w, z1 - z0), "basalto", 131 + i); caixa((0, 0, z1), (w + .16, w + .16, .13), "bronze", 134)
        for k in range(4):
            for s in (-1, 1): caixa(P(k, w / 2 - .12, s * (w / 2 - .12), z1 + .2), (.34, .34, .34), "basalto", 135)
        for k in (0, 3):
            for l in ((-.95, .95) if i == 0 else (-.62, 0, .62) if i == 1 else (-.45, .45)): caixa(P(k, w / 2 + .01, l, (z0 + z1) / 2 + .1), T(k, .05, .2, .5), "janela", 136); caixa(P(k, w / 2 + .02, l, (z0 + z1) / 2 + .39), T(k, .1, .34, .09), "bronze", 134)
    for k in (0, 3): caixa(P(k, 1.8, 0, .55), T(k, .16, .8, 1.1), "porta", 140); caixa(P(k, 1.86, 0, 1.12), T(k, .16, 1.0, .14), "bronze", 134); pano(P(k, 1.02, 0, 3.62), .55, 1.0, k * 90, "vermelho", 141, "bronze")
    torno((0, 0, 3.7), (0, 0, 5.3), [(0, .86), (.12, .7), (.8, .6), (.82, .76), (1, .76)], "basalto", 137, None, 8, liso=False); torno((0, 0, 4.35), (0, 0, 4.5), [(0, .72), (1, .71)], "bronze", 143, None, 8, liso=False); torno((0, 0, 5.2), (0, 0, 5.34), [(0, .56), (1, .56)], "lava", 138, None, 8, liso=False)
    for a in (-90, -45, 0): c, s = math.cos(math.radians(a)), math.sin(math.radians(a)); caixa((.68 * c, .68 * s, 4.75), (.08, .16, .4), "lava", 144, rot=("Z", a))
    for i, (x, y) in enumerate(((1.35, .95), (-.95, -1.35))):
        if est == 1 and i: continue
        torno((x, y, 1.2), (x, y, 3.3), [(0, .36), (.85, .28), (.87, .38), (1, .38)], "pedraesc", 145 + i, None, 8, liso=False); torno((x, y, 3.24), (x, y, 3.33), [(0, .28), (1, .28)], "lava", 148, None, 8, liso=False)
if not vazio: globals()[raca]()
M = estudio(*((1300 * E, 580 * E, 650 * E, 310 * E) if os.environ.get('LARGO') else (960 * E, 540 * E, 480 * E, 290 * E))); np.savez_compressed(os.path.join(out, f"{raca}{est}.npz"), a=passes(M, os.path.join(out, f"{raca}{est}.exr"))); os.remove(os.path.join(out, f"{raca}{est}.exr")); print("PRONTO", raca, est)
