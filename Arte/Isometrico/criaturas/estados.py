"""Marcas das habilidades das criaturas (teia, tonto, medo, furia...). Pixel cheio, 32 px por unidade.
Uso: python estados.py  ->  TD/Assets/Resources/Efeitos/estados.png + .json"""
import json, math, os, random
from PIL import Image, ImageDraw

ESC = (38, 26, 34, 255)
quadros = []  # nome, imagem, pivo (x, y) a partir do canto de cima

def novo(w, h):
    im = Image.new('RGBA', (w, h)); return im, ImageDraw.Draw(im)

def contorno(im, cor=ESC):
    """Um pixel escuro em volta de tudo o que foi pintado."""
    s, o = im.load(), im.copy(); d = o.load(); w, h = im.size
    for y in range(h):
        for x in range(w):
            if s[x, y][3] == 0 and any(0 <= x+a < w and 0 <= y+b < h and s[x+a, y+b][3] for a, b in ((1,0),(-1,0),(0,1),(0,-1))): d[x, y] = cor
    return o

def poe(nome, q, im, px, py): quadros.append((f'{nome}_q{q}', im, px, py))

def mapa(d, x, y, linhas, cores):
    for j, l in enumerate(linhas):
        for i, c in enumerate(l):
            if c in cores: d.point((x+i, y+j), cores[c])

CABECA = 100  # altura da marca sobre a cabeca da tropa

