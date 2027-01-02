"""folha de aprovacao e video dos 36 itens"""
import sys,glob,json,subprocess,textwrap,numpy as np
from PIL import Image,ImageDraw,ImageFont
FT="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Resources/Hud/Fonte/Jersey10.ttf"; f=lambda t:ImageFont.truetype(FT,t); R="C:/Users/Jonas/Desktop/Tower Defense - Resumo/Para aprovar/"
SETS=[("j","Set Forja","Magma · placa, machado",[("Elmo de Obsidiana","Orc Senhor da Guerra","25% menos dano físico"),("Couraça da Forja","Elemental Azul","30% mais vida"),("Calça de Escória","Salamandra Rainha","15% menos dano físico"),("Bota de Lava","Diabrete-Mor","Deixa brasas no chão que queimam quem pisa"),("Martelo do Vulcão","Boitatá Ancestral","Machado 5. 20% de chance de explodir em volta"),("Escudo de Casco","Golem","Escudo 4. 30% de bloqueio")]),
("z","Set Cinza","Magma · tecido, magia",[("Capuz do Cultista","Cérbero","15% mais dano"),("Manto de Cinza","Tartaruga Vulcão","20% mais vida"),("Calça Chamuscada","Sumo Cultista","Não pega fogo"),("Sandália de Brasa","Morcego Rei","15% mais velocidade"),("Cajado de Brasa","Senhor do Vulcão","Magia 5. 30% de chance de pôr fogo"),("Livro das Chamas","Mula Infernal","Magia 3. Queimadura dura 2 s a mais")]),
("d","Set Dunas","Deserto · couro, arma de fogo",[("Turbante das Dunas","Abutre Rei","15% mais dano"),("Colete do Bandoleiro","Gênio Maior","20% mais vida"),("Calça de Areia","Múmia Sacerdotisa","10% de chance de desviar"),("Bota de Escorpião","Esqueleto Rei","15% mais velocidade e imune a veneno"),("Pistola do Deserto","Verme Colossal","Arma de fogo 5. Atira de longe e acerta voador"),("Broquel de Escaravelho","Minotauro","Escudo 3. 20% de bloqueio")]),
("h","Set Faraó","Deserto · tecido, magia",[("Nemes do Faraó","Escorpião Imperador","20% mais dano"),("Faixas da Múmia","Mãe-do-ouro Real","Recupera 1% da vida por segundo"),("Saiote Real","Naga Rainha","15% mais vida"),("Sandália Dourada","Escaravelho Dourado","Cada morte dá 1 de ouro a mais"),("Cetro do Sol","Faraó","Magia 6. O raio atravessa 3 inimigos"),("Livro dos Mortos","Corpo-seco Ancião","Magia 4. 15% de chance de erguer um esqueleto")]),
("k","Set Corsário Fantasma","Sombria · couro, espada",[("Bandana Rasgada","Zumbi Gigante","20% mais dano"),("Casaco Assombrado","Gárgula Guardiã","25% mais vida"),("Calça da Névoa","Banshee","15% de chance de desviar"),("Bota Silenciosa","Viúva-Negra","20% mais velocidade"),("Sabre Maldito","Cuca Rainha","Espada 7. Cura 10% do dano que causa"),("Broquel de Osso","Cavaleiro sem Cabeça","Escudo 3. 25% de bloqueio")]),
("v","Set Cavaleiro Negro","Sombria · placa, espada",[("Elmo de Abóbora","Rei Espantalho","15% de chance de assustar quem bate nele"),("Armadura do Cavaleiro Negro","Lobisomem Alfa","35% mais vida"),("Calça de Ossos","Matinta Anciã","20% menos dano físico"),("Greva da Meia-Noite","Rainha Fada","15% menos dano físico"),("Espadão do Lich","Lich","Espada 8. 40% mais dano em quem tem menos de 30% de vida"),("Escudo da Gárgula","Bruxa-Mestra","Escudo 4. 35% de bloqueio")])]
def partes(a):
    """componentes ligados (8 vizinhos), do maior para o menor"""
    m=np.array(a)[...,3]>0; L=np.zeros(m.shape,int); n=0; out=[]
    for y,x in zip(*np.nonzero(m)):
        if L[y,x]: continue
        n+=1; L[y,x]=n; p=[(y,x)]; k=0
        while p:
            b,c=p.pop(); k+=1
            for i in range(max(0,b-1),min(m.shape[0],b+2)):
                for j in range(max(0,c-1),min(m.shape[1],c+2)):
                    if m[i,j] and not L[i,j]: L[i,j]=n; p.append((i,j))
        out.append((k,n))
    return L,sorted(out,reverse=True)
def so(a,L,n): o=np.array(a); o[L!=n]=0; o=Image.fromarray(o); return o.crop(o.getbbox())
def icone(l,i):
    a=Image.open(glob.glob(f"novos/px_pec_{l}{i}/q00_d*.png")[0]).convert("RGBA"); a=a.crop(a.getbbox()); L,p=partes(a)
    if i==3:
        A,B=sorted([n for _,n in p[:2]],key=lambda n:np.nonzero(L==n)[1].mean()); A,B=so(a,L,A),so(a,L,B); h=max(A.height,B.height); o=Image.new("RGBA",(A.width+B.width+1,h)); o.paste(A,(0,h-A.height)); o.paste(B,(A.width+1,h-B.height)); a=o
    elif i in(1,2):      # retalho solto some do icone
        o=np.array(a); [o.__setitem__(L==n,0) for k,n in p if k<30]; a=Image.fromarray(o); a=a.crop(a.getbbox())
    assert max(a.size)<=54,(l,i,a.size); assert set(np.unique(np.array(a)[...,3]))<={0,255}; return a
