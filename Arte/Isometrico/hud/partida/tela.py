"""tela do goblin com as pecas da outra IA"""
import sys
from corta import *
from PIL import ImageDraw,ImageFont
F=lambda n:ImageFont.truetype(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/../../../../TD/Assets/Resources/Hud/Fonte/Jersey10.ttf',n)
E=.66; esc=lambda n,e=E:reduz(P[n],round(P[n].width*e),round(P[n].height*e))
CANTO=dict(goblin=(94,86),elfo=(130,62),humano=(60,58),anao=(60,58)); OU='#ffd968'
TEMA=dict(goblin=('#f6ead0','#d8b48c','#1c0f0c','#33221e','#4a3028','#38241f'),humano=('#f4f0e4','#a8bce8','#080c18','#222a40','#24304e','#0c1220'),elfo=('#f4f6e8','#9cd0b8','#04100e','#1c3a34','#1e463c','#081c18'),anao=('#f6ece0','#d8a488','#0c0a0a','#383030','#4a3830','#141110'))
COR=dict(Humano='#4a689c',Goblin='#4c6a3c',Elfo='#2f7468',Anao='#4a5266'); cor=lambda n:'#7a5038' if n in('Goblin','ChefeGoblin') else next((v for k,v in COR.items() if n.startswith(k)),'#8a78a4')
TROPA=dict(goblin=[('GoblinLanceiro',100),('GoblinFeiticeiro',110),('GoblinGuerreiro',130),('GoblinMineiro',75)],humano=[('HumanoArqueiro',100),('HumanoFeiticeiro',110),('HumanoGuerreiro',130),('HumanoMineiro',75)],elfo=[('ElfoAssassino',100),('ElfoMago',110),(None,0),('ElfoMineiro',75)],anao=[('AnaoGuerreiro',130),(None,0),(None,0),('AnaoMineiro',75)])
INIM=dict(goblin=[('HumanoGuerreiro',6,'ferro'),('AnaoGuerreiro',4,'forja'),('Aranha',5,'casco')],humano=[('GoblinLanceiro',7,'couro'),('ElfoAssassino',4,'manto'),('Golem',2,'pedra')],elfo=[('HumanoGuerreiro',6,'ferro'),('Goblin',5,'couro'),('Golem',2,'pedra')],anao=[('ElfoMago',4,'manto'),('ChefeGoblin',1,'couro'),('Aranha',5,'casco')]); VD=('#a8ec6a','#5cc23c','#2f8a34'); XP=('#d8b8ff','#9a6ae0','#6440a8')
def nove(i,w,h,cx,cy):
    """estica pelo meio repetindo a tira espelhada, sem deformar os cantos"""
    a=np.array(i)
    def eixo(a,n,c):
        m=a[c:-c]; k=n-2*c; r=[]; f=m
        while sum(len(x) for x in r)<k: r.append(f); f=f[::-1]
        return np.concatenate([a[:c],np.concatenate(r)[:k],a[-c:]])
    a=eixo(a,h,cy); return Image.fromarray(eixo(a.swapaxes(0,1),w,cx).swapaxes(0,1).copy())
def monta(r,torre=False):
    fundo=f'../../unity/fundo/{r.capitalize()}_0230.jpg'; C1,C2,ES,FB,PL,VZ=TEMA[r]; LG=esc('longo_'+r); CX,CY=[round(v*E) for v in CANTO[r]]; OX,OY=[round(v*E) for v in SOBRA[r]]
    o=Image.open(fundo).convert('RGBA'); g=ImageDraw.Draw(o); g.fontmode='1'
    def t(x,y,s,n=30,c=C1,a='lm'):
        for i,j in((-2,0),(2,0),(0,-2),(0,2),(0,3)): g.text((x+i,y+j),str(s),font=F(n),fill=ES,anchor=a)
        g.text((x,y),str(s),font=F(n),fill=c,anchor=a)
    def cola(i,x,y): o.alpha_composite(i,(max(0,round(x-i.width/2)),max(0,round(y-i.height/2))))
    def painel(x0,y0,x1,y1): o.alpha_composite(nove(LG,x1-x0+2*OX,y1-y0+2*OY,CX,CY),(x0-OX,y0-OY))
    def barra(x,y,w,h,f,c):
        g.rectangle((x-2,y-2,x+w+1,y+h+1),fill=ES); g.rectangle((x,y,x+w-1,y+h-1),fill=FB); v=round(w*f); g.rectangle((x,y,x+v-1,y+h-1),fill=c[1]); g.rectangle((x,y,x+v-1,y+h//3),fill=c[0]); g.rectangle((x,y+h-max(1,h//5),x+v-1,y+h-1),fill=c[2])
    def casa(x,y,l,cor=None,s=None,ic=0,sel=False):
        q=P[('sel_' if sel else 'slot_')+r]; k=l/135; q=reduz(q,round(q.width*k),round(q.height*k)); a=np.array(q)
        if cor:                                            # pinta so o miolo, mantendo a sombra da borda
            m=a.astype(int); lum=m[...,:3].sum(2); z=np.zeros(lum.shape,bool); d=round(l*.17); z[d:-d,d:-d]=True; z&=(lum<250)&(m[...,3]>0); a[z,:3]=[int(cor[i:i+2],16) for i in(1,3,5)]
        cola(Image.fromarray(a),x,y); s and cola(simb(s,ic or round(l*.60)),x,y)
    def preco(x,y,v): m=simb('moeda',20); w=20+5+g.textlength(str(v),font=F(26)); o.alpha_composite(m,(round(x-w/2),y-10)); t(round(x-w/2)+25,y,v,26,OU)
    # castelo
    painel(96,24,446,138); cola(esc('brasao_'+r,.50),70,84); t(150,62,'Castelo',26,C2); t(420,61,'820/1000',30,C1,'rm'); barra(152,78,266,14,.82,VD); t(150,109,'Nv 7',22,C2); barra(198,106,220,6,.45,XP)
    painel(490,24,668,138); cola(simb('moeda',46),540,81); t(572,82,'340',42,OU)
    # onda
    painel(712,24,1330,138); t(740,63,'Onda 3/8',36); cola(simb('ampulheta',30),752,100); t(772,101,'Começa em 12 s',24,C2)
    for x,(n,q,a) in zip((966,1090,1214),INIM[r]): casa(x,81,82,cor(n),n,45); t(x+64,62,'x%d'%q,30,C1,'mm'); cola(simb('arm_'+a,32),x+64,97)
    painel(1636,24,1896,138)
    for x,n in zip((1690,1766,1842),('rapido_'+r,'livro','pausa_'+r)): casa(x,81,72,VZ,n,38)
    # herois
    painel(24,906,322,1060)
    for i,x in enumerate((86,173,260)): casa(x,970,84,'#5a4668' if i==0 else VZ,'Pirata' if i==0 else None,47); i and t(x,969,'+',44,C2,'mm')
    barra(54,1026,64,9,.9,VD)
    # obra
    for x in(494,1408): cola(reduz(P['torre_'+r],round(P['torre_'+r].width*.55),round(P['torre_'+r].height*.55)),x,982)
    painel(541,906,1361,1060); SL=[614,702,790,907,995,1083,1171,1288]
    for k,(x,(n,v,c)) in enumerate(zip(SL,(('torre_besta',60,'#56607c'),('torre_fogo',90,'#56607c'),('torre_veneno',90,'#56607c'),*[(n,v,cor(n) if n else VZ) for n,v in TROPA[r]],('tenda_'+r,200,'#56607c')))): casa(x,970,84,c,n or 'cadeado',47 if n else 38,torre and k==1); n and preco(x,1029,v); g.rectangle((x-9,918,x+8,937),fill=ES); g.rectangle((x-7,920,x+6,935),fill=PL); g.text((x+1,928),str(k+1),font=F(20),fill=C1,anchor='mm')
    dv=reduz(P['divisa_'+r],16,130)
    for x in(848,1230): cola(dv,x,983)
    # reliquias
    painel(1474,938,1896,1060)
    for i,x in enumerate((1533,1609,1685,1761,1837)): casa(x,999,74,'#66587c' if i<3 else VZ,('reliq_carvao','reliq_olho','reliq_bussola')[i] if i<3 else None,41)
    cola(simb('seta',46),36,420); cola(simb('Esqueleto',44),36,374); t(64,421,'12 s',26,'#ffd0a0')
    if torre:
        X,Y=905,712; e=Image.new('RGBA',o.size); d=ImageDraw.Draw(e); d.ellipse((X-250,Y-125,X+250,Y+125),fill=(255,170,60,46)); [d.arc((X-250,Y-125,X+250,Y+125),k,k+7,fill=(255,224,150,255),width=3) for k in range(0,360,12)]; o.alpha_composite(e)
        w=Image.open('../hud3d/h_torres.png').crop((160*(3*['goblin','humano','elfo','anao'].index(r)+1),0,160*(3*['goblin','humano','elfo','anao'].index(r)+1)+160,170)); w=ap(w); o.alpha_composite(w,(X-w.width//2,Y+24-w.height))
        painel(452,732,884,872); t(484,768,'Torre de Fogo',34); cola(simb('moeda',22),812,769); t(828,770,'90',30,OU)
        for y,s,q,k,z in((806,'Forte contra','couro','#a8ec6a','couro (goblins)'),(840,'Fraca contra','forja','#ff8a70','forja (anões)')): t(484,y,s,26,k); cola(simb('arm_'+q,28),630,y); t(652,y,z,26)
        painel(110,360,500,700); x=146; t(x,400,'Torre de Fogo',34); t(x,434,'Nível 1',26,C2)
        for i in range(3): g.rectangle((x+76+30*i,426,x+98+30*i,442),fill=ES); g.rectangle((x+78+30*i,428,x+96+30*i,440),fill=OU if i==0 else PL)
        for i,(a,b,n) in enumerate((('Dano','12','16'),('Alcance','5,0','5,5'),('Queima','2 s','3 s'))): y=476+34*i; t(x,y,a,28,C2); t(x+170,y,b,28); t(x+226,y,'> '+n,28,'#a8ec6a')
        t(x,582,'Alvo',28,C2); t(x+110,582,'Primeiro da fila',28)
        bt=nove(esc('botao_'+r,.6),164,66,28,24)
        for bx,s,v in((222,'Melhorar',120),(394,'Vender',45)): cola(bt,bx,644); t(bx,631,s,28,C1,'mm'); preco(bx,657,v)
    return o.convert('RGB')
if __name__=='__main__':
    R=('goblin','humano','elfo','anao'); o=Image.new('RGB',(1920,1320))
    for i,r in enumerate(R): f=monta(r); f.save(r+'.png'); monta(r,True).save(r+' torre.png'); o.paste(f.crop((0,0,1920,155)),(0,330*i)); o.paste(f.crop((0,890,1920,1062)),(0,330*i+155))
    o.save('quatro.png')
