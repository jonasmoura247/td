"""folha de aprovacao e video dos 36 itens"""
import sys,glob,json,subprocess,textwrap,numpy as np
from PIL import Image,ImageDraw,ImageFont
FT="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/Resources/Hud/Fonte/Jersey10.ttf"; f=lambda t:ImageFont.truetype(FT,t); R="C:/Users/Jonas/Desktop/Tower Defense - Resumo/Para aprovar/"
SETS=[("g","Set Caçador do Norte","Gelo · couro, arco",[("Capuz de Lobo","Rainha Harpia","25% mais dano em quem está lento ou congelado"),("Casaco de Pele","Capelobo Ancião","25% mais vida"),("Calça de Foca","Dama da Nevasca","Não fica lento nem congelado"),("Bota de Neve","Lobo Alfa","15% mais velocidade"),("Arco de Presa","Mamute de Cerco","Arco 5. Atira de longe, 20% de chance de congelar"),("Aljava de Gelo","Yeti","Arco 3. 20% de chance de atirar duas flechas")]),
("w","Set Nevasca","Gelo · tecido, magia",[("Coroa de Geada","Serpente Anciã","20% mais dano"),("Manto da Nevasca","General Congelado","Quem bate nele fica lento"),("Saia de Cristal","Morsa Almirante","10% de chance de desviar"),("Sandália Gelada","Duende Ladrão-Mor","15% mais velocidade"),("Cajado do Inverno","Dragão de Gelo","Magia 6. 15% de chance de congelar em volta"),("Livro Congelado","Ipupiara Rei","Magia 4. O gelo dura 2 s a mais")])]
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
    W,CX,RW,RH=2400,420,328,400; F=Image.new("RGB",(W,150+2*RH+90),(58,48,74)); D=ImageDraw.Draw(F); D.text((40,30),"Itens dos chefes do Gelo",font=f(74),fill="white"); D.text((W-40,60),"proposta, ainda não está no jogo",font=f(40),fill=(200,184,224),anchor="ra")
    for r,(l,nome,tipo,it) in enumerate(SETS):
        y=150+r*RH; D.rectangle((20,y,W-20,y+RH-14),fill=(82,70,102)); D.text((40,y+8),nome,font=f(44),fill=(255,224,140)); D.text((40,y+54),tipo,font=f(28),fill=(216,206,232))
        if l=="g": a=q_("mer_ggggcc",0,0); a=a.crop(a.getbbox()); a=a.resize((a.width*3,a.height*3),0) if a.width*3<390 else a.resize((a.width*2,a.height*2),0); F.paste(a,(30+(380-a.width)//2,y+RH-24-a.height),a)
        else: D.multiline_text((220,y+220),"Tecido: o Pirata\nnão veste. Fica para\nos mercenários magos.",font=f(34),fill=(190,178,208),anchor="mm",align="center")
        for i,(n,ch,ef) in enumerate(it):
            x=CX+i*RW; D.rectangle((x+64,y+16,x+264,y+190),fill=(102,88,124),outline=(44,36,58),width=4); a=icone(l,i); a=a.resize((a.width*3,a.height*3),0); F.paste(a,(x+164-a.width//2,y+103-a.height//2),a); yy=y+198
            for t in textwrap.wrap(n,22): D.text((x+164,yy),t,font=f(34),fill="white",anchor="ma"); yy+=32
            D.text((x+164,yy+2),ch,font=f(27),fill=(255,200,120),anchor="ma"); yy+=34
            for t in textwrap.wrap(ef,28): D.text((x+164,yy),t,font=f(28),fill=(206,236,206),anchor="ma"); yy+=27
            assert yy<y+RH-10,(n,yy-y)
    D.text((40,150+2*RH+20),"O Pirata tem Arco 2: veste as 4 roupas do Caçador, mas o arco e a aljava ficam para outro mercenário.",font=f(38),fill=(255,224,140)); F.save(R+"itens-gelo.png"); print(F.size)
def video():
    W,H=1920,1080; z=5; r=np.random.default_rng(1).normal(0,1,(H//4,W//4,1)); bg=Image.fromarray(np.clip(np.array([176,196,214])+np.where(abs(r)>1.9,r*7,0),0,255).astype("uint8")).resize((W,H),0).convert("RGBA"); d=ImageDraw.Draw(bg); ch=json.load(open("novos/t_mer_ggggcc/tela.json"))[2]; X,Y=960,820
    t=lambda D,x,y,s,k:D.text((x,y),s,font=f(k),fill="white",stroke_width=6,stroke_fill=(30,42,60),anchor="mm"); d.ellipse((X-140,Y-44,X+140,Y+44),fill=(138,160,182)); t(d,X,980,"Set Caçador do Norte, com a espada e o broquel do Capitão",56)
    def quadro(q,dr,tit):
        o=bg.copy(); t(ImageDraw.Draw(o),X,80,tit,84); g=q_("mer_ggggcc",q,dr); g=g.resize((g.width*z,g.height*z),0); px,py=X-g.width//2,int(Y-g.height*(1-ch)); o.alpha_composite(g.crop((max(0,-px),max(0,-py),g.width,g.height)),(max(0,px),max(0,py))); return o.convert("RGB")
    S=[(q,dr,"Parado") for dr in range(8) for q in(0,2,4)]+[(6+k%8,dr,"Andando") for dr in range(8) for k in range(8)]+[(q,dr,"Atacando") for dr in(0,1,2,7,4) for q in range(14,24)]+[(min(q,35),1,"Morrendo") for q in range(24,45)]
    p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","1920x1080","-r","10","-i","-","-c:v","libx264","-pix_fmt","yuv420p","-crf","17","-r","30",R+"itens-gelo-no-pirata.mp4"],stdin=subprocess.PIPE)
    for a in S: p.stdin.write(quadro(*a).tobytes())
    p.stdin.close(); assert p.wait()==0; I=Image.new("RGB",(1920,2160)); I.paste(quadro(19,2,"Atacando").resize((960,540)),(0,0)); I.paste(quadro(35,1,"Morrendo").resize((960,540)),(960,0)); I.paste(quadro(9,4,"Andando").resize((960,540)),(0,540)); I.paste(quadro(17,7,"Atacando").resize((960,540)),(960,540)); I.crop((0,0,1920,1080)).save("v23v.png")
if __name__=="__main__": [globals()[n]() for n in sys.argv[1:]]
