"""gera os PNGs que o jogo usa: molduras prontas por raca, quadrinhos e simbolos no tamanho exato (1920x1080)"""
import sys,os
from tela import *
D=os.path.dirname(os.path.abspath(__file__))+'/../../../../TD/Assets/Resources/Hud/'; os.makedirs(D,exist_ok=True)
REC=dict(castelo=(0,0,470,162),ouro=(470,0,690,162),onda=(690,0,1356,162),comandos=(1612,0,1920,162),herois=(0,880,350,1080),obra=(440,876,1462,1080),reliquias=(1446,912,1920,1080))
RACAS=('goblin','humano','elfo','anao')
def quadro(r,l,sel=False): q=P[('sel_' if sel else 'slot_')+r]; k=l/135; return reduz(q,round(q.width*k/2)*2,round(q.height*k/2)*2)
def miolo(q,l,cor):
    a=np.array(q); m=a.astype(int); z=np.zeros(a.shape[:2],bool); d=round(l*.17); z[d:-d,d:-d]=True; z&=(m[...,:3].sum(2)<250)&(m[...,3]>0); return a,z
for r in RACAS:
    VZ=TEMA[r][5]; LG=esc('longo_'+r); CX_,CY_=[round(v*E) for v in CANTO[r]]; OX,OY=[round(v*E) for v in SOBRA[r]]
    o=Image.new('RGBA',(1920,1080)); cola=lambda i,x,y: o.alpha_composite(i,(max(0,round(x-i.width/2)),max(0,round(y-i.height/2))))
    def painel(x0,y0,x1,y1): o.alpha_composite(nove(LG,x1-x0+2*OX,y1-y0+2*OY,CX_,CY_),(x0-OX,y0-OY))
    def casa(x,y,l): a,z=miolo(quadro(r,l),l,VZ); a[z,:3]=[int(VZ[i:i+2],16) for i in(1,3,5)]; cola(Image.fromarray(a),x,y)
    for x in(494,1408): t=P['torre_'+r]; cola(reduz(t,round(t.width*.55),round(t.height*.55)),x,982)
    for b in((96,24,446,138),(490,24,668,138),(712,24,1330,138),(1636,24,1896,138),(24,906,322,1060),(541,906,1361,1060),(1474,938,1896,1060)): painel(*b)
    cola(esc('brasao_'+r,.50),70,84)
    for x in(1690,1766,1842): casa(x,81,72)
    for x in(86,173,260): casa(x,970,84)
    for x in(614,702,790,907,995,1083,1171,1288): casa(x,970,84)
    for x in(848,1230): cola(reduz(P['divisa_'+r],16,130),x,983)
    for x in(1533,1609,1685,1761,1837): casa(x,999,76)
    for n,b in REC.items(): o.crop(b).save(f'{D}{n}_{r}.png')
    for l in(84,76):
        q=quadro(r,l); a,z=miolo(q,l,VZ); w=np.zeros_like(a); w[z]=255; Image.fromarray(w).save(f'{D}miolo{l}_{r}.png')
        if l==76: a[z,:3]=[int(VZ[i:i+2],16) for i in(1,3,5)]; Image.fromarray(a).save(f'{D}casa76_{r}.png')
    s=np.array(quadro(r,84,True)); _,z=miolo(Image.fromarray(s),84,VZ); s[z]=0; Image.fromarray(s).save(f'{D}selecionado_{r}.png')
    nove(LG,440+2*OX,420+2*OY,CX_,CY_).save(f'{D}pausa_painel_{r}.png'); nove(esc('botao_'+r,.66),300,72,31,26).save(f'{D}botao_{r}.png')
    for n in('rapido_'+r,'pausa_'+r): simb(n,38).save(f'{D}{n}.png')
    simb('tenda_'+r,46).save(f'{D}tenda_{r}.png')
simb('livro',38).save(D+'livro.png'); simb('cadeado',38).save(D+'cadeado.png'); simb('moeda',46).save(D+'moeda.png'); simb('moeda',20).save(D+'moeda_p.png'); simb('ampulheta',30).save(D+'ampulheta.png')
for n in A[:7]+['Pirata']+A[9:12]+B+['Goblin','ChefeGoblin']:
    for l in(46,41): simb(n,l).save(f'{D}{n}_{l}.png')
print(len(os.listdir(D)))
