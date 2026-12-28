"""rotas de cada fase (em pixels da tela 1920x1080) e o desenho do esquema. python fases.py -> esquema_natural.png e esquema_gelo.png
castelo = centro da base; todo caminho termina no portao (embaixo, a esquerda dele). gelo/agua = elipses (x,y,rx,ry). a forca dos inimigos sai de curva()"""
import numpy as np
from PIL import Image, ImageDraw, ImageFont
D=(1618,569); M=(1010,600); E=(470,590); B=(1580,690); C2=(960,700); O=(500,690)       # direita, centro, esquerda e as versoes mais embaixo
def rota(c,*p): return [*p,(c[0]-368,c[1]+183),(c[0]-127,c[1]+64)]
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
 ("O cerco","Três entradas ao mesmo tempo, com chefe.",M,[rota(M,(-60,300),(330,560)),rota(M,(-60,860)),rota(M,(1980,560),(1480,820),(980,880))],[]),
 ],gelo=[
 ("Rio congelado","O mapa que você acabou de ver.",D,[rota(D,(-60,342),(180,222),J,),rota(D,(-60,635),(440,885),J)],[(650,390,120,150),(650,760,120,150)]),
 ("Castelo no oeste","Tudo ao contrário: eles vêm da direita.",E,[rota(E,(1980,260),(1130,340),(1330,640),(900,800),(300,880)),rota(E,(1980,860),(900,800),(300,880))],[(1420,850,260,70)]),
 ("Lago congelado","As duas estradas atravessam um lago.",D,[rota(D,(-60,300),(420,260),(1050,630)),rota(D,(-60,760),(400,780),(1050,630))],[(700,540,240,200)]),
 ("Encruzilhada","As estradas se cruzam em cima do gelo.",D,[rota(D,(-60,250),(1020,820)),rota(D,(-60,850),(960,300),(1100,600))],[(480,540,230,120)]),
 ("Atalho de gelo","Duas entradas; uma se divide num atalho.",D,[rota(D,(800,60),(720,330),(1080,600)),rota(D,(-60,500),(240,500),(720,330),(1080,600)),rota(D,(-60,500),(240,500),(700,800),(960,830))],[(600,720,270,110)]),
 ("Ilha no lago","Castelo no meio do gelo, dois lados.",M,[rota(M,(-60,380),(330,600)),rota(M,(1980,480),(1500,800),(980,880))],[(240,560,240,150),(1330,860,430,110)]),
 ("Ladeira gelada","Duas descidas curtas, quase só gelo.",D,[rota(D,(-60,240),(1060,660)),rota(D,(640,60),(760,340),(1060,660))],[(500,440,330,130),(800,330,130,110)]),
 ("Três geleiras","Três entradas, cada uma com seu gelo.",D,[rota(D,(720,60),(760,400),(1060,650)),rota(D,(-60,430),(1060,650)),rota(D,(-60,870),(600,870),(1060,650))],[(760,330,130,110),(450,530,280,80),(420,870,280,60)]),
 ("Quatro ventos","Quatro entradas; cada par se junta.",D,[rota(D,(860,60),(760,360),(1060,640)),rota(D,(-60,280),(760,360),(1060,640)),rota(D,(-60,600),(600,810),(960,850)),rota(D,(-60,890),(600,810),(960,850))],[(400,320,250,80),(400,740,200,80),(870,560,130,90)]),
 ("Coração do inverno","Quatro entradas, muito gelo e chefe.",M,[rota(M,(-60,300),(330,580)),rota(M,(-60,860)),rota(M,(1980,600),(1500,820),(980,880)),rota(M,(1500,60),(1560,520),(1500,820),(980,880))],[(260,560,260,140),(300,830,280,70),(1330,860,440,110)]),
 ],magma=[
 ("Rio de lava","A lava fecha uma ponte e abre a outra.",B,[rota(B,(-60,560),(300,560),(700,290),(1080,480),(1020,760)),rota(B,(-60,560),(300,560),(640,850),(1000,890))],[(680,560,75,520)],dict(g=.3,pontes=[(0,680,300,"abre"),(1,680,850,"fecha")])),
 ("Caldeira","A estrada dá a volta na cratera, por um lado ou por outro.",D,[rota(D,(560,60),(520,300),(1010,420),(1060,680)),rota(D,(560,60),(520,300),(330,620),(700,850),(1010,820))],[(720,600,230,130)],dict(g=.35,pontes=[(0,820,370,"fecha"),(1,460,700,"abre")])),
 ("Forja antiga","Duas entradas; só uma troca de ponte.",D,[rota(D,(-60,260),(500,300),(1060,600)),rota(D,(-60,850),(420,850),(700,620),(1060,600)),rota(D,(-60,850),(420,850),(980,860))],[(740,740,70,420)],dict(g=.45,pontes=[(1,720,615,"abre"),(2,740,856,"fecha")])),
 ("Vulcão no oeste","Vêm da direita, com duas pontes no meio.",O,[rota(O,(1980,300),(1500,520),(1080,430),(860,760),(420,900)),rota(O,(1980,300),(1500,520),(1200,850),(420,900))],[(1130,640,75,520)],dict(g=.55,pontes=[(0,1130,440,"fecha"),(1,1150,860,"abre")])),
 ("Rios gêmeos","Dois rios de lava, uma troca em cada um.",D,[rota(D,(-60,330),(380,330),(1060,620)),rota(D,(-60,330),(380,330),(480,760),(980,860)),rota(D,(-60,760),(480,760),(980,860))],[(260,560,60,520),(820,560,65,520)],dict(g=.65,pontes=[(0,820,510,"fecha"),(1,820,830,"abre"),(2,260,760,"abre")])),
 ("Trono de cinzas","Castelo no centro; a ponte escolhe o lado.",C2,[rota(C2,(-60,300),(300,560),(420,860)),rota(C2,(1980,360),(1480,640),(1300,890),(800,910)),rota(C2,(1980,360),(1480,640),(1300,260),(560,300),(420,860))],[(1310,520,130,75),(1420,860,120,70)],dict(g=.7,pontes=[(1,1390,790,"abre"),(2,1370,440,"fecha")])),
 ("Garganta de fogo","Duas entradas curtas, com a lava no meio.",D,[rota(D,(-60,240),(1060,560)),rota(D,(-60,850),(520,850),(1060,600)),rota(D,(-60,850),(960,850))],[(720,640,70,520)],dict(g=.8,pontes=[(0,720,470,"abre"),(1,720,755,"fecha"),(2,720,850,"abre")])),
 ("Três fornalhas","Três entradas; duas pontes por vez.",D,[rota(D,(800,60),(800,320),(1070,600)),rota(D,(-60,440),(1070,640)),rota(D,(-60,860),(960,860))],[(560,660,70,520),(930,330,160,60)],dict(g=.9,pontes=[(0,880,410,"abre"),(1,560,550,"fecha"),(2,560,860,"abre")])),
 ("Mar de lava","Castelo ilhado: três pontes que se revezam.",M,[rota(M,(-60,360),(400,640)),rota(M,(-60,860),(420,850)),rota(M,(1980,560),(1440,850),(980,880))],[(260,620,300,150),(1500,760,320,110)],dict(g=1.,pontes=[(0,200,510,"abre"),(1,260,855,"fecha"),(2,1540,800,"abre")])),
 ("Coração do vulcão","Quatro entradas, a rota muda toda hora e chefe.",M,[rota(M,(-60,300),(400,620)),rota(M,(-60,860),(420,850)),rota(M,(1980,600),(1440,850),(980,880)),rota(M,(1480,60),(1500,500),(1440,850),(980,880))],[(240,600,300,160),(1500,720,330,120)],dict(g=1.2,pontes=[(0,180,470,"abre"),(1,220,855,"fecha"),(2,1700,730,"abre"),(3,1500,500,"fecha")])),
 ],deserto=[
 ("Oásis","Castelo no meio, dois lados. A areia ainda está calma.",C2,[rota(C2,(-60,300),(620,300),(300,640),(420,860)),rota(C2,(1980,300),(1380,340),(1620,700),(1240,890),(800,910))],[(250,480,120,55)],dict(g=.4,vento=1)),
 ("Caravana","Uma longa rota de comércio e outra curta.",D,[rota(D,(1040,60),(1000,300),(360,300),(560,620),(1060,640)),rota(D,(-60,860),(960,860))],[(740,470,110,45)],dict(g=.5,vento=2)),
 ("Dunas","Duas entradas que dão voltas até se juntar.",O,[rota(O,(1980,250),(1500,330),(1700,600),(1100,640),(900,860),(420,900)),rota(O,(1000,60),(1060,380),(1100,640),(900,860),(420,900))],[],dict(g=.6,vento=2)),
 ("Ruínas do templo","Três entradas; duas se juntam nas ruínas.",D,[rota(D,(660,60),(560,420),(1060,620)),rota(D,(-60,420),(560,420),(1060,620)),rota(D,(-60,850),(960,850))],[],dict(g=.65,vento=3)),
 ("Encontro das tribos","Um caminho de cada lado do castelo.",M,[rota(M,(-60,280),(380,500)),rota(M,(-60,860),(440,850)),rota(M,(1980,420),(1500,800),(980,880))],[(1600,460,120,50)],dict(g=.75,vento=3)),
 ("Vale das cobras","Quatro entradas, em dois pares.",D,[rota(D,(900,60),(680,340),(1060,620)),rota(D,(-60,260),(680,340),(1060,620)),rota(D,(-60,560),(520,830),(960,860)),rota(D,(-60,880),(520,830),(960,860))],[],dict(g=.8,vento=4)),
 ("Miragem","Quatro entradas, duas de cada lado.",C2,[rota(C2,(-60,420),(380,820)),rota(C2,(420,60),(560,480),(440,820)),rota(C2,(1980,480),(1460,840),(800,910)),rota(C2,(1500,60),(1520,500),(1460,840),(800,910))],[(1740,820,110,45)],dict(g=.9,vento=4)),
 ("Cemitério de ossos","Quatro entradas curtas, castelo na esquerda.",O,[rota(O,(1980,240),(1160,620),(860,860),(420,900)),rota(O,(1000,60),(1000,420),(1160,620),(860,860),(420,900)),rota(O,(1980,620),(1160,620),(860,860),(420,900)),rota(O,(1980,880),(860,860),(420,900))],[],dict(g=1.,vento=5)),
 ("Olho da tempestade","Quatro entradas, e a areia quase não para.",M,[rota(M,(-60,360),(400,640)),rota(M,(-60,860),(440,850)),rota(M,(1980,360),(1480,780),(980,880)),rota(M,(1980,880),(1480,850),(980,880))],[],dict(g=1.2,vento=6)),
 ("Rei do deserto","Cinco entradas, tempestade forte e chefe.",M,[rota(M,(-60,300),(400,620)),rota(M,(-60,860),(440,850)),rota(M,(1980,360),(1480,780),(980,880)),rota(M,(1980,880),(1480,850),(980,880)),rota(M,(360,60),(400,620))],[],dict(g=1.4,vento=7)),
 ],sombria=[
 ("Trilha perdida","A trilha se divide em três e volta a se juntar.",D,[rota(D,(-60,540),(260,540),(560,260),(1000,330),(1090,640)),rota(D,(-60,540),(1080,600)),rota(D,(-60,540),(260,540),(560,850),(980,850))],[],dict(g=.8,tochas=[(260,540),(1080,560),(620,300)])),
 ("Pântano","Duas entradas; o brejo separa os caminhos.",D,[rota(D,(-60,250),(560,250),(1080,560)),rota(D,(-60,850),(400,850),(680,640),(1080,640)),rota(D,(-60,850),(400,850),(980,870))],[(500,540,260,110)],dict(g=.9,tochas=[(560,270),(1080,600),(400,850)])),
 ("Aldeia fantasma","Vêm da direita e somem entre as casas.",O,[rota(O,(1980,320),(1560,320),(1000,340),(860,800),(420,900)),rota(O,(1980,320),(1560,320),(1360,840),(420,900)),rota(O,(1980,820),(1360,840),(420,900))],[],dict(g=1.,tochas=[(1560,320),(860,820)])),
 ("Cemitério","Três entradas no escuro; uma se divide em duas.",M,[rota(M,(-60,300),(380,540)),rota(M,(-60,860),(440,850)),rota(M,(1980,460),(1560,460),(1400,850),(980,880)),rota(M,(1980,460),(1560,460),(1760,840),(980,880))],[],dict(g=1.05,tochas=[(400,700),(1560,460),(1060,870)])),
 ("Teia da aranha","Caminhos que se cruzam: ninguém sabe por onde vêm.",D,[rota(D,(-60,260),(500,560),(960,320),(1080,620)),rota(D,(-60,840),(500,560),(960,840)),rota(D,(700,60),(960,320),(1080,620))],[],dict(g=1.15,tochas=[(500,560),(1080,640)])),
 ("Floresta de olhos","Quatro entradas e só duas tochas.",D,[rota(D,(880,60),(760,360),(1070,620)),rota(D,(-60,300),(760,360),(1070,620)),rota(D,(-60,600),(620,840),(960,860)),rota(D,(-60,880),(620,840),(960,860))],[],dict(g=1.25,tochas=[(760,360),(620,840)])),
 ("Ritual","Quatro entradas; o castelo é a única luz forte.",C2,[rota(C2,(-60,400),(380,820)),rota(C2,(420,60),(560,460),(420,820)),rota(C2,(1980,420),(1460,840),(800,910)),rota(C2,(1480,60),(1520,480),(1460,840),(800,910))],[],dict(g=1.35,tochas=[(440,820)])),
 ("Labirinto","Quatro entradas; uma trilha se divide em duas.",O,[rota(O,(1980,260),(1200,480),(860,840),(420,900)),rota(O,(1980,260),(1200,480),(1300,850),(420,900)),rota(O,(1060,60),(1200,480),(860,840),(420,900)),rota(O,(1980,600),(1300,850),(420,900)),rota(O,(1980,890),(420,900))],[],dict(g=1.5,tochas=[(1200,480)])),
 ("Noite sem lua","Cinco entradas, quase sem luz.",M,[rota(M,(-60,280),(400,600)),rota(M,(-60,600),(400,740)),rota(M,(-60,880),(440,850)),rota(M,(1980,380),(1480,800),(980,880)),rota(M,(1980,880),(1480,850),(980,880))],[],dict(g=1.65,tochas=[(1000,880)])),
 ("Rei das sombras","Seis entradas, névoa total e o último chefe.",M,[rota(M,(-60,280),(400,600)),rota(M,(-60,600),(400,740)),rota(M,(-60,880),(440,850)),rota(M,(1980,340),(1480,780),(980,880)),rota(M,(1980,880),(1480,850),(980,880)),rota(M,(1500,60),(1480,780),(980,880))],[],dict(g=1.9,tochas=[])),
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
def do_mapa(mundo,f):
    """mais entradas e menos tempo ate o castelo = mais dificil (no gelo o tempo cai pela metade)"""
    T=[]
    for r in f[3]: q=passos(arred(r)); g=np.any([no(q,e) for e in f[4]],0) if mundo=="gelo" and f[4] else np.zeros(len(q),bool); T.append(6*(len(q)-g.sum()*.5))
    return (1+.18*(f[5]["g"] if len(f)>5 else 0))*(1+.12*(len({r[0] for r in f[3]})-1))*(2700/np.mean(T))**.5
def curva(todas):
    """forca dos inimigos em cada fase: a dificuldade total sobe em degraus iguais, e a forca completa o que o mapa sozinho nao da"""
    return [(1+.14*k)/do_mapa(m,f) for k,(m,i,f) in enumerate(todas)]        # .14 por fase e estimativa: calibrar com partidas simuladas
if __name__=="__main__":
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
