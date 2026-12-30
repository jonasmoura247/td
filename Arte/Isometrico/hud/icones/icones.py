"""88 ícones de habilidade: 52 x 52, para usar em dobro (104). icones.py <pasta de saída>"""
import os,sys,math,numpy as np
from PIL import Image,ImageDraw
D=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[D,D+'/../partida']
from pecas import *; import corta,simbolos_criaturas as sc,simbolos_anao as sa
T=52; SIMB=corta.P
def luzp(i,r):                                                        # troca a cor pela paleta, mantendo claro e escuro
    a=np.array(i).astype(float); l=a[...,:3]@[.3,.59,.11]; v=l[a[...,3]>0]; lo,hi=np.percentile(v,3),np.percentile(v,97); q=np.clip((l-lo)/(hi-lo+1)*len(r),0,len(r)-1).astype(int); a[...,:3]=r[q]; return Image.fromarray(a.astype(np.uint8))
BRANCO=R('6a7898 98a8c4 c8d4e4 f0f4fa ffffff'); ESPIRITO=R('1c3c64 2c78a4 50bcd0 a0f0e8 ffffff'); COBRE=R('4a2018 8a4028 c06c40 e8a468 ffdca8')
criatura=lambda n:Image.fromarray(np.pad(sc.reduz(Image.open(sc.F+n+'.png').convert('RGBA').crop((sc.R[n][0],sc.R[n][1],sc.R[n][0]+sc.R[n][2],sc.R[n][1]+sc.R[n][2])),sc.R[n][2]),0))
X=dict(PC,canhao=sa.tela(141,sa.canhao),bacamarte=sa.tela(141,sa.bacamarte),ent=criatura('ent'),lobo=luzp(SIMB['Lobo'],ESPIRITO),asa=luzp(SIMB['Harpia'],BRANCO),goblin_r=luzp(SIMB['Goblin'],SANGUE),caveira_v=luzp(SIMB['Esqueleto'],VENENO),
 seta_r=seta(SANGUE),bandeira_b=bandeira(BRANCO,0),elmo_c=luzp(PC['elmo'],COBRE),cajado_f=luzp(SIMB['HumanoFeiticeiro'],AGUA),torre_m=luzp(PC['torre'],PAU),capuz_f=capuz(ESPIRITO,FOGO),espada=SIMB['GoblinGuerreiro'],**{k:v for k,v in SIMB.items() if k not in PC})
def camada(n,s,x=26,y=26,r=0,m=0):
    i=X[n].convert('RGBA')
    if m: i=i.transpose(Image.FLIP_LEFT_RIGHT)
    if r: i=corta.ap(i.rotate(-r,expand=True,resample=Image.NEAREST))
    e=(s-2)/max(i.size); w,h=max(1,round(i.width*e)),max(1,round(i.height*e)); i=corta.reduz(i,w,h,.2 if n=='HumanoArqueiro' else .38); a=np.zeros((T,T,4),np.uint8); q=Image.fromarray(a); q.paste(i,(round(x-w/2),round(y-h/2))); a=np.array(q)
    f=a[...,3]>0; v=np.pad(f,1); c=(v[2:,1:-1]|v[:-2,1:-1]|v[1:-1,2:]|v[1:-1,:-2])&~f; a[c]=(16,10,18,255); return Image.fromarray(a)
