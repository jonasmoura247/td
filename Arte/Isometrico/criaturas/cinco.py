# ---- os cinco monstros em alta: modelos proprios, pose de combate, paletas por criatura
import pintar as _p
_h = lambda s: [tuple(int(c[i:i + 2], 16) for i in (0, 2, 4)) for c in s.split()]
for _k, _v in {"lobo": "0b0b14 191b29 2b2e40 42475b 62687c 8f96a8", "lobo2": "171620 2d2d3b 4a4c5d 6d7082 989cac c8cbd6", "malha": "121119 262631 40414d 5f6068 87868a bdb8b0", "couro": "150c14 29171c 422621 5e3828 7c4f32 a57646", "tronco": "150d14 2b1a1c 48291f 6c4129 916038 b8874f",
  "ferrugem": "150d13 2d1d1d 4a3128 6b4c36 8f6f4f bea277", "aco": "14141d 2c2e3c 505566 7f8798 b4bcc6 eef2f2", "osso": "2b1c22 5a4236 8e7252 bfa577 e2d0a0 f8f0d2", "creme": "4a3a3c 9a8a70 d4c49c f2e8c8 fffaec", "madeira": "1c1016 3c2218 633a20 8d5a2c b58044 d8aa68",
  "zumbi": "101a1c 23372f 3d5a40 5f7f52 8aa56c bccb95", "areia": "20171a 43322a 6b533a 927650 b59a6e d4c096", "cinza": "12141e 242a3a 3c4658 5a6678 7f8b98 a8b0b4", "rato": "17151e 302d38 504c57 777278 a29c9c d0c8c2", "carne": "2c0f1a 5a1f2a 8f3a3c c0655a e29a84 f6c8b0",
  "vermelho": "1e0a18 451426 741f2c a43530 cc5a3c e8925c", "verde": "0e1a1c 1b352c 2f553a 4d7846 7a9c56 acbf78", "quitina": "0b0e12 171f1c 263222 3b4a28 586634 868e4e", "quitina2": "120b12 221519 372320 50332a 6d4a36 96704e", "verdeluz": "1c9a3c 48e04c b8ff88", "olho": "a01020 f02c20 ff9048"}.items(): _p.RAMPA[_k] = _h(_v)
_tira = tira
def tira(Y, zi=1.40, zf=.95, lado=1, disco=True, p=684):
    _tira(Y, zi, zf, lado, False, p); z = (zi + zf) / 2 + .02
    if disco: torno((.37, 0, z), (.425, 0, z), [(0, .095), (.7, .095), (1, .080)], "malha", p + 1, T_, 12, liso=False); torno((.42, 0, z), (.455, 0, z), [(0, .055), (1, .040)], "aco", p + 2, T_, 10)
def tudo(menos=()): tirar(lambda m, p, j: p not in menos)
def pelagem(c, rr, n, comp, larg, mat, parte, pai, flui=(-1, 0, -.35), corta=None, z0=-1.0, solta=.35):
    """mechas curtas sobre um volume, deitadas na direcao do pelo"""
    P = [[], []]; F_ = Vector(flui).normalized()
    for k in range(n):
        z = 1 - (1 - z0) * (k + .5) / n; a = k * 2.39996; q = math.sqrt(max(0, 1 - z * z)); d = Vector((q * math.cos(a), q * math.sin(a), z))
        if corta and corta(d): continue
        t = F_ - d * F_.dot(d); P[k % 2].append((Vector(c) + Vector((d.x * rr[0], d.y * rr[1], d.z * rr[2])), t + d * solta + Vector((g_.uniform(-.2, .2), g_.uniform(-.2, .2), g_.uniform(-.15, .15)))))
    for i, p in enumerate(P):
        if p: tufos(p, comp * (1 - .15 * i), larg, mat, parte + i, pai)
def casca(x0, x1, zc, ry, rz, a0, a1, mat, parte, pai, esp=.03, inc=0, n=18):
    """placa curva em volta do tronco (eixo x)"""
    vs = []
    for i in range(n + 1):
        a = r(a0 + (a1 - a0) * i / n)
        for x, k in ((x0, 0), (x0 + .02, esp), (x1 - .02, esp), (x1, 0)): vs.append((x + inc * math.cos(a), (ry + k) * math.sin(a), zc + (rz + k) * math.cos(a)))
    malha(vs, [(i * 4 + k, i * 4 + k + 1, i * 4 + k + 5, i * 4 + k + 4) for i in range(n) for k in range(3)] + [(i * 4, i * 4 + 4, i * 4 + 7, i * 4 + 3) for i in range(n)], mat, parte, pai, False)
    return lambda x, g, e=0: Vector((x + inc * math.cos(r(g)), (ry + esp + e) * math.sin(r(g)), zc + (rz + esp + e) * math.cos(r(g))))
def rebites(P, pai, parte, q=.017, mat="aco"): [elipse(p, (q, q, q), mat, parte, pai, None, 8, 6) for p in P]
def dente(p, d, g, pai, parte=20): p = Vector(p); d = Vector(d); torno(p, p + d, [(0, g), (.45, g * .85), (1, g * .1)], "creme", parte, pai, 7)
def olhar(s, x, y, z, cor, g=.05, a=.034, sob=None, p=206): elipse((x - .015, s * y, z), (.03, g * 1.45, a * 1.6), "boca", p, C_); elipse((x + .008, s * y, z), (.024, g, a), cor, 204, C_); elipse((x + .03, s * (y - .014), z + .010), (.010, .012, .011), "fio", 203, C_); sob and caixa((x + .012, s * y, z + a * 1.75), (.07, g * 3.0, .036), sob, 205, C_, ("X", s * 24))