# onda: aro que cresce no chao; branco, o jogo pinta
for q in range(6):
    r = [22, 44, 62, 77, 88, 95][q]; esp = [7, 7, 6, 4, 3, 2][q]
    im, d = novo(196, 100)
    p = im.load()
    for y in range(100):
        for x in range(196):
            v = math.hypot(x-98, (y-50)*2); a = math.degrees(math.atan2((y-50)*2, x-98)) % 360
            if r-esp <= v <= r and not (q > 2 and (a // 9) % [9, 9, 9, 4, 3, 2][q] == 0): p[x, y] = (255,255,255,255) if v > r-esp*.55 else (196,196,196,255)
    poe('onda', q, im, 98, 50)

# tonto: tres estrelas rodando
EST = ['....Y....', '....Y....', '...YWY...', 'YYYYWYYYY', '.YYWWWYY.', '..YYWYY..', '..YYYYY..', '.YYY.YYY.', '.Y.....Y.']
for q in range(4):
    im, d = novo(64, 34); pts = [(q/4+k)/3*2*math.pi for k in range(3)]
    for a in sorted(pts, key=math.sin): mapa(d, round(32+24*math.cos(a))-4, round(17+9*math.sin(a))-4, EST, {'Y': (255,206,58,255), 'W': (255,246,190,255)})
    poe('tonto', q, contorno(im), 32, 17+CABECA)

# teia no chao
im, d = novo(92, 50); cx, cy = 46, 25; random.seed(4)
raios = [(k/10*2*math.pi + random.uniform(-.12, .12), random.uniform(.88, 1)) for k in range(10)]
P = lambda a, f, e=1: (cx+44*f*e*math.cos(a), cy+23*f*e*math.sin(a))
for a, e in raios: d.line([(cx, cy), P(a, 1, e)], (236,238,246,255), 1)
for f in (.3, .55, .8):
    for (a, e), (b, g) in zip(raios, raios[1:]+raios[:1]):
        if b < a: b += 2*math.pi
        m = P((a+b)/2, f*.86, (e+g)/2); d.line([P(a, f, e), m, P(b, f, g)], (200,206,222,255), 1)
poe('teia', 0, contorno(im, (92,96,116,255)), 46, 25)

# novelo de teia voando
for q in range(2):
    im, d = novo(18, 18); d.ellipse((3,3,14,14), (222,226,238,255)); d.arc((4,4,13,13), 200, 330, (255,255,255,255))
    for l in ([(5,11),(12,5)], [(5,7),(12,12)])[q:q+1]: d.line(l, (168,176,198,255))
    d.line([(6,13),(11,13)], (168,176,198,255)); poe('novelo', q, contorno(im, (92,96,116,255)), 9, 9)

# brilho da fada voando
for q in range(4):
    im, d = novo(20, 20); n = [7, 5, 7, 4][q]
    d.line([(10-n,10),(10+n,10)], (255,150,226,255)); d.line([(10,10-n),(10,10+n)], (255,150,226,255))
    d.rectangle((8,8,12,12), (255,206,244,255)); d.rectangle((9,9,11,11), (255,255,255,255))
    if q % 2: d.point([(5,5),(15,15),(15,5),(5,15)], (190,255,170,255))
    poe('brilho', q, im, 10, 10)

# encanto em volta da torre: coracoes e brilhos rodando
COR = ['..RR...RR..', '.RRRR.RRRR.', 'RRWWRRRRRRR', 'RRWRRRRRRRR', 'RRRRRRRRRRR', '.RRRRRRRRR.', '..RRRRRRR..', '...RRRRR...', '....RRR....', '.....R.....']
for q in range(4):
    im, d = novo(92, 46); pts = [(q/4+k)/4*2*math.pi for k in range(4)]
    for k, a in sorted(enumerate(pts), key=lambda t: math.sin(t[1])):
        x, y = round(46+38*math.cos(a)), round(23+15*math.sin(a))
        mapa(d, x-5, y-5, COR, {'R': (255,96,190,255), 'W': (255,226,246,255)})
    poe('encanto', q, contorno(im), 46, 23)

# grito: riscos em volta da torre
RIS = ['BB.....', '.BB....', '..BB...', 'BBBBB..', '.BBBB..', '...BB..', '....BB.', '....BB.', '.....BB', '......B']
for q in range(4):
    im, d = novo(92, 46)
    for k in range(4):
        a = (k+.5)/4*2*math.pi; e = 1 if (q+k) % 2 else .82
        L = RIS if math.cos(a) > 0 else [l[::-1] for l in RIS]
        mapa(d, round(46+38*e*math.cos(a))-3, round(23+14*e*math.sin(a))-5, L, {'B': (255,206,40,255)})
    poe('grito', q, contorno(im), 46, 23)

# medo: exclamacao que treme
for q in range(2):
    im, d = novo(16, 26); x = 5+q
    d.polygon([(x,2),(x+5,2),(x+4,14),(x+1,14)], (255,226,92,255)); d.rectangle((x+1,18,x+4,21), (255,226,92,255)); d.line([(x+1,3),(x+1,12)], (255,250,206,255))
    poe('medo', q, contorno(im), 8, 24+CABECA-10)

# furia: duas setas para cima
for q in range(2):
    im, d = novo(20, 24)
    for k, c in ((0, (255,88,60,255)), (1, (214,44,44,255))):
        y = 4+k*8-q; d.line([(3,y+6),(9,y),(10,y),(16,y+6)], c, 1); d.line([(3,y+7),(9,y+1),(10,y+1),(16,y+7)], c, 1); d.line([(3,y+8),(9,y+2),(10,y+2),(16,y+8)], c, 1)
    poe('furia', q, contorno(im), 10, 22+CABECA-10)

# escudo que segura o golpe
for q in range(4):
    im, d = novo(38, 42); e = [2, 0, 0, 0][q]
    f = [(5+e,5+e),(19,2+e),(32-e,5+e),(32-e,21),(27,31),(19,38-e),(10,31),(5+e,21)]
    d.polygon(f, [(255,255,255,255),(176,206,236,255),(130,164,206,255),(130,164,206,255)][q])
    if q: d.polygon([(19,6),(28,8),(28,21),(24,28),(19,33)], [0,(214,232,250,255),(166,196,230,255),(166,196,230,255)][q]); d.line([(19,5),(19,34)], (84,108,150,255)); d.line([(8,17),(29,17)], (84,108,150,255))
    im = contorno(im)
    if q == 3:
        p = im.load()
        for y in range(42):
            for x in range(38):
                if (x//3+y//3) % 2: p[x, y] = (0,0,0,0)
    poe('escudo', q, im, 19, 21+38)

# poeira: branca, o jogo pinta
random.seed(9); bolas = [(random.uniform(-1,1), random.uniform(-.4,.25), random.uniform(5,9)) for _ in range(11)]
for q in range(5):
    im, d = novo(96, 52)
    for x, y, r in bolas:
        k = [.35, .65, .85, .97, 1][q]; r *= [1, 1.1, .85, .55, .3][q]; X, Y = 48+x*38*k, 34+y*22*k-q*2
        d.ellipse((X-r,Y-r*.8,X+r,Y+r*.8), (206,206,206,255))
    for x, y, r in bolas:
        k = [.35, .65, .85, .97, 1][q]; r *= [1, 1.1, .85, .55, .3][q]; X, Y = 48+x*38*k, 34+y*22*k-q*2
        if r > 2: d.ellipse((X-r*.7,Y-r*.7,X+r*.4,Y+r*.2), (255,255,255,255))
    poe('poeira', q, contorno(im, (120,120,120,255)), 48, 38)

# gelo: cristais que prendem os pes da tropa
AZ = [(84,150,214,255), (150,208,246,255), (226,246,255,255)]
def cristal(d, x, y, w, h):
    d.polygon([(x-w,y),(x-w,y-h*.55),(x,y-h),(x,y)], AZ[1]); d.polygon([(x,y),(x,y-h),(x+w,y-h*.6),(x+w,y)], AZ[0]); d.line([(x-w+1,y-1),(x-w+1,y-h*.5)], AZ[2])
im, d = novo(64, 46)
for x, y, w, h in ((20,30,4,18),(44,30,4,20),(32,28,5,14),(11,36,4,17),(53,36,4,15),(23,41,5,22),(41,41,5,25),(32,43,4,13)): cristal(d, x, y, w, h)
poe('gelo', 0, contorno(im, (34,62,112,255)), 32, 36)

# raiz: raizes enroladas nos pes
im, d = novo(68, 44); random.seed(6)
for k in range(9):
    x = 8+k*6.5; y = 34+3*math.sin(k*2.1); alt = 10+(k*7 % 11); v = 1 if k % 2 else -1
    pts = [(x,y),(x+v*3,y-alt*.4),(x-v*2,y-alt*.75),(x+v*4,y-alt)]
    d.line(pts, (92,62,38,255), 4); d.line([(a-1,b) for a, b in pts], (146,102,60,255), 1)
    if k % 3 == 0: d.rectangle((x+v*4-2,y-alt-3,x+v*4+1,y-alt), (112,186,70,255))
d.arc((6,26,62,42), 0, 360, (92,62,38,255), 3); poe('raiz', 0, contorno(im), 34, 34)

# neve: flocos rodando em volta da torre congelada
FLO = ['...W...', '.W.W.W.', '..WWW..', 'WWWBWWW', '..WWW..', '.W.W.W.', '...W...']
for q in range(4):
    im, d = novo(92, 46); pts = [(q/4+k)/5*2*math.pi for k in range(5)]
    for a in sorted(pts, key=math.sin): mapa(d, round(46+38*math.cos(a))-3, round(23+15*math.sin(a))-3, FLO, {'W': (236,250,255,255), 'B': (130,196,244,255)})
    poe('neve', q, contorno(im, (52,92,150,255)), 46, 23)

# sono: tres Z subindo
ZZ = [['ZZZZ', '..Z.', '.Z..', 'ZZZZ'], ['ZZZZZZ', '....Z.', '...Z..', '..Z...', '.Z....', 'ZZZZZZ'], ['ZZZZZZZZ', 'ZZZZZZZZ', '.....ZZ.', '....ZZ..', '...ZZ...', '..ZZ....', 'ZZZZZZZZ', 'ZZZZZZZZ']]
for q in range(4):
    im, d = novo(44, 40); o = [0, 1, 2, 1][q]
    for (x, y), z in zip(((6,29),(14+o,18),(25-o,5)), ZZ): mapa(d, x, y-o//2, z, {'Z': (214,176,255,255)})
    poe('sono', q, contorno(im, (74,44,120,255)), 22, 38+CABECA-10)

# corvos: quatro, rodando em volta do alto da torre. Recortados do ataque do Rei Espantalho: direita (asa alta, baixa) e esquerda
CORVO = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'corvo.png'))
for q in range(8):
    im, d = novo(184, 124); pts = [((q/8+k)/4*2*math.pi, k) for k in range(4)]
    for a, k in sorted(pts, key=lambda p: math.sin(p[0])):
        c = CORVO.crop(((i := 2*(math.sin(a) > 0) + (q//2+k) % 2)*56, 0, i*56+56, 64))  # na frente voa para a esquerda
        im.paste(c, (round(92+62*math.cos(a))-28, round(62+24*math.sin(a)+6*(k % 2))-32), c)
    poe('corvos', q, contorno(im, (186,176,226,255)), 92, 62+124)

# folha
L = 512; x = y = alto = 0; lugares = []
for n, im, px, py in quadros:
    if x+im.width > L: x, y, alto = 0, y+alto+2, 0
    lugares.append((x, y)); x += im.width+2; alto = max(alto, im.height)
folha = Image.new('RGBA', (L, y+alto))
for (n, im, px, py), p in zip(quadros, lugares): folha.paste(im, p)
assert {i for i, n in enumerate(folha.getchannel('A').histogram()) if n} <= {0, 255}, 'pixel meio transparente'
saida = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../TD/Assets/Resources/Efeitos/estados')
folha.save(saida+'.png')
json.dump({'pixelsPorUnidade': 32, 'sprites': [dict(nome=n, x=p[0], y=p[1], w=im.width, h=im.height, pivoX=float(px), pivoY=float(py)) for (n, im, px, py), p in zip(quadros, lugares)]}, open(saida+'.json', 'w'))
print(folha.size, len(quadros))