RACA=dict(goblin=R('1c1410 4a3424 7c5a38 b48c58'),humano=R('10141e 3a4660 7888a8 c4d0e4'),elfo=R('0e1c14 2c5438 5c9464 b4dc98'),anao=R('1c1210 54301e 9c5c34 e09c60')); DOURADO=R('301804 a0600c f0b428 fff4a4')
def fundo(cor,tipo,raca):
    """placa escura com luz do caminho; tipo 0 comum, 1 final, 2 poder"""
    a=np.zeros((T,T,4),np.uint8); y,x=np.mgrid[0:T,0:T]-(T-1)/2; c=np.array(cor,float); d=np.hypot(x,y)/36; k=np.clip((d+((x+y).astype(int)%2)*.05)*5,0,4).astype(int); a[...,:3]=np.array([c*f+np.array((10,8,12))*(1-f) for f in(.62,.5,.38,.26,.16)])[k]; a[...,3]=255
    b=np.maximum(abs(x),abs(y)); g=abs(x)+abs(y)-(40 if tipo==2 else 49); b=np.maximum(b,g+T/2-.5) if tipo<2 else np.maximum(b,g+T/2-.5); m=DOURADO if tipo else RACA[raca]; L_=T/2-.5
    luz_=(x+y)<0
    for e,f in((0,0),(1,2),(2,1),(3,0)): z=(b>L_-e-1)&(b<=L_-e); a[z,:3]=m[f]; e==1 and a.__setitem__((z&luz_,slice(0,3)),m[3])
    a[b>L_]=0
    if tipo==1:                                                       # cantos com pedra na cor do caminho
        for sx in(0,1):
            for sy in(0,1):
                for i in range(6):
                    for j in range(6-i): p=(T-1-j-1 if sy else j+1,T-1-i-1 if sx else i+1); a[p]=(*(m[0] if i+j==5 else m[2] if i+j>2 else np.minimum(255,c*1.5+60)),255)
    return Image.fromarray(a),b<=L_-3.5