q_=lambda n,q,d:Image.open(f"novos/px_{n}/q{q:02}_d{d}.png").convert("RGBA")
def folha():
    W,CX,RW,RH=2400,420,328,400; F=Image.new("RGB",(W,150+6*RH),(58,48,74)); D=ImageDraw.Draw(F); D.text((40,30),"Itens dos chefes do Magma, do Deserto e da Sombria",font=f(74),fill="white"); D.text((W-40,60),"proposta, ainda não está no jogo",font=f(40),fill=(200,184,224),anchor="ra")
    for r,(l,nome,tipo,it) in enumerate(SETS):
        y=150+r*RH; D.rectangle((20,y,W-20,y+RH-14),fill=(82,70,102)); D.text((40,y+8),nome,font=f(44),fill=(255,224,140)); D.text((40,y+54),tipo,font=f(28),fill=(216,206,232))
        if l in "jdkv": a=q_("mer_"+l*6,0,0); a=a.crop(a.getbbox()); a=a.resize((a.width*3,a.height*3),0) if a.width*3<390 else a.resize((a.width*2,a.height*2),0); F.paste(a,(30+(380-a.width)//2,y+RH-24-a.height),a)
        else: D.multiline_text((220,y+220),"Tecido: o Pirata\nnão veste. Fica para\nos mercenários magos.",font=f(34),fill=(190,178,208),anchor="mm",align="center")
        for i,(n,ch,ef) in enumerate(it):
            x=CX+i*RW; D.rectangle((x+64,y+16,x+264,y+190),fill=(102,88,124),outline=(44,36,58),width=4); a=icone(l,i); a=a.resize((a.width*3,a.height*3),0); F.paste(a,(x+164-a.width//2,y+103-a.height//2),a); yy=y+198
            for t in textwrap.wrap(n,22): D.text((x+164,yy),t,font=f(34),fill="white",anchor="ma"); yy+=32
            D.text((x+164,yy+2),ch,font=f(27),fill=(255,200,120),anchor="ma"); yy+=34
            for t in textwrap.wrap(ef,28): D.text((x+164,yy),t,font=f(28),fill=(206,236,206),anchor="ma"); yy+=27
            assert yy<y+RH-10,(n,yy-y)
    F.save(R+"itens-magma-deserto-sombria.png"); print(F.size)
def video():
    W,H=1920,1080; C=[("j","Forja"),("d","Dunas"),("k","Corsário Fantasma"),("v","Cavaleiro Negro")]; z=3; X=[340,755,1170,1585]; Y=760; r=np.random.default_rng(1).normal(0,1,(H//4,W//4,1)); bg=Image.fromarray(np.clip(np.array([86,118,74])+np.where(abs(r)>1.9,r*6,0),0,255).astype("uint8")).resize((W,H),0).convert("RGBA"); d=ImageDraw.Draw(bg); tela={l:json.load(open(f"novos/t_mer_{l*6}/tela.json")) for l,_ in C}
    t=lambda D,x,y,s,k:D.text((x,y),s,font=f(k),fill="white",stroke_width=5,stroke_fill=(24,30,24),anchor="mm")
    for x,(l,n) in zip(X,C): d.ellipse((x-82,Y-26,x+82,Y+26),fill=(62,86,54)); t(d,x,Y+130,n,52)
    def quadro(q,dr,tit):
        o=bg.copy(); t(ImageDraw.Draw(o),960,80,tit,84)
        for x,(l,_) in zip(X,C): g=q_("mer_"+l*6,q,dr); ch=tela[l][2]; g=g.resize((g.width*z,g.height*z),0); px,py=x-g.width//2,int(Y-g.height*(1-ch)); o.alpha_composite(g.crop((max(0,-px),max(0,-py),g.width,g.height)),(max(0,px),max(0,py)))
        return o.convert("RGB")
    S=[(q,dr,"Parado") for dr in(0,1,2,3,4,5,6,7) for q in range(0,6,2)]+[(6+k%8,dr,"Andando") for dr in(0,1,2,3,4,5,6,7) for k in range(8)]+[(q,dr,"Atacando") for dr in(0,1,2,7,4) for q in[*range(14,24)]]+[(min(q,35),1,"Morrendo") for q in range(24,45)]
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","10","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-r","30",R+"itens-novos-no-pirata.mp4"],stdin=subprocess.PIPE)
    for s in S: p.stdin.write(quadro(*s).tobytes())
    p.stdin.close(); assert p.wait()==0; quadro(20,2,"Atacando").save("v_q.png"); I=Image.new("RGB",(1920,2160)); I.paste(quadro(20,2,"Atacando"),(0,0)); I.paste(quadro(35,1,"Morrendo"),(0,1080)); I.save("v22.png")
if __name__=="__main__": [globals()[n]() for n in sys.argv[1:]]