def lobo():
    global ESC, CAB, GIRO, POSE; lobo0(); tudo(); L, B = "lobo", "lobo2"; ESC = 1.36; CAB = 1.34; GIRO = 24
    elipse((.30, 0, .80), (.33, .29, .32), L, 1, T_); elipse((-.08, 0, .80), (.40, .235, .25), L, 2, R_); elipse((-.42, 0, .79), (.27, .25, .27), L, 3, R_); elipse((.52, 0, .97), (.22, .23, .25), L, 4, T_)
    for s in (1, -1): elipse((.32, s * .21, .80), (.19, .13, .26), L, 5, T_); elipse((-.44, s * .18, .70), (.21, .13, .25), L, 6, R_)
    # cabeca
    elipse((.66, 0, 1.09), (.19, .195, .165), L, 10, C_); torno((.74, 0, 1.065), (1.05, 0, 1.0), [(0, .135), (.25, .118), (.8, .088), (1, .055)], L, 11, C_, 12, (.86, 1.0)); elipse((1.05, 0, 1.03), (.042, .058, .042), "boca", 13, C_)
    for s in (1, -1): elipse((.94, s * .055, .985), (.12, .052, .048), B, 12, C_); elipse((.66, s * .135, 1.02), (.12, .080, .10), L, 14, C_)
    torno((.70, 0, .95), (.98, 0, .925), [(0, .115), (.6, .082), (1, .045)], B, 15, "queixo", 10, (.55, 1)); elipse((.84, 0, .972), (.15, .062, .018), "carne", 16, "queixo"); elipse((.80, 0, .985), (.19, .085, .035), "boca", 17, C_)
    for s in (1, -1):
        olhar(s, .815, .115, 1.125, "olho", .044, .028, B); dente((1.00, s * .055, .965), (.012, s * .01, -.150), .028, C_); dente((.965, s * .055, .955), (.012, -s * .010, .110), .022, "queixo")
        for k in range(4): dente((.94 - k * .048, s * (.066 + k * .006), .965), (0, 0, -.080), .019, C_); dente((.91 - k * .05, s * (.060 + k * .008), .958), (0, 0, .045), .012, "queixo")
        torno((.58, s * .115, 1.17), (.53, s * .19, 1.45), [(0, .105), (.45, .078), (1, .006)], L, 18, C_, 8, (.62, 1.1), liso=False); torno((.632, s * .122, 1.19), (.575, s * .185, 1.385), [(0, .058), (.45, .045), (1, .004)], "carne", 19, C_, 6, (.4, 1), liso=False)
        tufos([((.60 - k * .035, s * (.165 + .01 * (k % 2)), 1.10 - k * .05), (-.55, s * .75, -.5 - k * .08)) for k in range(6)], .17, .055, B, 21, C_)
        for k in range(3): elipse((1.0 - k * .035, s * .092, 1.005 - .004 * k), (.008, .008, .008), "boca", 23, C_, None, 6, 4)
    [caixa((.84 + k * .055, 0, 1.165 - k * .018), (.018, .13 - k * .018, .018), "lobo", 24, C_) for k in range(3)]
    pelagem((.65, 0, 1.09), (.19, .20, .165), 80, .085, .032, L, 25, C_, (-1, 0, -.1), lambda d: d.x > .45 or d.z < -.3 or (d.z > .45 and abs(d.y) > .35), -.4, .2)
    # pelo: juba, peito, lombo, coxas, barriga
    pelagem((.50, 0, .97), (.25, .26, .28), 120, .17, .055, L, 30, T_, (-1, 0, -.55), lambda d: d.x > .62, -.8, .55); pelagem((.38, 0, .78), (.32, .29, .32), 90, .13, .048, B, 32, T_, (-.5, 0, -1), lambda d: d.x < .1 or d.z > .35, -.95, .35)
    pelagem((-.42, 0, .80), (.28, .27, .28), 110, .12, .046, L, 34, R_, (-1, 0, -.35), lambda d: d.x > .45, -.7, .3); pelagem((-.06, 0, .79), (.40, .24, .25), 80, .10, .04, B, 36, R_, (-1, 0, -.4), lambda d: d.z > -.35, -1, .3); tufos([((.40 - i * .09, y * .05, 1.11 - .018 * i), (-1, y * .4, .62)) for i in range(11) for y in (-1, 0, 1)], .16, .05, L, 38, R_)
    # cauda grande
    tubo([(-.60, 0, .86), (-.76, 0, .90), (-.90, 0, .97)], [.08, .11, .125], L, 40, "cauda"); tubo([(-.88, 0, .96), (-1.05, 0, 1.06), (-1.22, 0, 1.24), (-1.32, 0, 1.44)], [.125, .13, .09, .01], L, 41, "cauda2")
    def rabo(P, R_, n, pai, p):
        for m_ in (0, 1):
            Q5 = []
            for k in range(m_, n, 2): t5 = k / (n - 1) * (len(P) - 1) * .999; i5 = int(t5); a, b = Vector(P[i5]), Vector(P[i5 + 1]); e5 = (b - a).normalized(); g5 = R_[i5] + (R_[i5 + 1] - R_[i5]) * (t5 - i5); an = k * 2.4; u5 = Vector((0, 1, 0)); w5 = e5.cross(u5); o5 = u5 * math.cos(an) + w5 * math.sin(an); Q5.append((a.lerp(b, t5 - i5) + o5 * g5, e5 + o5 * .28))
            tufos(Q5, .22, .046, (L, B)[m_] if p > 42 else L, p + m_, pai)
    rabo([(-.58, 0, .85), (-.76, 0, .90), (-.92, 0, .98)], [.07, .10, .115], 60, "cauda", 42); rabo([(-.86, 0, .95), (-1.05, 0, 1.06), (-1.20, 0, 1.22), (-1.29, 0, 1.38)], [.115, .12, .085, .02], 96, "cauda2", 44)
    # armadura de couro: tres faixas sobrepostas, rebites, fivela
    for k, (x0, x1, ry, rz) in enumerate(((-.30, -.12, .265, .285), (-.16, .03, .275, .295), (-.01, .19, .295, .32))):
        f = casca(x0, x1, .80, ry, rz, -118, 118, "couro", 50 + k * 3, R_, .035); casca(x1 - .045, x1 + .005, .80, ry + .012, rz + .012, -120, 120, "tronco", 51 + k * 3, R_, .035); rebites([f(x1 - .02, a, .022) for a in range(-105, 106, 21)], R_, 52 + k * 3)
    casca(.02, .15, .80, .335, .36, -26, 26, "tronco", 62, R_, .03); [caixa((.085, s * .335, .74), (.10, .04, .12), "aco", 63, R_, ("X", s * -14)) for s in (1, -1)]; [caixa((.085, s * .352, .74), (.055, .035, .07), "couro", 64, R_, ("X", s * -14)) for s in (1, -1)]
    for s in (1, -1): elipse((.34, s * .245, .93), (.17, .10, .15), "couro", 65, T_, ("X", s * -22)); tubo([(.34 + .17 * math.cos(a), s * (.31 + .035 * math.sin(a) * -1), .93 + .15 * math.sin(a)) for a in [2 * math.pi * k / 14 for k in range(15)]], [.024] * 15, "tronco", 66, T_, 6); rebites([(.34 + .12 * math.cos(a), s * (.345 - .03 * math.sin(a)), .93 + .10 * math.sin(a)) for a in (0, 1.57, 3.14, 4.71)], T_, 67, .02); torno((.34, s * .33, .95), (.32, s * .46, 1.03), [(0, .04), (1, .005)], "aco", 68, T_, 7)
    tubo([(.62 + .06 * math.cos(a) - .10, .27 * math.sin(a), .86 - .10 * math.cos(a)) for a in [r(k) for k in range(-100, 101, 20)]], [.022] * 11, "tronco", 69, T_, 6); [dente((.57 + .05 * math.cos(r(a)), .27 * math.sin(r(a)), .77 - .05 * math.cos(r(a))), (.03, .02 * math.sin(r(a)), -.12), .026, T_, 70) for a in (-66, -40, -14, 14, 40, 66)]
    # patas fortes
    for n, x in (("f", .36), ("t", -.44)):
        for l, s in LADOS:
            p = 80 + (n == "t") * 20 + (s < 0) * 10; A_, B_ = "coxa" + n + l, "canela" + n + l; t = n == "t"; y = s * .20; d = .10 if t else 0
            elipse((x, y, .57), (.155 if t else .13, .115, .20), L, p, A_); capsula((x, y, .50), (x - d, y, .34), .115, .085, L, p + 1, A_); capsula((x - d, y, .34), (x - d * .4, y, .10), .078, .072, L, p + 2, B_); elipse((x + .05 - d * .4, y, .062), (.135, .105, .064), B, p + 3, B_)
            tufos([((x - d - .07, y + s * k * .03, .36 - k * .03), (-.7, s * k * .3, -.8)) for k in (-1, 0, 1)], .11, .04, L, p + 4, B_)
            for k in (-1, 0, 1): elipse((x + .15 - d * .4, y + k * .062, .05), (.055, .036, .045), B, p + 5 + (k == 0), B_); torno((x + .19 - d * .4, y + k * .066, .045), (x + .255 - d * .4, y + k * .072, .005), [(0, .018), (1, .003)], "osso", p + 7, B_, 6)
    POSE = dict(A["andar"][2]); POSE.update(coxafe=(0, 26, 0), canelafe=(0, -22, 0), coxafd=(0, -14, 0), canelafd=(0, -10, 0), coxate=(0, -20, 0), canelate=(0, 0, 0), coxatd=(0, 20, 0), canelatd=(0, -26, 0), dz=-.05, tronco=(0, -4, 0), cabeca=(0, 20, 16), queixo=(0, -40, 0), cauda=(0, 24, 24), cauda2=(0, 26, 30), raiz=(0, 0, 0))