C=dict(ver=(84,130,50),fogo=(190,80,24),our=(170,120,28),azul=(52,92,170),verm=(160,44,44),luz=(150,120,60),ven=(56,120,132),flo=(48,120,56),som=(104,56,150),pol=(176,76,34),forj=(150,96,60),mina=(140,110,60))
I=dict(
goblin=[('Matilha','ver',[('Bando',[('Goblin',42,24,19),('moeda',22,38,37)]),('Empurra-empurra',[('Goblin',29,15,33),('Goblin',29,37,33),('impacto',24,26,16)]),('Correria',[('linhas',26,14,27),('bota',36,31,26)]),('Mais um',[('Goblin',42,25,20),('mais',21,38,37)]),('Raiva',[('chama',40,26,21),('goblin_r',42,26,34)]),('Horda',[('Goblin',20,12,14),('Goblin',20,40,14),('Goblin',24,26,17),('Goblin',26,14,33),('Goblin',26,38,33),('Goblin',26,26,40)])]),
 ('Veneno e fogo','fogo',[('Gosma grossa',[('gota_veneno',40,21,25),('ampulheta',26,38,34)]),('Pavio curto',[('dinamite',42)]),('Barril furado',[('barril_furado',43,26,26)]),('Boca suja',[('GoblinLanceiro',42,24,26),('gota_veneno',19,39,36),('gota_veneno',12,29,41)]),('Estouro maior',[('explosao',46),('bala',18)]),('Tudo explode',[('explosao_v',47),('caveira_v',27)])]),
 ('Trapaça','our',[('Mão leve',[('mao',38,22,29),('moeda',22,36,15)]),('Sucata',[('engrenagem',36,22,23),('moeda',22,37,37)]),('Armadilha',[('armadilha',44)]),('Fuga',[('fumaca',32,18,33),('bota',32,32,21,-18)]),('Suborno',[('bandeira_b',40,24,24),('moeda',22,37,37)]),('Saqueador',[('saco',38,29,25),('espada',36,21,30)])]),
 ('Poderes','fogo',[('Chuva de bombas',[('bomba',24,16,14),('bomba',24,37,21),('bomba',24,20,37)]),('Poça de gosma',[('poca_veneno',42,26,33),('gota_veneno',20,26,16)]),('Grito da horda',[('Goblin',34,20,27),('ondas',26,40,27)]),('Túnel',[('tunel',40),('Goblin',19,26,33)])])],
humano=[('Muralha','azul',[('Escudo firme',[('escudo',43)]),('Lado a lado',[('elmo',25,14,19),('elmo',25,38,19),('escudo',29,26,32)]),('Pedra boa',[('torre',39,22,25),('coracao',22,38,36)]),('Segura',[('escudo',36,17,26),('seta_r',17,39,15,-90),('seta_r',17,39,37,-90)]),('Revide',[('volta',44),('adaga',32,26,26,45)]),('Parede viva',[('muro',44,26,23),('elmo',28,26,34)])]),
 ('Arqueiros','verm',[('Mira',[('alvo',44)]),('Corda nova',[('HumanoArqueiro',43)]),('Ponta de ferro',[('ponta',42,26,26,45)]),('Flecha dupla',[('flecha',37,21,21,45),('flecha',37,31,31,45)]),('Flecha incendiária',[('flecha',40,22,30,45),('chama',30,35,18)]),('Atirador de elite',[('alvo_o',45),('estrela',29,26,25)])]),
 ('Fé e magia','luz',[('Bênção',[('luz',47),('coracao',29)]),('Faísca',[('HumanoFeiticeiro',42,23,27),('raio',25,38,33)]),('Luz',[('luz',47),('Esqueleto',25,37,36)]),('Eco',[('cajado_f',36,18,20),('HumanoFeiticeiro',38,31,30)]),('Coragem',[('bandeira',42)]),('Milagre',[('luz',46,26,24),('asa',22,38,26),('asa',22,14,26,0,1),('elmo',26,26,30)])]),
 ('Poderes','azul',[('Reforços',[('HumanoGuerreiro',38,24,23),('mais',20,37,36)]),('Chuva de flechas',[('flecha',30,15,20,200),('flecha',30,37,20,200),('flecha',30,27,31,200)]),('Cura em área',[('anel',40,26,37),('mais',26,26,24),('mais',13,40,18),('mais',13,12,20)]),('Muro de escudos',[('estrada',43,26,34),('escudo',23,14,21),('escudo',23,38,33),('escudo',23,26,27)])])],
elfo=[('Vento e flecha','ven',[('Leveza',[('linhas',24,14,33,-45),('flecha_e',40,29,23,45)]),('Flecha curva',[('flecha_curva',34,20,22),('alvo',20,38,36)]),('Brisa',[('vento',43)]),('Olho de águia',[('olho',45)]),('Redemoinho',[('ElfoMago',42,20,26),('tornado',28,37,34)]),('Tempestade',[('nuvem',38,26,14),('tornado',32,26,32),('flecha_e',26,11,33,200),('flecha_e',26,41,33,160)])]),
 ('Natureza','flo',[('Raízes',[('raiz',43)]),('Seiva',[('folha',36,21,23),('gota_seiva',26,37,34)]),('Espinhos',[('espinho',43)]),('Orvalho',[('folha',38,27,23),('gota_agua',24,16,35),('gota_agua',14,37,39)]),('Geada',[('ElfoMago',42,21,27),('floco',28,36,33)]),('Floresta desperta',[('ent',44)])]),
 ('Sombra','som',[('Passo leve',[('asa',30,17,20,0,1),('bota_s',32,31,30)]),('Lâmina fina',[('adaga',42,27,24,45),('gota_sangue',21,15,36)]),('Emboscada',[('elmo',31,18,29),('adaga',36,33,19,-125)]),('Marca',[('alvo_r',45),('Esqueleto',25)]),('Sumiço',[('capuz',34,26,19),('fumaca',36,26,38)]),('Fantasma',[('capuz',30,14,21),('capuz',30,38,21),('capuz_f',36,26,29)])]),
 ('Poderes','ven',[('Tornado',[('estrada',42,26,37),('tornado',37,26,23)]),('Raízes na estrada',[('estrada',43,26,35),('raiz',34,26,23)]),('Chuva de orvalho',[('nuvem',38,26,17),('gota_agua',17,14,35),('gota_agua',17,38,35),('gota_agua',17,26,39)]),('Lobo espiritual',[('lobo',40)])])],
anao=[('Pólvora','pol',[('Carga extra',[('barril',40,20,25),('bomba',27,36,33)]),('Chumbo grosso',[('bacamarte',35,20,31),('bala',11,34,9),('bala',11,42,17),('bala',11,43,7)]),('Estilhaço',[('estilhaco',46),('bala',17)]),('Recarga',[('volta',44),('bala',22)]),('Balas de brasa',[('chama',36,20,23,45),('bala_brasa',24,33,33)]),('Fogo pesado',[('explosao',46,29,23),('canhao',37,22,31)])]),
 ('Forja','forj',[('Aço bom',[('elmo_c',42)]),('Reparo',[('torre',38,21,24),('AnaoGuerreiro',30,35,34)]),('Desconto',[('moeda',37,22,22),('seta',24,38,36,180)]),('Reforço',[('torre',38,21,24),('escudo_f',26,37,34)]),('Martelada',[('impacto',34,33,17),('AnaoGuerreiro',37,22,30)]),('Obra-prima',[('luz',46,26,22),('bigorna',37,26,34),('estrela',25,26,15)])]),
 ('Mina','mina',[('Picareta nova',[('AnaoMineiro',43)]),('Carrinho',[('carrinho',43)]),('Veio rico',[('veio',43)]),('Óleo da terra',[('poca_oleo',42,26,36),('gota_oleo',28,26,18)]),('Cerveja',[('caneca',42)]),('Febre do ouro',[('chama',44,26,22),('moeda',22,16,35),('moeda',22,36,35),('moeda',22,26,31)])]),
 ('Poderes','pol',[('Bombardeio',[('chama',20,19,13,25),('chama',20,40,17,25),('chama',20,28,30,25),('bala',15,15,20),('bala',15,36,24),('bala',15,24,37)]),('Torre provisória',[('torre_m',38,21,25),('ampulheta',26,37,33)]),('Terremoto',[('chao',43,26,28),('impacto',17,26,14)]),('Barril de óleo',[('estrada',43,26,34),('poca_oleo',25,33,37),('barril',30,21,23)])])])
