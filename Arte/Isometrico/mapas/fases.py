"""rotas de cada fase (em pixels da tela 1920x1080) e o desenho do esquema. python fases.py -> esquema_natural.png e esquema_gelo.png
castelo = centro da base; todo caminho termina no portao (embaixo, a esquerda dele). gelo/agua = elipses (x,y,rx,ry). a forca dos inimigos sai de curva()"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D=(1618,569); M=(1010,600); E=(470,590); B=(1580,690); C2=(960,700); O=(500,690)       # direita, centro, esquerda e as versoes mais embaixo
NO=(520,440); N=(1040,420); NE=(1650,430); SE=(1670,750); SW=(580,740); C=(1050,610)
def rota(c,*p,k=1.): return [*p,(c[0]-368*k,c[1]+183*k),(c[0]-127,c[1]+64)]     # k menor = entra mais tarde na reta do portao
J=(985,612)
FASES=dict(natural=[
 ("Estrada em zigue-zague","O mapa que já está no jogo.",D,[rota(D,(-60,421),(420,186),(1010,478),(560,700),(980,890))],[]),
 ("Descida da serra","Entra por cima e dá duas voltas.",D,[rota(D,(860,60),(300,330),(1000,560),(640,740),(930,880))],[]),
 ("Volta do lago","A estrada contorna um lago.",D,[rota(D,(-60,700),(330,700),(480,330),(980,330),(1080,660))],[(700,540,190,95)]),
 ("Estrada curta","Menos voltas: chega mais rápido no castelo.",D,[rota(D,(-60,590),(620,280),(1090,640))],[(330,760,230,60)]),
 ("Bifurcação","O inimigo escolhe por qual lado vai.",D,[rota(D,(-60,520),(280,520),(660,270),(1070,560)),rota(D,(-60,520),(280,520),(640,800),(1000,830))],[]),
 ("Duas entradas","Dois lados, que se juntam cedo.",D,[rota(D,(-60,260),(640,600),(960,640)),rota(D,(-60,860),(640,600),(960,640))],[]),
 ("Duas pontes","Só se juntam na porta do castelo.",D,[rota(D,(-60,250),(330,230),(1080,640)),rota(D,(-60,650),(430,870))],[(560,560,85,640)]),
 ("Castelo no centro","Ataque pela esquerda e pela direita.",M,[rota(M,(-60,330),(330,540)),rota(M,(1980,520),(1480,790),(980,870))],[]),
 ("Três estradas","Três entradas e uma junção apertada.",D,[rota(D,(760,60),(690,330),(1000,600)),rota(D,(-60,520),(1000,600)),rota(D,(-60,860),(620,850),(1000,600))],[]),
 ("O cerco","Três entradas: por cima, pela direita e por baixo.",NO,[rota(NO,(1280,60),(1280,330),(860,480),(860,820),(230,830),k=.75),rota(NO,(1980,620),(1400,620),(1230,860),(860,820),(230,830),k=.75),rota(NO,(560,1140),(560,940),(230,830),k=.75)],[]),
 ],gelo=[
 ("Rio congelado","O mapa que você acabou de ver.",D,[rota(D,(-60,342),(180,222),J,),rota(D,(-60,635),(440,885),J)],[(650,390,120,150),(650,760,120,150)]),
 ("Castelo no oeste","Tudo ao contrário: eles vêm da direita.",E,[rota(E,(1980,260),(1130,340),(1330,640),(900,800),(300,880)),rota(E,(1980,860),(900,800),(300,880))],[(1420,850,260,70)]),
 ("Lago congelado","Uma estrada dá a volta inteira no castelo.",C,[rota(C,(1980,560),(1560,620),(1480,270),(480,270),(300,600),(420,850)),rota(C,(-60,900),(420,850))],[(420,480,260,150)]),
 ("Encruzilhada","As estradas se cruzam em cima do gelo.",D,[rota(D,(-60,250),(1020,820)),rota(D,(-60,850),(960,300),(1100,600))],[(480,540,230,120)]),
 ("Atalho de gelo","Vêm de baixo; o atalho corta o gelo.",NE,[rota(NE,(300,1140),(300,300),(900,300),(1000,640)),rota(NE,(300,1140),(300,820),(880,800),(1000,640))],[(600,810,230,90)]),
 ("Ilha no lago","A estrada abre em anel em volta do castelo.",C,[rota(C,(1500,60),(1450,280),(560,270),(330,560),(520,860)),rota(C,(1500,60),(1450,280),(1720,620),(1300,900),(700,920),(520,860))],[(400,430,230,150),(1560,800,300,120)]),
 ("Ladeira gelada","Duas descidas que se cruzam no gelo.",SE,[rota(SE,(380,60),(420,330),(1250,560),(1180,900),k=.8),rota(SE,(1220,60),(1180,330),(420,620),(560,920),k=.8)],[(830,450,300,110)]),
 ("Três geleiras","Sobem de baixo e da direita.",NE,[rota(NE,(420,1140),(420,820),(900,640)),rota(NE,(1060,1140),(1060,860),(900,640)),rota(NE,(1980,880),(1480,880),(1060,860),(900,640))],[(420,900,170,90),(1300,870,190,80)]),
 ("Quatro ventos","Quatro entradas em cruz, que se encontram no meio.",(1600,420),[rota((1600,420),(720,60),(760,620)),rota((1600,420),(-60,560),(760,620)),rota((1600,420),(840,1140),(760,620)),rota((1600,420),(1980,820),(1240,900),(760,620))],[(740,360,110,120),(330,590,190,80),(1240,860,230,80)]),
 ("Coração do inverno","Quatro entradas numa serpente só, e chefe.",NO,[rota(NO,(1980,240),(1000,260),(900,520),(1600,600),(1540,900),(700,900),(240,800),k=.75),rota(NO,(1980,720),(1580,700),(1540,900),(700,900),(240,800),k=.75),rota(NO,(1150,1140),(1100,900),(700,900),(240,800),k=.75),rota(NO,(-60,960),(240,800),k=.75)],[(1250,560,260,90),(1100,890,280,80)]),
 ],magma=[
 ("Rio de lava","A lava fecha uma ponte e abre a outra.",NE,[rota(NE,(-60,900),(280,900),(420,360),(900,330),(1080,640)),rota(NE,(-60,900),(280,900),(1240,900),(1240,640))],[(720,620,75,520)],dict(g=.3,pontes=[(0,680,345,"abre"),(1,720,900,"fecha")])),
 ("Caldeira","Sobe e dá a volta na cratera, por um lado ou por outro.",NO,[rota(NO,(1340,1140),(1340,880),(1700,600),(1340,310),(960,600),(640,880),(230,830),k=.75),rota(NO,(1340,1140),(1340,880),(960,600),(640,880),(230,830),k=.75)],[(1340,600,190,120)],dict(g=.35,pontes=[(0,1520,450,"abre"),(1,1150,740,"fecha")])),
 ("Forja antiga","Duas estradas e uma travessa no meio.",NO,[rota(NO,(1980,300),(1000,330),(760,620),(240,700),k=.6),rota(NO,(1980,880),(500,900),(240,700),k=.6),rota(NO,(1980,300),(1420,310),(1420,880),(500,900),(240,700),k=.6)],[(1130,620,75,520)],dict(g=.45,pontes=[(0,1130,320,"abre"),(1,1130,890,"fecha")])),
 ("Vulcão no oeste","Vêm da direita, com duas pontes no meio.",O,[rota(O,(1980,300),(1500,520),(1080,430),(860,760),(420,900)),rota(O,(1980,300),(1500,520),(1200,850),(420,900))],[(1130,640,75,520)],dict(g=.55,pontes=[(0,1130,440,"fecha"),(1,1150,860,"abre")])),
 ("Rios gêmeos","Sobem de baixo, um de cada lado.",N,[rota(N,(300,1140),(260,560),(420,480),(560,640)),rota(N,(1700,1140),(1720,620),(1420,560),(1180,860),(620,880),(560,700)),rota(N,(300,1140),(280,880),(620,880),(560,700))],[(460,900,60,240),(1400,760,60,420)],dict(g=.65,pontes=[(1,1400,570,"fecha"),(2,460,880,"abre")])),
 ("Trono de cinzas","Um N gigante; a ponte decide o caminho.",SW,[rota(SW,(1980,280),(1500,860),(1080,300),(260,380),(170,800),k=.8),rota(SW,(1980,280),(1500,860),(900,960),(400,960),k=.8),rota(SW,(1980,900),(1500,860),(1080,300),(260,380),(170,800),k=.8)],[(1290,560,90,230)],dict(g=.7,pontes=[(0,1290,590,"abre"),(1,1200,910,"fecha")])),
 ("Garganta de fogo","Um grande Z, com um atalho perigoso.",SE,[rota(SE,(-60,270),(1480,290),(300,720),(420,930),(1100,930),k=.8),rota(SE,(-60,270),(1480,290),(1240,620),(1180,900),k=.8)],[(1000,640,80,420)],dict(g=.8,pontes=[(0,960,480,"abre"),(1,1300,530,"fecha")])),
 ("Três fornalhas","Três entradas que se encontram num laço.",NO,[rota(NO,(980,60),(980,320),(1450,440),(1450,760),(960,860),(240,760),k=.6),rota(NO,(1980,600),(1450,600),(1450,760),(960,860),(240,760),k=.6),rota(NO,(980,60),(980,320),(960,860),(240,760),k=.6),rota(NO,(1980,980),(960,860),(240,760),k=.6)],[(1210,620,120,110)],dict(g=.9,pontes=[(0,1220,380,"abre"),(2,975,600,"fecha")])),
 ("Mar de lava","Uma escada de ilhas até o castelo.",NE,[rota(NE,(-60,920),(420,920),(420,700),(780,700),(780,480),(1130,480),(1180,640),k=.8),rota(NE,(420,60),(420,300),(780,300),(780,480),(1130,480),(1180,640),k=.8),rota(NE,(1500,1140),(1500,900),(1180,860),(1180,640),k=.8)],[(1000,850,330,110),(300,520,200,90)],dict(g=1.,pontes=[(0,600,700,"abre"),(1,600,300,"fecha"),(2,1180,760,"abre")])),
 ("Coração do vulcão","Redemoinho de quatro entradas, com chefe.",C,[rota(C,(-60,280),(1300,250),(1700,480),(1560,860),(900,930)),rota(C,(1980,300),(1700,480),(1560,860),(900,930)),rota(C,(-60,560),(420,520),(520,760)),rota(C,(420,1140),(480,900))],[(1600,620,130,120),(240,740,200,110)],dict(g=1.2,pontes=[(0,900,260,"abre"),(1,1690,640,"fecha"),(2,420,520,"abre")])),
 ],deserto=[
 ("Oásis","Castelo no meio, dois lados. A areia ainda está calma.",C2,[rota(C2,(-60,300),(620,300),(300,640),(420,860)),rota(C2,(1980,300),(1380,340),(1620,700),(1240,890),(800,910))],[(250,480,120,55)],dict(g=.4,vento=1)),
 ("Caravana","Uma longa rota de comércio e outra curta.",D,[rota(D,(1040,60),(1000,300),(360,300),(560,620),(1060,640)),rota(D,(-60,860),(960,860))],[(740,470,110,45)],dict(g=.5,vento=2)),
 ("Dunas","Duas entradas que dão voltas até se juntar.",O,[rota(O,(1980,250),(1500,330),(1700,600),(1100,640),(900,860),(420,900)),rota(O,(1000,60),(1060,380),(1100,640),(900,860),(420,900))],[],dict(g=.6,vento=2)),
 ("Ruínas do templo","Duas estradas trançadas entre as ruínas.",(1650,560),[rota((1650,560),(-60,420),(300,300),(640,580),(980,300),(1250,480),k=.8),rota((1650,560),(-60,760),(300,880),(640,580),(980,880),(1260,760),k=.8)],[],dict(g=.65,vento=3)),
 ("Encontro das tribos","Dois arcos que sobem até o castelo.",N,[rota(N,(-60,280),(260,300),(300,860),(900,900),(840,660),k=.7),rota(N,(1980,900),(1640,900),(1500,560),(1160,720),k=.7)],[(1300,860,110,45)],dict(g=.75,vento=3)),
 ("Vale das cobras","Duas cobras compridas, uma por cima e outra por baixo.",SE,[rota(SE,(260,60),(260,460),(620,460),(620,280),(980,280),(980,560),(1330,560),(1330,820),k=.75),rota(SE,(-60,760),(260,680),(460,920),(700,700),(900,930),k=.8)],[],dict(g=.8,vento=4)),
 ("Miragem","As estradas fazem um X e enganam o olho.",NO,[rota(NO,(1980,300),(1560,300),(1000,900),(300,900),(200,640),k=.6),rota(NO,(1980,860),(1560,860),(1000,320),(760,640),(200,640),k=.6),rota(NO,(1980,580),(1290,590),(1000,900),(300,900),(200,640),k=.6)],[(1740,460,110,45)],dict(g=.9,vento=4)),
 ("Cemitério de ossos","Uma espinha de peixe com quatro entradas.",(480,600),[rota((480,600),(1980,420),(1400,700),(260,800),k=.6),rota((480,600),(900,60),(960,440),(1100,740),(260,800),k=.6),rota((480,600),(1980,820),(1400,700),(260,800),k=.6),rota((480,600),(600,1140),(800,760),(260,800),k=.6)],[],dict(g=1.,vento=5)),
 ("Olho da tempestade","Uma rotatória enorme com quatro entradas.",(1650,560),[rota((1650,560),(-60,600),(440,600),(560,390),(820,340),(1080,400),(1200,620)),rota((1650,560),(820,60),(820,340),(1080,400),(1200,620)),rota((1650,560),(-60,600),(440,600),(560,820),(820,880),(1080,820)),rota((1650,560),(820,1140),(820,880),(1080,820)),rota((1650,560),(1980,900),(1400,900),(1080,820))],[],dict(g=1.2,vento=6)),
 ("Rei do deserto","Cinco entradas numa grade de ruas, e chefe.",NE,[rota(NE,(-60,340),(1040,340),(1040,640),k=1.),rota(NE,(300,60),(300,640),(1040,640)),rota(NE,(-60,900),(680,900),(680,640),(1040,640)),rota(NE,(1040,1140),(1040,640)),rota(NE,(1980,900),(1040,900),(1040,640))],[],dict(g=1.4,vento=7)),
 ],sombria=[
 ("Trilha perdida","A trilha se divide em três e volta a se juntar.",(480,600),[rota((480,600),(1980,300),(1500,300),(700,300),(760,840),(260,840),k=.6),rota((480,600),(1980,300),(1500,300),(1160,560),(1100,850),(260,840),k=.6),rota((480,600),(1980,300),(1500,300),(1640,860),(1100,870),(260,840),k=.6)],[],dict(g=.8,tochas=[(1500,300),(1130,560),(740,840)])),
 ("Pântano","Duas estradas que serpenteiam em volta do brejo.",N,[rota(N,(1980,480),(1500,520),(1300,900),(360,900),(300,560),(560,520),k=.8),rota(N,(1980,480),(1500,520),(1300,900),(860,700),k=.8)],[(640,760,200,80)],dict(g=.9,tochas=[(1500,520),(360,900)])),
 ("Aldeia fantasma","As ruas da aldeia descem até a estrada de baixo.",SW,[rota(SW,(620,60),(620,340),(1100,340),(1100,930),(400,960),k=.8),rota(SW,(1980,480),(1560,480),(1560,930),(400,960),k=.8),rota(SW,(1980,480),(1100,480),(1100,930),(400,960),k=.8)],[],dict(g=1.,tochas=[(1100,480),(1560,930)])),
 ("Cemitério","Um laço fechado: podem vir por qualquer lado.",(1650,560),[rota((1650,560),(900,60),(880,280),(340,420),(340,800),(900,930),k=1.),rota((1650,560),(900,60),(880,280),(1180,480),(1100,800),k=1.),rota((1650,560),(-60,620),(340,620),(340,800),(900,930),k=1.)],[],dict(g=1.05,tochas=[(340,620),(880,280)])),
 ("Teia da aranha","Fios que se cruzam: ninguém sabe por onde vêm.",SE,[rota(SE,(-60,620),(700,600),(1260,300),(1330,820),k=.75),rota(SE,(560,60),(700,600),(700,920),(1200,940),k=.75),rota(SE,(1980,300),(1260,300),(700,600),(700,920),(1200,940),k=.75),rota(SE,(-60,960),(700,920),(1200,940),k=.75)],[],dict(g=1.15,tochas=[(700,600),(1260,300)])),
 ("Floresta de olhos","Um zigue-zague com quatro entradas pelas pontas.",(1720,560),[rota((1720,560),(-60,280),(340,880),(700,320),(1040,880)),rota((1720,560),(340,1140),(340,880),(700,320),(1040,880)),rota((1720,560),(700,60),(700,320),(1040,880)),rota((1720,560),(1700,1140),(1040,880))],[],dict(g=1.25,tochas=[(700,320),(1040,880)])),
 ("Ritual","Um triângulo de estradas em volta do castelo.",C,[rota(C,(1040,60),(1040,240),(260,860),(560,880),k=.9),rota(C,(1040,60),(1040,240),(1780,880),(900,900),k=.9),rota(C,(-60,960),(260,860),(560,880),k=.9),rota(C,(1980,980),(1780,880),(900,900),k=.9)],[],dict(g=1.35,tochas=[(1040,240)])),
 ("Labirinto","Corredores retos, cheios de esquinas.",NO,[rota(NO,(1980,280),(860,280),(860,560),(1260,560),(1260,900),(240,900),(240,640),k=.6),rota(NO,(1980,640),(1640,640),(1640,900),(1260,900),(240,900),(240,640),k=.6),rota(NO,(1980,280),(1640,280),(1640,640),(1640,900),(240,900),(240,640),k=.6),rota(NO,(860,1140),(860,720),(240,720),(240,640),k=.6)],[],dict(g=1.5,tochas=[(860,560)])),
 ("Noite sem lua","Cinco entradas em leque, quase sem luz.",(1450,480),[rota((1450,480),(-60,300),(500,330),(960,640)),rota((1450,480),(-60,700),(960,700)),rota((1450,480),(300,1140),(600,860),(960,700)),rota((1450,480),(1000,1140),(960,700)),rota((1450,480),(1800,1140),(1500,860),(1000,760))],[],dict(g=1.65,tochas=[(960,700)])),
 ("Rei das sombras","Seis entradas, névoa total e o último chefe.",C,[rota(C,(700,60),(700,280),(420,520),(560,840)),rota(C,(-60,520),(420,520),(560,840)),rota(C,(-60,920),(560,840)),rota(C,(1400,60),(1400,300),(1640,560),(1360,860),(760,880)),rota(C,(1980,560),(1640,560),(1360,860),(760,880)),rota(C,(1300,1140),(1360,860),(760,880))],[],dict(g=1.9,tochas=[])),
 ])
NOMES=dict(natural="Mundo 1: Natural",gelo="Mundo 2: Gelo",magma="Mundo 3: Magma",deserto="Mundo 4: Deserto",sombria="Mundo 5: Floresta Sombria")
REGRA=dict(magma="Verde = ponte aberta. Laranja = fechada pela lava. No meio da partida elas trocam.",deserto="Redemoinhos = ondas com tempestade, que encurta o alcance das torres.",sombria="Só se vê o inimigo perto de torre ou tocha (círculos claros).",gelo="Azul claro = gelo, onde os inimigos correm mais.",natural="Bolinha vermelha = entrada dos inimigos.")
COR=dict(natural=((74,112,62),(206,176,124),(70,150,196)),gelo=((206,222,240),(126,136,166),(84,176,222)),magma=((58,40,46),(150,118,108),(236,96,30)),deserto=((200,160,98),(240,218,166),(70,160,170)),sombria=((32,44,50),(116,108,100),(48,84,78)))
def arred(P,r=110):
    P=[np.array(p,float) for p in P]; Q=[P[0]]
    for a,b,c in zip(P,P[1:],P[2:]):
        if np.allclose(b,c) or np.allclose(a,b): continue
        la,lc=np.linalg.norm(a-b),np.linalg.norm(c-b); ra=min(r,la*.48); rc=min(r,lc*.48); u=(a-b)/la; v=(c-b)/lc; Q+=[(1-t)**2*(b+u*ra)+2*t*(1-t)*b+t*t*(b+v*rc) for t in np.linspace(0,1,14)]
    return np.array(Q+[P[-1]])
def passos(P): s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; t=np.arange(0,s[-1],6); return np.c_[np.interp(t,s,P[:,0]),np.interp(t,s,P[:,1])]
def no(P,e): return ((P[:,0]-e[0])/e[2])**2+((P[:,1]-e[1])/e[3])**2<1
def repetidas(limite=.7):
    """compara os caminhos das 50 fases, dois a dois e espelhados: devolve os pares parecidos demais"""
    def des(f,esp,w):
        im=Image.new("L",(480,270)); d=ImageDraw.Draw(im)
        for r in f[3]: p=arred(r)/4; d.line([(480-x if esp else x,y) for x,y in p],fill=1,width=w)
        return np.array(im)>0
    T=[(f"{m} {i+1}",[(des(f,e,3),des(f,e,28)) for e in(0,1)]) for m in FASES for i,f in enumerate(FASES[m])]; S=[]
    for i,(a,A) in enumerate(T):
        for b,B_ in T[i+1:]: S+=[(min((A[0][0]&g).sum()/A[0][0].sum(),(l&A[0][1]).sum()/l.sum()),a,b) for l,g in B_]
    S.sort(reverse=True); print("mais parecidas",[(round(float(v),2),a,b) for v,a,b in S[:3]]); return [q for q in S if q[0]>limite]
def do_mapa(mundo,f):
    """mais entradas e menos tempo ate o castelo = mais dificil (no gelo o tempo cai pela metade)"""
    T=[]
    for r in f[3]: q=passos(arred(r)); g=np.any([no(q,e) for e in f[4]],0) if mundo=="gelo" and f[4] else np.zeros(len(q),bool); T.append(6*(len(q)-g.sum()*.5))
    return (1+.18*(f[5]["g"] if len(f)>5 else 0))*(1+.12*(len({r[0] for r in f[3]})-1))*(2700/np.mean(T))**.5
def curva(todas):
    """forca dos inimigos em cada fase: a dificuldade total sobe em degraus iguais, e a forca completa o que o mapa sozinho nao da"""
    return [(1+.14*k)/do_mapa(m,f) for k,(m,i,f) in enumerate(todas)]        # .14 por fase e estimativa: calibrar com partidas simuladas
import sys; sys.path.insert(0,__file__.replace("\\","/").rpartition("/")[0]+"/natural" if "/" in __file__.replace("\\","/") else "natural")
from campo_fases import FASES as PRONTAS
for k_,v_ in PRONTAS.items():                                                 # fase ja desenhada: vale o caminho do desenho
    m_,i_=k_.split("_") if "_" in k_ else ("natural",k_); f_=FASES[m_][int(i_)-1]
    if not(m_=="gelo" and i_ not in("2","4")): FASES[m_][int(i_)-1]=(*f_[:2],tuple(c/2 for c in v_["castelo"]),[[(x/2,y/2) for x,y in r] for r in v_["rotas"]],*f_[4:])
if __name__=="__main__":
    assert not repetidas(),repetidas()
    F=lambda s,b=True: ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),s); ant=0; todas=[(m,i,f) for m in FASES for i,f in enumerate(FASES[m])]; FO=curva(todas); DF=[a*do_mapa(m,f) for a,(m,i,f) in zip(FO,todas)]; mx=max(DF)
    for m in FASES:
        chao,via,agua=COR[m]; im=Image.new("RGB",(1300,2582),(24,26,34)); d=ImageDraw.Draw(im); d.text((40,24),NOMES[m],font=F(50),fill="white"); d.text((40,92),"Esquema das rotas (não é a arte final). A barra é a dificuldade.",font=F(25,False),fill=(170,178,195)); d.text((40,122),REGRA[m],font=F(25),fill=(255,206,110))
        for k,(mm,i,f) in enumerate(todas):
            if mm!=m: continue
            t=Image.new("RGB",(1920,1080),chao); q=ImageDraw.Draw(t); [q.ellipse((x-a,y-b,x+a,y+b),fill=agua) for x,y,a,b in f[4]]; ps=[passos(arred(r)) for r in f[3]]
            for larg,cor in((118,tuple(int(c*.6) for c in via)),(92,via)):
                for p in ps:
                    for x,y in p: q.ellipse((x-larg/2,y-larg/3.4,x+larg/2,y+larg/3.4),fill=cor)
            if m=="gelo":
                for p in ps:
                    for x,y in p[np.any([no(p,e) for e in f[4]],0)]: q.ellipse((x-46,y-27,x+46,y+27),fill=(150,226,250))
            for p in ps:                                      # setas
                for s in range(26,len(p)-14,44): a=p[s+3]-p[s-3]; a/=np.linalg.norm(a); n=np.array([-a[1],a[0]]); c=p[s]; q.polygon([tuple(c+a*24),tuple(c-a*14+n*18),tuple(c-a*14-n*18)],fill=(40,50,84) if m in("gelo","deserto") else (255,255,255))
            for p in {tuple(np.clip(p[0],(50,60),(1870,1000))) for p in ps}: q.ellipse((p[0]-46,p[1]-46,p[0]+46,p[1]+46),fill=(214,60,60),outline="white",width=9)
            ex=f[5] if len(f)>5 else {}
            for r,x,y,e in ex.get("pontes",()): c=ps[r][np.hypot(*(ps[r]-(x,y)).T).argmin()]; q.rectangle((c[0]-62,c[1]-44,c[0]+62,c[1]+44),fill=(84,200,108) if e=="abre" else (255,150,40),outline="black",width=7)
            for k_ in range(ex.get("vento",0)):
                x=1130+k_*105; [q.arc((x-w_,70-w_*.45+o_,x+w_,70+w_*.45+o_),20,330,fill=(120,84,44),width=9) for w_,o_ in((40,0),(28,26),(15,48))]
            if m=="sombria":                                  # nevoa, com furos de luz
                nv=Image.new("L",t.size,120); l_=ImageDraw.Draw(nv); [l_.ellipse((x-190,y-125,x+190,y+125),fill=0) for x,y in ex["tochas"]]; l_.ellipse((f[2][0]-330,f[2][1]-240,f[2][0]+330,f[2][1]+200),fill=0); t.paste(Image.new("RGB",t.size,(12,16,26)),(0,0),nv); q=ImageDraw.Draw(t); [q.ellipse((x-20,y-20,x+20,y+20),fill=(255,190,70)) for x,y in ex["tochas"]]
            x,y=f[2]; q.polygon([(x-250,y),(x,y-125),(x+250,y),(x,y+125)],fill=(52,84,170)); q.rectangle((x-120,y-190,x+120,y+20),fill=(70,110,210),outline="white",width=9); q.text((x,y-85),"C",font=F(130),fill="white",anchor="mm")
            X=40+(i%2)*620; Yy=172+(i//2)*480; im.paste(t.resize((600,338),Image.LANCZOS),(X,Yy)); d.text((X,Yy+344),f"{i+1}. {f[0]}",font=F(31),fill="white"); d.text((X,Yy+384),f[1],font=F(24,False),fill=(214,220,232)); w=int(596*DF[k]/mx); d.rectangle((X,Yy+426,X+596,Yy+440),fill=(52,56,70)); d.rectangle((X,Yy+426,X+w,Yy+440),fill=(255,int(214-150*DF[k]/mx),70))
        im.save(f"esquema_{m}.png")
    for (m,i,f),v,a in zip(todas,DF,FO): print(m,i+1,f[0],"total",round(v,2),"forca",round(a,2)); assert v>ant; ant=v