def elmo5(z, R_x, R_y, h, pico, p=340):
    """capacete rebitado: gomos, aro, nasal, amassados"""
    f = lambda t, a, e=0: (0 + (R_x * math.cos(t) ** .75 + e) * math.cos(a), (R_y * math.cos(t) ** .75 + e) * math.sin(a), z + (h + e) * math.sin(t))
    n = 28; T = [k * math.pi / 2 / 9 for k in range(9)]; vs = [f(t, 2 * math.pi * j / n) for t in T for j in range(n)] + [(0, 0, z + h)]; b = len(vs) - 1
    malha(vs, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(8) for j in range(n)] + [(8 * n + j, 8 * n + (j + 1) % n, b) for j in range(n)], "ferrugem", p, C_)
    for a in (0, 90, 180, 270): tubo([f(t, r(a), .008) for t in [k * 1.45 / 7 for k in range(8)]], [.022] * 8, "malha", p + 1, C_, 6, False); rebites([f(t, r(a), .034) for t in (.30, .68, 1.06)], C_, p + 2, .012, "aco")
    torno((0, 0, z - .045), (0, 0, z + .045), [(0, R_x + .012), (.2, R_x + .026), (.8, R_x + .026), (1, R_x + .008)], "malha", p + 3, C_, 28, (1, R_y / R_x), liso=False); rebites([((R_x + .028) * math.cos(r(a)), (R_y + .028) * math.sin(r(a)), z) for a in range(15, 375, 30)], C_, p + 4, .013, "aco")
    [tubo([f(a0, r(b), .004), f(a0 - .10, r(b + 9), .006), f(a0 - .24, r(b + 13), .004)], [.005, .010, .004], 'boca', p + 5, C_, 5) for a0, b in ((.75, -52), (.62, 18), (.95, 120), (.60, 215))]
    if pico: torno((0, 0, z + h - .02), (0, 0, z + h + .06), [(0, .075), (1, .05)], "ferrugem", p + 6, C_, 10, liso=False); torno((0, 0, z + h + .05), (0, 0, z + h + .22), [(0, .042), (.3, .036), (1, .004)], "aco", p + 7, C_, 8)
def ombreira5(l, Y, g=.19, p=360, espigao=True):
    s = 1 if l == "e" else -1; O = "ombro" + l
    for k in range(3): elipse((0, s * (Y + .02 + k * .05), 1.435 - k * .068), (g - k * .008, g * .74, g * .52), "ferrugem", p + k, O, ("X", s * (-18 - 12 * k)))
    tubo([((g + .005) * math.cos(a), s * (Y + .19 + .015 * math.sin(a)), 1.285 - .02 * math.sin(a)) for a in [math.pi * k / 10 for k in range(11)]], [.022] * 11, "malha", p + 3, O, 6); rebites([(x, s * (Y + .13), 1.475) for x in (-.09, .09)], O, p + 4, .019, "aco")
    if espigao: torno((0, s * (Y + .03), 1.51), (0, s * (Y + .10), 1.70), [(0, .055), (.25, .042), (1, .005)], "aco", p + 5, O, 8)
def cinto5(z, rx, ry, p=380):
    anel((0, 0, z), rx, ry, .12, .045, "couro", p, R_, 0, 28); [anel((0, 0, z + d), rx + .012, ry + .012, .022, .045, "tronco", p + 1, R_, 0, 28) for d in (-.052, .052)]; x = rx + .05
    for a, b in (((x, 0, z + .065), (.035, .17, .032)), ((x, 0, z - .065), (.035, .17, .032)), ((x, .07, z), (.035, .032, .15)), ((x, -.07, z), (.035, .032, .15))): caixa(a, b, "aco", p + 2, R_)
    caixa((x + .012, .01, z), (.03, .12, .02), "aco", p + 3, R_); rebites([((rx + .046) * math.cos(r(a)), (ry + .046) * math.sin(r(a)), z) for a in (-75, -50, -28, 28, 50, 75)], R_, p + 4, .017)
def lamina5(M_, y, k, larg, p=402):
    cabo(M_, y, -.20, .15, .034, "couro", p - 2); [torno((HX - .15 + i * .055, y, HZ), (HX - .13 + i * .055, y, HZ), [(0, .044), (1, .044)], "tronco", p - 3, M_, 8) for i in range(5)]; elipse((HX - .23, y, HZ), (.052, .05, .052), "ferrugem", p - 1, M_); caixa((HX + .16, y, HZ), (.06, .085, .30), "ferrugem", p - 1, M_); [elipse((HX + .16, y, HZ + d), (.04, .05, .035), "ferrugem", p - 1, M_) for d in (-.15, .15)]
    X = lambda t, w: (HX + .18 + t * k, HZ + w * larg); vs = []
    B1 = [(0, .5), (.20, .5), (.23, .38), (.26, .52), (.55, .56), (.60, .46), (.63, .56), (.82, .52), (1, .05)]; B2 = [(0, -.5), (.38, -.52), (.42, -.40), (.46, -.52), (.84, -.46), (1, .05)]
    prisma([X(*q) for q in B1] + [X(t, .05) for t in (.8, .5, .2, 0)], y - .024, y + .024, "aco", p, M_); prisma([X(t, .05) for t in (0, .2, .5, .8)] + [X(*q) for q in B2[::-1]], y - .018, y + .018, "fio", p + 1, M_); caixa((HX + .18 + .36 * k, y, HZ + .02), (.62 * k, .056, .022), "aco", p + 2, M_)

