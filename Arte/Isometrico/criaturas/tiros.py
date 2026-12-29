"""Tiros das criaturas: bloco de gelo do Yeti, pocao da Bruxa e ferrao da Vespa. Ponta para cima. python tiros.py -> TD/Assets/Sprites/Isometrico"""
import os
from PIL import Image
S = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../TD/Assets/Sprites/Isometrico/')
C = dict(o=(30,40,74), a=(74,132,200), b=(130,190,238), c=(196,232,252), w=(255,255,255), v=(38,96,40), g=(84,176,58), l=(170,232,96), r=(122,78,44), k=(36,24,30), y=(236,178,52), n=(150,92,30))
D = dict(
BlocoDeGelo=['.....oooooo.....','...oobbbbccoo...','..obbccccwwbbo..','.obbcwwwccbbbao.','.obccwwcbbbbaao.','obbcwccbbbbbaaao','obccwcbbbcbbaaao','obccccbbccbaaaao','obbccbbbcbbaabao','obbbbbbbbbaabbao','.obbabbbbaaaaao.','.oabaaabaaaaaao.','..oaaaaaaaaaoo..','...ooaaaaaoo....','.....ooooo......'],
Pocao=['....kkkk....','....krrk....','....krrk....','...kccck....','....kcck....','....kcck....','...kkcckk...','..kgcccggk..','.kgllllggvk.','.kglwllggvk.','kglwwlgggvvk','kgllllgglgvk','kggllgggggvk','.kgggglggvk.','.kvggggvvvk.','..kkvvvvkk..','....kkkk....'],
Ferrao=['..k..','..k..','.kyk.','.kyk.','.kyk.','kywyk','kyynk','kyynk','kynnk','.knk.','.kkk.'])
for n, L in D.items():
    w = max(map(len, L)); im = Image.new('RGBA', (w, len(L)))
    for y, l in enumerate(L):
        for x, c in enumerate(l):
            if c != '.': im.putpixel((x, y), C[c]+(255,))
    im.save(S+n+'.png')