def icone(raca,cor,tipo,camadas):
    f,dentro=fundo(C[cor],tipo,raca); t=Image.new('RGBA',(T,T))
    for c in camadas: t.alpha_composite(camada(*c))
    a=np.array(t); a[~dentro]=0; f.alpha_composite(Image.fromarray(a)); return f
def todos():
    for r,cam in I.items():
        for c,(nome,cor,L_) in enumerate(cam):
            for k,(h,s) in enumerate(L_): yield r,nome,k,h,icone(r,cor,2 if c==3 else 1 if k==5 else 0,s)
def folha(r,itens):
    """folha para aprovar: ícones no tamanho do menu, com nomes"""
    from PIL import ImageFont; F=lambda s:ImageFont.truetype(D+'/../../../../TD/Assets/Resources/Hud/Fonte/Jersey10.ttf',s)
    W,H=1290,1000; o=Image.new('RGB',(W,H),(24,20,26)); d=ImageDraw.Draw(o); d.text((40,20),dict(goblin='GOBLIN',humano='HUMANO',elfo='ELFO',anao='ANÃO')[r],font=F(64),fill=(255,214,110)); y=100; ult=None; x0=0
    for _,cam,k,h,i in itens:
        if cam!=ult: ult=cam; d.text((40,y),cam.upper()+('  (na batalha)' if cam=='Poderes' else ''),font=F(36),fill=(210,200,190)); y+=46; y_=y; y+=176
        x=40+k*204; o.paste(i.resize((104,104),0),(x+44,y_),i.resize((104,104),0)); d.text((x+96,y_+124),h,font=F(27),fill=(255,220,120) if k==5 and cam!='Poderes' else (240,234,226),anchor='mm')
    return o.crop((0,0,W,y+6))
if __name__=='__main__':
    S=sys.argv[1]; os.makedirs(S,exist_ok=True); L_=list(todos()); assert len(L_)==88 and len({(r,h) for r,_,_,h,_ in L_})==88
    for r,_,_,h,i in L_: assert i.size==(T,T) and set(np.unique(np.array(i)[...,3]))<={0,255},h
    F_=[folha(r,[q for q in L_ if q[0]==r]) for r in I]
    for r,f in zip(I,F_): f.save(f'{S}/icones_{r}.png')