def esqueleto():
    global CAB, ESC, GIRO, POSE; ESC = 1.10; CAB = 1.42; GIRO = 22; Y = .42; esqueleto_juntas(Y, (.05, 0, 1.36)); O_ = "osso"
    elipse((.03, 0, 1.66), (.265, .25, .22), O_, 1, C_); caixa((.255, 0, 1.70), (.09, .40, .05), O_, 2, C_); caixa((.255, 0, 1.62), (.07, .06, .14), O_, 3, C_); caixa((.21, 0, 1.52), (.17, .27, .09), O_, 4, C_)
    for s in (1, -1): elipse((.262, s * .112, 1.625), (.045, .082, .070), "boca", 206, C_); elipse((.297, s * .108, 1.622), (.020, .040, .034), "olho", 204, C_); elipse((.314, s * .098, 1.632), (.008, .011, .010), "fio", 203, C_); elipse((.225, s * .175, 1.545), (.08, .055, .038), O_, 5, C_, ("X", s * 14)); caixa((.10, s * .215, 1.50), (.10, .035, .16), O_, 6, C_); caixa((.27, s * .11, 1.712), (.07, .15, .035), O_, 7, C_, ("X", s * 16)); elipse((.298, s * .022, 1.558), (.012, .017, .030), "boca", 207, C_)
    caixa((.20, 0, 1.455), (.16, .25, .07), "boca", 208, C_); caixa((.18, 0, 1.385), (.19, .28, .085), O_, 9, C_); caixa((.262, 0, 1.375), (.04, .11, .06), O_, 10, C_)
    for k in range(6): y = (k - 2.5) * .043; caixa((.292 - abs(y) * .18, y, 1.480), (.022, .032, .046), O_, 11 + k % 2, C_)
    for k in range(5): y = (k - 2) * .045; caixa((.288 - abs(y) * .18, y, 1.424), (.022, .032, .036), O_, 13 + k % 2, C_)
    tubo([(.17, -.16, 1.74), (.23, -.17, 1.69), (.235, -.20, 1.64)], [.007, .009, .004], "boca", 209, C_, 5); elmo5(1.80, .285, .272, .225, True)
    # tronco
    elipse((-.02, 0, 1.12), (.165, .235, .23), "boca", 20, T_); [elipse((-.10, 0, .78 + i * .088), (.075, .07, .042), O_, 21 + i % 2, T_) for i in range(7)]
    for i in range(4): rx, ry = .225 - i * .012, .295 - i * .026; tubo([(rx * math.cos(a) - .01, ry * math.sin(a), 1.29 - i * .108 - .060 * math.cos(a)) for a in [r(q) for q in range(-165, 166, 22)]], [.034] * 16, O_, 23 + i % 2, T_, 7)
    caixa((.205, 0, 1.13), (.045, .065, .30), O_, 26, T_); [tubo([(.19, s * .03, 1.32), (.14, s * .18, 1.37), (-.01, s * Y, 1.37)], [.034, .03, .036], O_, 27, T_, 8) for s in (1, -1)]
    tira(Y - .02, 1.36, .96, 1, True); elipse((0, 0, .74), (.16, .24, .09), O_, 28, R_); cinto5(.83, .215, .285)
    trapo(.25, 1, .26, .79, .40, "vermelho", 30); trapo(-.24, -1, .38, .79, .42, "vermelho", 31); trapo(.262, 1, .15, .79, .22, "couro", 32)
    for l, s in LADOS:
        y, h_, p = s * (Y + .05), s * .22, 40 if s > 0 else 65; O, Q_, M_, A_, B_ = "ombro" + l, "cotov" + l, "mao" + l, "coxa" + l, "canela" + l
        torno((0, y, 1.30), (0, y, .97), [(0, .075), (.18, .05), (.8, .046), (1, .068)], O_, p, O, 9); elipse((0, y, .945), (.078, .078, .066), O_, p + 1, Q_); [torno((d, y + d * .3, .93), (d * .8, y + d * .3, .60), [(0, .044), (.3, .030), (.8, .030), (1, .042)], O_, p + 2 + (d > 0), Q_, 8) for d in (-.048, .048)]
        torno((0, y, .80), (0, y, .64), [(0, .112), (.1, .124), (.9, .108), (1, .098)], "couro", p + 4, Q_, 14, liso=False); [torno((0, y, z), (0, y, z - .026), [(0, .124), (1, .121)], "tronco", p + 5, Q_, 14, liso=False) for z in (.785, .685)]
        elipse((.01, y, .555), (.068, .075, .048), O_, p + 6, M_)
        for k in range(4): q = y + (k - 1.5) * .042; capsula((.045, q, .535), (.088, q, .495), .021, .020, O_, p + 7 + k % 2, M_); capsula((.090, q, .490), (.065, q, .455), .019, .016, O_, p + 9 + k % 2, M_)
        torno((0, h_, .61), (0, h_, .37), [(0, .088), (.2, .058), (.8, .054), (1, .080)], O_, p + 11, A_, 9); elipse((.045, h_, .355), (.065, .072, .062), O_, p + 12, B_); torno((0, h_, .33), (0, h_, .09), [(0, .070), (.25, .046), (.8, .042), (1, .060)], O_, p + 13, B_, 9)
        torno((.0, h_, .31), (.0, h_, .11), [(0, .118), (.12, .132), (.9, .112), (1, .104)], "ferrugem", p + 14, B_, 14, liso=False); [torno((0, h_, z), (0, h_, z - .028), [(0, .134), (1, .130)], "tronco", p + 15, B_, 14, liso=False) for z in (.275, .165)]; elipse((.10, h_, .335), (.055, .075, .055), "ferrugem", p + 16, B_)
        elipse((.03, h_, .065), (.085, .070, .058), O_, p + 17, B_); [capsula((.07, h_ + (k - 1.5) * .034, .06), (.21 - abs(k - 1) * .018, h_ + (k - 1.5) * .046, .028), .024, .020, O_, p + 18 + k % 2, B_) for k in range(4)]; ombreira5(l, Y, .165, 360 + (s > 0) * 8)
    # escudo redondo de madeira, de frente para o inimigo
    c = Vector((.17, Y + .13, .74)); ex = Vector((.80, .60, 0)).normalized(); ey = Vector((-ex.y, ex.x, 0)); ez = Vector((0, 0, 1)); E_ = "cotove"; pt = lambda u, v, w: c + ey * u + ez * v + ex * w; R5 = .36
    for k in range(6):
        u0, u1 = -R5 + k * R5 / 3, -R5 + (k + 1) * R5 / 3 - .010; vs = []
        for u in (u0, u1):
            m_ = math.sqrt(max(.002, R5 ** 2 - u * u)); bo = lambda v: .09 * (1 - (u * u + v * v) / R5 ** 2)
            for w in (-.03, .0): vs += [pt(u, v, bo(v) + w) for v in [m_ * (q / 4) for q in range(-4, 5)]]
        malha(vs, [(a + i, a + i + 1, b + i + 1, b + i) for a, b in ((9, 27), (0, 18), (0, 9), (18, 27)) for i in range(8)], "madeira", 420 + k, E_, False)
    tubo([pt((R5 + .005) * math.cos(a), (R5 + .005) * math.sin(a), .008) for a in [2 * math.pi * k / 30 for k in range(31)]], [.040] * 31, "malha", 430, E_, 7, False); rebites([pt((R5 + .005) * math.cos(r(a)), (R5 + .005) * math.sin(r(a)), .048) for a in range(0, 360, 30)], E_, 431, .019, "ferrugem")
    [tubo([pt(q * math.cos(a), q * math.sin(a), .10 - .09 * (q / R5) ** 2 + .012) for q in (.08, .17, .26, .35)], [.024] * 4, "ferrugem", 432, E_, 5, False) for a in (.78, 2.36, 3.93, 5.50)]; torno(pt(0, 0, .07), pt(0, 0, .20), [(0, .125), (.3, .118), (.7, .080), (1, .015)], "aco", 433, E_, 14); torno(pt(0, 0, .08), pt(0, 0, .115), [(0, .15), (1, .14)], "ferrugem", 434, E_, 14, liso=False)
    tubo([pt(-.20, .22, .075), pt(-.13, .10, .10), pt(-.17, .0, .10)], [.006, .011, .005], "boca", 435, E_, 5); lamina5("maod", -(Y + .05), 1.02, .15); empunha(40)
def casca2(s):
    vs = [(-.15 + .32 * i / 5, s * (.30 + .09 * j / 3), .79 - .30 * j / 3 * (1 + .14 * (i % 2))) for j in range(4) for i in range(6)]; malha(vs, [(j * 6 + i, j * 6 + i + 1, j * 6 + i + 7, j * 6 + i + 6) for j in range(3) for i in range(5)], "couro", 32 + (s > 0), R_, False)

def garra(l, y, m, p, g=1.0, unha="osso"):
    M_ = "mao" + l; s = 1 if y > 0 else -1; elipse((.01, y, .53), (.080 * g, .100 * g, .075 * g), m, p, M_)
    for k in range(4): q = y + (k - 1.5) * .052 * g; e = q + (k - 1.5) * .018 * g; capsula((.04, q, .50), (.085, e, .435), .029 * g, .026 * g, m, p + 1 + k % 2, M_); capsula((.087, e, .43), (.080, e, .375), .025 * g, .020 * g, m, p + 3 + k % 2, M_); torno((.080, e, .365), (.055, e, .310), [(0, .018 * g), (1, .003)], unha, p + 5, M_, 6)
    capsula((.05, y - s * .085 * g, .54), (.11, y - s * .10 * g, .47), .030 * g, .022 * g, m, p + 6, M_)
def retalho(P, mat, parte, pai): n = len(P); c = sum((Vector(p) for p in P), Vector()) / n; malha([c + (Vector(p) - c) for p in P] + [c + Vector((.012, 0, 0))], [(i, (i + 1) % n, n) for i in range(n)], mat, parte, pai, False)
def ferida(c, g, parte, pai, ry=1.0): x, y, z = c; elipse(c, (.022, g * 1.25 * ry, g * .85), "carne", parte, pai, ("X", 28)); elipse((x + .012, y, z), (.016, g * .8 * ry, g * .42), "boca", parte + 1, pai, ("X", 28)); elipse((x + .016, y + g * .3, z - g * 1.3), (.012, g * .20, g * .85), "carne", parte + 2, pai)

def zumbi():
    global ESC, CAB, GIRO, POSE; ESC = 1.12; CAB = 1.46; GIRO = 22; Y = .44; esqueleto_juntas(Y, (.08, 0, 1.36)); m = "zumbi"
    elipse((.03, 0, 1.63), (.25, .24, .24), m, 1, C_); caixa((.235, 0, 1.70), (.10, .38, .06), m, 2, C_); elipse((.265, .0, 1.585), (.035, .04, .05), m, 3, C_); [elipse((.292, s * .016, 1.568), (.012, .013, .018), "boca", 207, C_) for s in (1, -1)]; caixa((.17, 0, 1.44), (.20, .29, .10), m, 4, C_); caixa((.205, 0, 1.49), (.15, .25, .085), "boca", 208, C_)
    for s in (1, -1): elipse((.245, s * .118, 1.635), (.045, .088, .078), "boca", 206, C_); elipse((.278, s * .115, 1.635), (.030, .056, .052), "verdeluz", 204, C_); elipse((.300, s * .108, 1.632), (.010, .015, .018), "boca", 205, C_); elipse((.210, s * .185, 1.535), (.07, .05, .045), m, 5, C_); caixa((.265, s * .118, 1.722), (.07, .16, .040), m, 6, C_, ("X", s * 12))
    for k in range(6):
        y = (k - 2.5) * .042
        if k != 1: caixa((.288 - abs(y) * .15, y, 1.515), (.028, .034, .046 + .01 * (k % 2)), "osso", 11 + k % 2, C_)
        if k != 4: caixa((.286 - abs(y) * .15, y, 1.462), (.028, .034, .042), "osso", 13 + k % 2, C_)
    ferida((.245, -.185, 1.475), .036, 15, C_); elmo5(1.80, .285, .275, .225, False); caixa((.300, 0, 1.690), (.035, .055, .20), "malha", 350, C_); [caixa((-.02, s * .262, 1.58), (.26, .04, .32), "ferrugem", 351, C_, ("X", s * -4)) for s in (1, -1)]; [caixa((-.02, s * .280, 1.45), (.27, .035, .045), "malha", 352, C_) for s in (1, -1)]; rebites([(x, s * .288, z) for s in (1, -1) for x, z in ((-.11, 1.68), (.07, 1.68), (-.11, 1.52), (.07, 1.52))], C_, 353, .017, "aco"); torno((0, 0, 2.0), (0, 0, 2.06), [(0, .09), (1, .05)], "malha", 354, C_, 10, liso=False)
    # corpo: carne por baixo, tunica rasgada por cima
    elipse((-.01, 0, 1.17), (.215, .33, .23), m, 20, T_); elipse((.0, 0, .93), (.185, .25, .18), m, 21, T_); capsula((0, 0, 1.30), (.05, 0, 1.46), .11, .10, m, 22, T_); elipse((0, 0, .74), (.20, .28, .14), "cinza", 23, R_)
    n = 30; vs = []
    for j, (z, rx, ry) in enumerate(((1.42, .15, .22), (1.35, .215, .345), (1.18, .245, .375), (1.0, .235, .335), (.88, .235, .315))): vs += [(rx * sp(math.cos(a), .85), ry * sp(math.sin(a), .85), z) for a in [2 * math.pi * k / n for k in range(n)]]
    buraco = {(1, 28), (2, 28), (2, 27), (1, 27), (3, 3), (3, 4), (2, 3)}; malha(vs, [(j * n + k, j * n + (k + 1) % n, (j + 1) * n + (k + 1) % n, (j + 1) * n + k) for j in range(4) for k in range(n) if (j, k) not in buraco], "areia", 24, T_, True); torno((0, 0, 1.44), (0, 0, 1.36), [(0, .15), (.5, .21), (1, .24)], "areia", 25, T_, 14, (1, 1.25), liso=False)
    [capsula((.205, -.20, 1.23 - k * .055), (.235, -.10, 1.215 - k * .055), .018, .017, "osso", 26 + k % 2, T_) for k in range(4)]; ferida((.232, .13, 1.03), .048, 28, T_); ferida((.262, .16, 1.25), .040, 32, T_); [tubo([(.262, .02 + k * .035, 1.31 - k * .03), (.270, .055 + k * .035, 1.27 - k * .03)], [.008, .008], "tronco", 36, T_, 5) for k in range(3)]
    tira(Y - .04, 1.38, .98, 1, True); cinto5(.83, .235, .315); bolsa("couro"); trapo(.27, 1, .40, .79, .34, "areia", 40); trapo(-.26, -1, .48, .79, .36, "areia", 41)
    for s in (1, -1): vs = [(-.18 + .36 * i / 5, s * (.33 + .08 * j / 3), .79 - .30 * j / 3 * (1 + .20 * (i % 2))) for j in range(4) for i in range(6)]; malha(vs, [(j * 6 + i, j * 6 + i + 1, j * 6 + i + 7, j * 6 + i + 6) for j in range(3) for i in range(5)], "areia", 42 + (s > 0), R_, False)
    for l, s in LADOS:
        y, h_, p = s * (Y + .05), s * .22, 50 if s > 0 else 80; O, Q_, M_, A_, B_ = "ombro" + l, "cotov" + l, "mao" + l, "coxa" + l, "canela" + l
        elipse((0, s * Y, 1.29), (.145, .14, .15), "areia", p, O); torno((0, y, 1.30), (0, y, 1.06), [(0, .14), (.6, .135), (1, .150)], "areia", p + 1, O, 14, liso=False); tufos([((.135 * math.cos(a), y + .135 * math.sin(a), 1.075), (.2 * math.cos(a), .2 * math.sin(a), -1)) for a in [k * .63 for k in range(10)]], .085, .045, "areia", p + 2, O)
        capsula((0, y, 1.15), (0, y, .97), .098, .085, m, p + 3, O); elipse((-.02, y, .94), (.088, .085, .085), m, p + 4, Q_); torno((0, y, .94), (0, y, .58), [(0, .080), (.3, .100), (.75, .078), (1, .066)], m, p + 5, Q_, 12); [torno((0, y, z), (0, y, z - .045), [(0, .092), (.5, .102), (1, .090)], "couro" if k % 2 else "tronco", p + 6 + k % 2, Q_, 12, liso=False) for k, z in enumerate((.75, .705, .66))]; garra(l, y, m, p + 8, 1.12)
        capsula((0, h_, .62), (0, h_, .38), .145, .118, "cinza", p + 16, A_); torno((0, h_, .40), (0, h_, .21), [(0, .115), (.5, .120), (1, .138)], "cinza", p + 17, B_, 14, liso=False); tufos([((.125 * math.cos(a), h_ + .125 * math.sin(a), .225), (.2 * math.cos(a), .2 * math.sin(a), -1)) for a in [k * .7 for k in range(9)]], .08, .045, "cinza", p + 18, B_)
        capsula((0, h_, .30), (0, h_, .10), .085, .078, m, p + 19, B_); torno((0, h_, .15), (0, h_, .09), [(0, .098), (1, .098)], "tronco", p + 20, B_, 12, liso=False); elipse((.06, h_, .062), (.135, .100, .062), m, p + 21, B_); [elipse((.185 - abs(k - 1) * .012, h_ + (k - 1.2) * .052, .045), (.048, .029, .038), m, p + 22 + k % 2, B_) for k in range(4)]; [elipse((.222 - abs(k - 1) * .012, h_ + (k - 1.2) * .052, .052), (.015, .018, .015), "osso", p + 24, B_) for k in range(4)]
    ombreira5("d", Y, .185, 360, False); remendo((.142, .22, .50), (.03, .13, .12), 120, "coxae", "tronco"); remendo((.142, -.24, .46), (.03, .10, .13), 122, "coxad", "areia"); ferida((.095, -(Y + .05), .87), .035, 124, "cotovd"); ferida((.09, Y + .05, 1.02), .032, 128, "ombroe")
    tubo([(.10, -.29, .74), (.16, -.31, .60)], [.012, .010], "tronco", 134, R_, 5)

def rato():
    global ESC, CAB, GIRO, POSE; ESC = .98; CAB = 1.46; GIRO = 24; Y = .37; m = "rato"; esqueleto_juntas(Y, (.07, 0, 1.34))
    elipse((.02, 0, 1.60), (.235, .205, .20), m, 1, C_); torno((.12, 0, 1.60), (.50, 0, 1.52), [(0, .175), (.35, .135), (.8, .078), (1, .050)], m, 2, C_, 12); elipse((.515, 0, 1.54), (.040, .046, .040), "carne", 3, C_); torno((.16, 0, 1.47), (.40, 0, 1.455), [(0, .10), (.7, .055), (1, .025)], m, 4, C_, 9, (.55, 1)); elipse((.30, 0, 1.485), (.15, .062, .022), "boca", 208, C_)
    for s in (1, -1):
        elipse((.40, s * .050, 1.505), (.095, .040, .035), m, 5, C_); olhar(s, .235, .135, 1.655, "olho", .038, .028, m); dente((.462, s * .017, 1.485), (.012, 0, -.072), .016, C_); dente((.40, s * .055, 1.488), (.0, 0, -.040), .012, C_)
        c = Vector((-.02, s * .235, 1.80)); N_ = Vector((.80, s * .42, .20)).normalized(); U = Vector((0, 0, 1)); U = (U - N_ * U.dot(N_)).normalized(); W_ = N_.cross(U)
        for g, w0, mt, q in ((1, 0, m, 6), (.74, .022, "carne", 7)): R = [(c + U * .165 * g * math.sin(a) * (1 if not (g == 1 and k in (4, 5)) else .82) + W_ * .135 * g * math.cos(a) + N_ * w0) for k, a in enumerate([2 * math.pi * k / 18 for k in range(18)])]; malha(R + [p - N_ * .035 for p in R] + [c + N_ * (w0 - .03)], [(k, (k + 1) % 18, 36) for k in range(18)] + [(k, (k + 1) % 18, 18 + (k + 1) % 18, 18 + k) for k in range(18)] + [tuple(range(18, 36))], mt, q + (s > 0) * 2, C_, g < 1)
        [tubo([(.45, s * .055, 1.52 + z * .2), (.52, s * .17, 1.53 + z * .8), (.54, s * .27, 1.50 + z)], [.0055, .0055, .003], "fio", 10, C_, 4) for z in (-.07, 0, .07)]; tufos([((.10 - k * .05, s * (.185 + .006 * k), 1.56 - k * .028), (-.6, s * .6, -.6)) for k in range(5)], .13, .042, m, 12, C_)
    pelagem((-.03, 0, 1.62), (.225, .20, .19), 90, .085, .032, m, 14, C_, (-1, 0, -.3), lambda d: d.x > .62 or abs(d.y) > .75 and d.z > .2, -.7, .22); [caixa((.27 + k * .05, 0, 1.690 - k * .022), (.014, .10 - k * .015, .014), m, 17, C_) for k in range(3)]
    # tronco, capuz caido, tunica em camadas
    V_, G_ = "vermelho", "verde"; elipse((0, 0, 1.17), (.205, .30, .22), V_, 20, T_); elipse((.02, 0, .94), (.195, .24, .19), V_, 21, T_); capsula((0, 0, 1.30), (.05, 0, 1.44), .11, .10, m, 22, T_)
    for k, (z, a_, b_) in enumerate(((1.42, .185, .235), (1.35, .235, .315), (1.27, .255, .365))): torno((0, 0, z), (0, 0, z - .095), [(0, a_ - .03), (.4, a_), (.85, a_ + .01), (1, a_ - .01)], V_, 23 + k, T_, 20, (1, b_ / a_), liso=False)
    torno((-.12, 0, 1.43), (-.38, 0, 1.26), [(0, .20), (.5, .16), (1, .02)], V_, 27, T_, 12); elipse((.245, 0, 1.33), (.035, .055, .055), "aco", 28, T_); elipse((.268, 0, 1.33), (.02, .028, .028), "malha", 29, T_)
    [tubo([(.21, y, 1.24), (.225, y * 1.1, 1.08), (.225, y * 1.25, .90)], [.010, .017, .012], V_, 30 + i % 2, T_, 5) for i, y in enumerate((-.13, -.04, .05, .14))]; tira(Y - .02, 1.30, .95, 1, False); cinto5(.82, .225, .285); bolsa("couro"); espadinha((.05, .31, .74)); trapo(.255, 1, .30, .78, .38, V_, 40); trapo(-.25, -1, .42, .78, .40, V_, 41)
    for s in (1, -1): vs = [(-.17 + .36 * i / 5, s * (.30 + .10 * j / 3), .78 - .30 * j / 3 * (1 + .12 * (i % 2))) for j in range(4) for i in range(6)]; malha(vs, [(j * 6 + i, j * 6 + i + 1, j * 6 + i + 7, j * 6 + i + 6) for j in range(3) for i in range(5)], V_, 42 + (s > 0), R_, False)
    vs = []; nx, nz = 14, 8
    for j in range(nz):
        for i in range(nx): q = j / (nz - 1); u = i / (nx - 1) - .5; vs.append((-.24 - .16 * q + .045 * math.cos(i * 1.7) * q + .28 * abs(u) ** 1.5, u * (.60 + .28 * q), 1.33 - .92 * q * (1 + .07 * ((i * 5) % 3 - 1) * (j == nz - 1))))
    malha(vs, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(nz - 1) for i in range(nx - 1)], V_, 45, T_)
    for l, s in LADOS:
        y, h_, p = s * (Y + .05), s * .21, 50 if s > 0 else 80; O, Q_, M_, A_, B_ = "ombro" + l, "cotov" + l, "mao" + l, "coxa" + l, "canela" + l
        elipse((0, s * Y, 1.28), (.135, .13, .14), G_, p, O); torno((0, y, 1.28), (0, y, .97), [(0, .115), (.4, .118), (.75, .108), (1, .112)], G_, p + 1, O, 14); [torno((0, y, z), (0, y, z - .02), [(0, .118), (1, .116)], G_, p + 2, O, 14, liso=False) for z in (1.10, 1.03)]
        torno((0, y, .97), (0, y, .58), [(0, .105), (.3, .112), (.75, .090), (1, .078)], G_, p + 3, Q_, 14); [torno((0, y, .84 - k * .042), (0, y, .80 - k * .042), [(0, .100 - k * .003), (.5, .112 - k * .003), (1, .100 - k * .003)], "areia" if k % 2 else "tronco", p + 4 + k % 2, Q_, 12, liso=False) for k in range(6)]; garra(l, y, "carne", p + 6, .82)
        capsula((0, h_, .62), (0, h_, .38), .145, .110, G_, p + 14, A_); capsula((0, h_, .36), (0, h_, .20), .102, .088, G_, p + 15, B_); [torno((0, h_, .30 - k * .042), (0, h_, .258 - k * .042), [(0, .094), (.5, .106), (1, .094)], "areia" if k % 2 else "tronco", p + 16 + k % 2, B_, 12, liso=False) for k in range(5)]
        elipse((.06, h_, .055), (.13, .080, .052), "carne", p + 18, B_); [capsula((.13, h_ + (k - 1) * .048, .045), (.225, h_ + (k - 1) * .062, .028), .027, .021, "carne", p + 19 + k % 2, B_) for k in range(3)]; [torno((.235, h_ + (k - 1) * .064, .03), (.285, h_ + (k - 1) * .068, .005), [(0, .014), (1, .003)], "osso", p + 21, B_, 6) for k in range(3)]
    ombreira5("d", Y, .150, 360, False)
    junta("cauda", (-.18, 0, .74), R_); P = [(-.18, 0, .74), (-.34, -.03, .50), (-.54, -.10, .28), (-.80, -.20, .16), (-1.04, -.30, .20), (-1.18, -.36, .38), (-1.16, -.36, .56), (-1.04, -.32, .62), (-.98, -.29, .52)]; Pv = []
    for i in range(len(P) - 1): Pv += [Vector(P[i]).lerp(Vector(P[i + 1]), k / 4) for k in range(4)]
    Pv = [sum(Pv[max(0, i - 2):i + 3], Vector()) / len(Pv[max(0, i - 2):i + 3]) for i in range(len(Pv))]; tubo(Pv, [.062 * (1 - .78 * i / len(Pv)) for i in range(len(Pv))], "carne", 139, "cauda", 9); [tubo([Pv[i], Pv[i].lerp(Pv[i + 1], .4)], [.066 * (1 - .78 * i / len(Pv)) + .004] * 2, "carne", 140, "cauda", 9, False) for i in range(2, len(Pv) - 3, 2)]
    y = -(Y + .05); X0, X1 = -.62, 1.02; tubo([(HX + X0 + (X1 - X0) * k / 8, y, HZ + .008 * math.sin(k * 2.1)) for k in range(9)], [.030, .033, .031, .034, .031, .033, .031, .032, .030], "madeira", 420, "maod", 8); torno((HX + X0 - .05, y, HZ), (HX + X0 + .03, y, HZ), [(0, .012), (.4, .042), (1, .040)], "aco", 421, "maod", 8)
    [torno((HX + X1 - .16 + k * .034, y, HZ), (HX + X1 - .132 + k * .034, y, HZ), [(0, .040), (.5, .048), (1, .040)], "areia" if k % 2 else "tronco", 422 + k % 2, "maod", 8) for k in range(5)]; X = HX + X1; f = lambda w0: [(X, -.045, w0), (X + .10, -.105, w0), (X + .20, -.085, w0), (X + .42, 0, w0), (X + .20, .085, w0), (X + .10, .105, w0), (X, .045, w0)]
    for lado in (1, -1): B5 = [(a, y + lado * .008, HZ + b) for a, b, _ in f(0)]; malha(B5 + [(X + .0, y + lado * .030, HZ), (X + .38, y + lado * .012, HZ)], [(0, 1, 7), (1, 2, 8, 7), (2, 3, 8), (3, 4, 8), (4, 5, 7, 8), (5, 6, 7), (6, 0, 7)], "aco", 424 + (lado > 0), "maod", False)
    tufos([((X - .10, y + d * .03, HZ - .03), (-.25 + d * .15, d * .4, -1)) for d in (-1, 0, 1)], .20, .038, V_, 427, "maod"); empunha(20)

def aranha():
    global ESC, GIRO, POSE; aranha0(); tudo(); ESC = 1.14; GIRO = 29; Q_, D = "quitina", "quitina2"
    # abdomen em placas sobrepostas
    elipse((-.62, 0, .88), (.49, .44, .375), Q_, 1, "abd", ("Y", 12), 32, 20)
    for k in range(6):
        t0, t1 = -.92 + k * .31, -.92 + (k + 1) * .31 + .05; vs = []; n = 22; ce = Vector((-.62, 0, .88)); Rm = Matrix.Rotation(r(12), 3, "Y"); m_ = 5
        for j in range(m_):
            t = t0 + (min(t1, .98) - t0) * j / (m_ - 1); q = math.sqrt(max(.01, 1 - t * t)); e = .020 + .034 * (1 - j / (m_ - 1))
            for i in range(n + 1): a = r(-108 + 216 * i / n); g = 1 + e / .45 + .012 * math.cos(a * 9) * (j == 0); vs.append(ce + Rm @ Vector((t * .56, q * .505 * g * sp(math.sin(a), .85), q * .435 * g * sp(math.cos(a), .85))))
        malha(vs, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m_ - 1) for i in range(n)], Q_, 2 + k, "abd")
        w = math.sqrt(max(.01, 1 - ((t0 + t1) / 2) ** 2)); T5 = (t0 + t1) / 2
        for s in (1, -1):
            for aa, gg in ((.22, 1.0), (.62, .72)): a = s * aa; d = Vector((T5 * .56, w * .505 * math.sin(a), w * .435 * math.cos(a))) * 1.115; elipse(ce + Rm @ d, (.070 * gg, .034 * gg * w + .012, .018), D, 10 + k % 2, "abd", ("X", -s * 35 * aa / .62))
            a = s * 1.0; d = Vector((T5 * .56, w * .505 * math.sin(a), w * .435 * math.cos(a))); torno(ce + Rm @ (d * 1.02), ce + Rm @ (d * 1.24 + Vector((-.04, 0, .03))), [(0, .034), (1, .004)], "osso", 13, "abd", 6)
    pelagem((-.64, 0, .86), (.57, .52, .44), 130, .10, .022, D, 14, "abd", (-1, 0, .1), lambda d: d.z > .75, -.5, .8); [torno((-1.12, y, .74), (-1.27, y * 1.8, .70), [(0, .055), (1, .015)], D, 16, "abd", 7) for y in (-.06, .06)]
    # cefalotorax e cabeca
    elipse((.10, 0, .66), (.34, .30, .20), Q_, 20, T_); [elipse((.10 - .10 * k, s * .10, .845 - .012 * k), (.075, .085, .035), D, 21, T_, ("Z", s * 25)) for k in range(3) for s in (1, -1)]; elipse((.40, 0, .70), (.24, .275, .20), Q_, 22, T_); caixa((.46, 0, .895), (.24, .07, .05), D, 23, T_, ("Y", 14)); [torno((.42 - k * .12, s * .19, .86), (.38 - k * .12, s * .27, .98), [(0, .032), (1, .004)], "osso", 24, T_, 6) for k in range(2) for s in (1, -1)]
    for s in (1, -1):
        for x, y, z, g in ((.615, .098, .765, .078), (.575, .225, .775, .046), (.565, .075, .875, .040), (.50, .185, .872, .038), (.545, .262, .690, .032)):
            elipse((x - .012, s * y, z), (g * .75, g * 1.28, g * 1.22), "boca", 206, T_); vs = 16; torno((x - .01, s * y, z), (x + g * .72, s * (y * 1.02), z + g * .10), [(0, g), (.45, g * .92), (.8, g * .62), (1, g * .18)], "olho", 204, T_, 14); elipse((x + g * .58, s * (y - g * .30), z + g * .42), (g * .20, g * .22, g * .20), "fio", 203, T_, None, 8, 6)
        caixa((.60, s * .11, .865), (.09, .17, .035), D, 25, T_, ("X", s * 20)); elipse((.60, s * .095, .575), (.110, .088, .120), D, 26, T_); elipse((.635, s * .095, .50), (.075, .068, .055), Q_, 27, T_); tubo([(.65, s * .095, .48), (.715, s * .115, .38), (.715, s * .100, .27), (.665, s * .060, .19)], [.052, .046, .030, .004], "osso", 28, T_, 9); tufos([((.67, s * (.06 + .03 * k), .56), (.7, s * .1 * k, -.8)) for k in range(3)], .10, .024, D, 29, T_)
        torno((.668, s * .062, .215), (.668, s * .062, .115), [(0, .006), (.6, .014), (.85, .020), (1, .006)], "verdeluz", 30, T_, 7); elipse((.668, s * .062, .06), (.013, .013, .016), "verdeluz", 30, T_, None, 7, 5); tubo([(.715, s * .128, .36), (.712, s * .118, .27)], [.010, .008], "verdeluz", 31, T_, 5)
        P5 = [(.44, s * .20, .56), (.66, s * .32, .64), (.82, s * .30, .46), (.84, s * .24, .34)]; [tubo([P5[i], Vector(P5[i]).lerp(Vector(P5[i + 1]), .5) + Vector((0, 0, .012)), P5[i + 1]], [.044 - .006 * i, .052 - .008 * i, .036 - .007 * i], (Q_, D, Q_)[i], 32 + i, T_, 8) for i in range(3)]
        for k, ang in enumerate((42, 68, 95, 122)):
            n = f"p{k}{'e' if s > 0 else 'd'}"; c, q = math.cos(r(ang)), s * math.sin(r(ang)); L = (1.02, .98, 1.02, 1.22)[k]; e = Vector((c, q, 0)); b = Vector(J[n]["piv"]); p = 50 + k * 10 + (s < 0) * 45; j = b + e * .48 * L + Vector((0, 0, .40)); J[n + "t"]["piv"] = tuple(j); J[n + "t"].location = j - b; f = b + e * .98 * L + Vector((0, 0, -.60)); fe = b.lerp(j, .30) + Vector((0, 0, .035)); m1 = j.lerp(f, .40) + e * .085; m2 = j.lerp(f, .76) + e * .050
            elipse(b.lerp(j, .08), (.085, .085, .075), D, p, n); tubo([b.lerp(j, .05), fe, b.lerp(j, .65) + Vector((0, 0, .05)), j], [.060, .092, .088, .058], Q_, p + 1, n, 10); elipse(j, (.082, .082, .074), D, p + 2, n + "t"); tubo([j, j.lerp(m1, .45) + e * .02, m1], [.054, .080, .050], Q_, p + 3, n + "t", 10); elipse(m1, (.062, .062, .056), D, p + 4, n + "t"); tubo([m1, m1.lerp(m2, .5), m2], [.046, .058, .038], Q_, p + 5, n + "t", 9); elipse(m2, (.046, .046, .042), D, p + 6, n + "t")
            tubo([m2, m2.lerp(f, .6) + e * .015, f], [.036, .036, .024], D, p + 7, n + "t", 8); [torno(f + Vector((0, 0, .015)), f + (e + Vector((-e.y, e.x, 0)) * d) * .085 + Vector((0, 0, -.025)), [(0, .022), (1, .004)], "osso", p + 8, n + "t", 6) for d in (-.6, .6)]
            tufos([(b.lerp(j, w) + Vector((0, 0, .11)), (e.x * .8, e.y * .8, .7)) for w in (.35, .6, .85)], .09, .024, D, p + 9, n); tufos([(j.lerp(m1, w) + e * .07, (e.x, e.y, .25)) for w in (.3, .6)] + [(m1.lerp(m2, w) + e * .05, (e.x, e.y, .1)) for w in (.3, .7)], .085, .022, D, p + 9, n + "t")
    POSE = {k: v for k, v in A["andar"][1].items() if k[0] != "p"}; POSE.update(dz=.0, abd=(0, 4, 0), tronco=(0, 3, -6), raiz=(0, 0, 0)); [POSE.update({f"p{k}{l}": (d * s, 0, -s * w), f"p{k}{l}t": (-d * .8 * s, 0, 0)}) for l, s in LADOS for k, (d, w) in enumerate(((10, 10), (0, -6), (3, 5), (0, -5))) if not (k == 0 and s < 0)]; POSE.update({"p0d": (-22, 0, 12), "p0dt": (0, 0, 0)})

def alcanca(q, alvo_j, alvo, livre=("ombroe", "cotove"), mao="maoe", palma=(.06, 0, -.03), cur=None, n=1500):
    """acha os angulos do braco que levam a mao ate um ponto da arma"""
    rd = random.Random(1); cur = cur or [30, 60, -30, 60, 0]; passo = 40 if n > 900 else 12
    def erro(v):
        t = dict(q); t[livre[0]] = tuple(v[:3]); t[livre[1]] = (0, v[3], v[4]); pose(**t); bpy.context.view_layer.update(); p = J[mao].matrix_world @ Vector(palma); d = J[alvo_j].matrix_world @ (Vector(alvo) - Vector(J[alvo_j]["piv"])); return (p - d).length + .0008 * abs(v[0] - 25) + .0004 * abs(v[2]) + (10 if not 0 <= v[3] <= 135 else 0)
    be = erro(cur)
    for i in range(n):
        v = [a + rd.gauss(0, passo) for a in cur]; e_ = erro(v)
        if e_ < be: be, cur = e_, v
        passo = max(1.5, passo * .996)
    be > .12 and print("alcance", round(be, 3)); q[livre[0]] = tuple(cur[:3]); q[livre[1]] = (0, cur[3], cur[4]); return q
def mira(q, d, junta_="maod"):
    """gira a mao para a arma apontar na direcao d (frente, esquerda, cima)"""
    q[junta_] = (0, 0, 0); pose(**q); bpy.context.view_layer.update(); x = Vector(d).normalized(); y = Vector((0, 0, 1)).cross(x).normalized(); R = Matrix((x, y, x.cross(y))).transposed(); e = (J[junta_].parent.matrix_world.to_3x3().normalized().inverted() @ R).to_euler("XYZ"); q[junta_] = (math.degrees(e.x), -math.degrees(e.y), math.degrees(e.z))
TELA_ = lambda dir_, cima, perto: Vector((.39, .92, 0)) * dir_ + Vector((.92, -.39, 0)) * perto + Vector((0, 0, cima))
def ajustar():
    global POSE
    if qual != 'teste': return animar()
    if POSE: return
    q = dict(A["parado"][0])
    if bicho == "esqueleto": q.update(pernas(24, 30, -18, 22)); q.update(coxae=(14, 24, 0), coxad=(-14, -18, 0), tronco=(0, -9, 14), cabeca=(0, 30, -14), ombroe=(26, 14, -14), cotove=(0, 42, -10), maoe=(0, 0, 0), ombrod=(-34, 16, -10), cotovd=(0, 60, 0)); mira(q, TELA_(-.62, .70, .30))
    if bicho == "zumbi": q.update(pernas(26, 26, -16, 20)); q.update(coxae=(10, 26, 0), coxad=(-12, -16, 0), tronco=(4, -16, 10), cabeca=(-7, 38, -10), ombroe=(22, 74, 0), cotove=(0, 14, 0), maoe=(0, -24, 0), ombrod=(-26, 40, 0), cotovd=(0, 42, 0), maod=(0, -34, 0))
    if bicho == "rato": q.update(pernas(26, 34, -20, 26)); q.update(coxae=(14, 26, 0), coxad=(-14, -20, 0), tronco=(0, -12, -14), cabeca=(0, 30, 16), ombrod=(-16, 4, 30), cotovd=(0, 58, 0), cauda=(0, 0, 0)); mira(q, TELA_(.80, .42, .34)); alcanca(q, "maod", (HX + .46, -(.37 + .05), HZ))
    POSE = q

def animar():
    som = lambda q, k, d: q.__setitem__(k, tuple(a + b for a, b in zip(q.get(k, (0, 0, 0)), d))); L5 = A[qual]; N5 = len(L5); viva = qual != "morrer"
    for i, q in enumerate(L5):
        s5 = math.sin(2 * math.pi * i / N5)
        if bicho == "lobo" and viva: som(q, "cabeca", (0, 14, 0)); som(q, "queixo", (0, -20 if qual == "atacar" else -14, 0)); som(q, "cauda", (0, 20, 0)); som(q, "cauda2", (0, 22, 0))
        if bicho == "esqueleto" and viva:
            som(q, "cabeca", (0, 12, 0)); q["ombroe"] = (26, 14 + 5 * s5, -14); q["cotove"] = (0, 42, -10)
            if qual != "atacar": q["ombrod"] = (-34, 16 + 8 * s5, -10); q["cotovd"] = (0, 60, 0); mira(q, (.35, -.50, .78))
        if bicho == "zumbi" and viva:
            som(q, "cabeca", (5 * s5, 14, 0))
            if qual == "atacar": v = q["ombrod"][1]; q["ombroe"] = (12, v * .95, 0); q["cotove"] = (0, q["cotovd"][1] * .5, 0); q["cotovd"] = q["cotove"]; q["maod"] = q["maoe"] = (0, -20, 0)
            else: som(q, "tronco", (4 * s5, -8, 0)); q["ombroe"] = (14, 76 + 7 * s5, 0); q["cotove"] = (0, 12, 0); q["ombrod"] = (-18, 48 - 7 * s5, 0); q["cotovd"] = (0, 34, 0); q["maoe"] = q["maod"] = (0, -26, 0)
        if bicho == "rato":
            q["cauda"] = (0, 0, 16 * s5)
            if viva:
                e5 = (0, -.3, -.7, -.9, -.9, .3, 1, 1, .9, .4)[i] if qual == "atacar" else 0; som(q, "cabeca", (0, 12, 0)); q["ombrod"] = (-16, 4 + 38 * max(0, e5) + 34 * min(0, e5), 24); q["cotovd"] = (0, 58 - 40 * max(0, e5) + 26 * max(0, -e5), 0); mira(q, (1, .30, .16) if qual == "atacar" else (.62, .62, .42)); c5 = L5[i - 1] if i else None
                alcanca(q, "maod", (HX + (.46 if qual != "atacar" else .40), -(.37 + .05), HZ), cur=c5 and [*c5["ombroe"], c5["cotove"][1], c5["cotove"][2]], n=500 if c5 else 1200)
