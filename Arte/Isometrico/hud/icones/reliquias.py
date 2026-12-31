"""33 relíquias soltas e 18 runas em pedra, 52 x 52 sem fundo, para usar em dobro. reliquias.py <pasta de saída>"""
import os,sys
from icones import *
TEAL=R('10383c 1c6468 2c9890 68ccb4 d4f4e0'); MARINHO=R('101838 1c2c64 30489c 5878d0 a4c0f4'); LARANJA=R('6c2408 a84410 e07820 f8ac48 ffe0a0'); ACO=R('343c6c 5868a4 8898cc bccaf0 ffffff')
el=lambda x,y,rx,ry:(lambda d:d.ellipse(((x-rx)*2,(y-ry)*2,(x+rx)*2,(y+ry)*2),fill=255)); po=lambda *q:(lambda d:d.polygon([(x*2,y*2) for x,y in q],fill=255))
def giro(i,g): i=i.rotate(-g,expand=True,resample=Image.NEAREST); return i.crop(i.getbbox())
def de(i,x=0,y=0,e=1.):
    i=i.convert('RGBA'); i=i.resize((round(i.width*e),round(i.height*e)),0); f=Image.new('RGBA',(N,N)); f.paste(i,(x*2,y*2),i); p=P(); p.a=np.array(f).astype(float); return p
def poe(p,i,x,y,e=1.):
    """cola outra peça centrada em (x, y)"""
    i=i.convert('RGBA'); i=i.resize((max(1,round(i.width*e)),max(1,round(i.height*e))),0); f=Image.fromarray(p.a.astype(np.uint8)); f.alpha_composite(i,(max(0,round(x*2-i.width/2)),max(0,round(y*2-i.height/2)))); p.a=np.array(f).astype(float); return p
# ─── Tenda ───
def moeda_furada():
    p=P().ov(44,56,42,42,OURO,7,1.5).ov(44,56,33,33,OURO[:4],4,1.2)
    for k in range(8): a=k*math.pi/4+.2; p.linha([(44+math.cos(a)*18,56+math.sin(a)*18),(44+math.cos(a)*28,56+math.sin(a)*28)],4,OURO[4] if k in(4,5,6) else OURO[1])
    p.ov(44,56,14,14,OURO[:3],3).fura(el(44,56,9.5,9.5)); return p.lin([(44,50),(56,30),(74,24),(84,8)],6,SANGUE,3).lin([(74,24),(94,30)],6,SANGUE,3).pol([(80,2),(90,2),(92,14),(80,14)],SANGUE[2:],2).img()
def dado():
    p=P().pol([(50,4),(94,27),(50,51),(6,27)],OSSO[2:],3,.5,.15).pol([(6,27),(50,51),(50,98),(6,73)],OSSO[1:4],3,.5).pol([(94,27),(50,51),(50,98),(94,73)],OSSO[:3],3,.5)
    for q in([(6,27),(50,51),(94,27)],[(50,51),(50,96)]): p.linha(q,2.2,OSSO[4])
    for x,y in((28,27),(39,21),(50,15),(50,40),(61,34),(72,28)): p.ov(x,y,5.6,3.2,SANGUE[:3],1)
    for x,y in((17,45),(28,63),(39,80)): p.ov(x,y,4.2,6,NEGRO[:2],1)
    for x,y in((62,56),(62,80),(82,45),(82,69)): p.ov(x,y,4.2,6,NEGRO[:2],1)
    return p.img()
def martelo():
    p=P().lin([(50,30),(50,95)],10,PAU,4,1.4)
    for y in(74,81,88): p.linha([(44,y),(56,y+3)],2.4,COURO[0])
    p.pol([(14,8),(80,8),(80,38),(14,38)],FERRO,8,1.4).pol([(80,14),(98,20),(98,28),(80,34)],FERRO,4,1.2).pol([(8,5),(20,5),(20,41),(8,41)],FERRO[1:],4,1.3).pol([(42,5),(58,5),(58,42),(42,42)],OURO,4,1.3); p.ov(50,23,4,4,AGUA[1:],2); return giro(p.img(),38)
def bota_velha():
    p=de(bota(R('2c1c18 4a3024 6c4a34 8c6c4c b49870'))); p.pol([(38,60),(56,58),(58,76),(40,78)],R('5c3c5c 84587c ac80a0'),3)
    for x,y in((38,63),(39,72),(46,58),(56,64),(57,73),(48,78)): p.linha([(x-3,y),(x+3,y)],1.6,OSSO[4])
    p.ov(65,72,8.5,6.5,NEGRO[:1],1).ov(66,73,5,4.4,R('a86048 e09878'),2)
    for y in(24,33,42): p.linha([(48,y),(64,y+4)],2.4,OSSO[3])
    return p.img()
def lanterna():
    p=P().lin(arco(50,20,15,15,180,360),5,FERRO,3).pol([(30,22),(70,22),(80,36),(20,36)],COBRE,5,1.3).pol([(24,36),(76,36),(72,82),(28,82)],AMBAR,14,1.5,.1)
    poe(p,chama(),50,62,.38)
    for q in([(24,36),(28,82)],[(76,36),(72,82)]): p.lin(q,6,COBRE,3)
    p.linha([(26,58),(74,58)],2.4,COBRE[1]); return p.pol([(20,80),(80,80),(84,96),(16,96)],COBRE,5,1.3).img()
def sino():
    p=P().lin(arco(50,12,9,9,0,359),5,OURO,3).ov(52,86,11,10,FERRO,5,1.4).pol([(50,16),(64,20),(74,34),(78,60),(92,78),(92,86),(8,86),(8,78),(22,60),(26,34),(36,20)],OURO,14,1.5).pol([(6,76),(94,76),(94,87),(6,87)],OURO,4,1.4).linha([(27,40),(73,40)],3,OURO[0])
    p.linha([(66,87),(60,72),(68,62),(58,52),(64,42)],4,NEGRO[0]); return p.linha([(68,87),(63,72),(71,62)],1.4,OURO[4]).img()
def cantil():
    p=P().lin([(22,34),(8,12),(34,4),(66,4),(92,12),(78,34)],6,COURO,3).pol([(40,8),(60,8),(60,28),(40,28)],PAU,4,1.3).pol([(37,18),(63,18),(63,26),(37,26)],FERRO,3).ov(50,60,38,37,COURO,14,1.4).ov(50,60,29,28,COURO[1:],6)
    for a in range(16): p.ov(50+33.5*math.cos(a*math.pi/8),60+32.5*math.sin(a*math.pi/8),1.8,1.8,OSSO[3:],1)
    return poe(p,gota(AGUA),50,59,.4).img()
def ampulheta():
    p=P().pol([(26,16),(74,16),(70,38),(55,50),(70,62),(74,84),(26,84),(30,62),(45,50),(30,38)],GELO[1:],7,1.2).pol([(33,30),(67,30),(64,38),(51,49),(49,49),(36,38)],AMBAR[2:],4).pol([(30,82),(70,82),(62,68),(50,60),(38,68)],AMBAR[2:],4).linha([(50,46),(50,66)],2.6,AMBAR[3]).linha([(34,20),(37,36)],3,GELO[4])
    for x in(20,80): p.lin([(x,14),(x,86)],6,ROXO,3,1.4).ov(x,50,5,6,OURO,3)
    for y in(9,91): p.pol([(12,y-7),(88,y-7),(88,y+7),(12,y+7)],ROXO,5,1.4).linha([(14,y),(86,y)],2,OURO[3])
    return giro(p.img(),16)
def contrato():
    p=P().pol([(14,12),(84,8),(88,84),(20,92)],OSSO[2:],10,.8).lin([(12,13),(86,8)],12,OSSO[1:],4,1.3).lin([(18,92),(90,85)],12,OSSO[1:],4,1.3)
    for y,b in((26,74),(35,70),(44,76),(53,58)): p.linha([(26,y),(b,y-3)],2.6,PAU[1])
    p.linha([(28,74),(34,64),(38,75),(44,66),(50,73),(58,68)],2.6,AZUL[1]); p.pol([(66,66),(74,66),(76,92),(70,87),(64,92)],SANGUE,2).pol(estrela(70,64,9,13,10.5),SANGUE,4,1.5); return poe(p,estrelap(OURO),70,64,.13).img()
# ─── Natural ───
def coroa():
    p=P().pol([(8,86),(4,34),(24,54),(34,16),(50,46),(66,8),(76,52),(97,30),(92,86)],OURO,9,1.5).pol([(8,70),(92,70),(92,90),(8,90)],OURO,5,1.4)
    for x,y,r in((4,30,SANGUE),(34,13,SANGUE),(97,27,SANGUE)): p.ov(x,y+1,5,5,r,3)
    for x,r in((24,VERDE),(50,SANGUE),(76,VERDE)): p.ov(x,80,7,6,r,3,1.4)
    p.fura(lambda d:[el(*q)(d) for q in((101,31,15,14),(91,46,8,8),(56,2,9,10),(59,17,6,6),(97,92,10,9),(84,98,8,7))]); return p.linha([(62,22),(70,20)],2,OURO[0]).img()
def ovo():
    p=P().pol(curva(lambda t:(50+35*math.sin(t)*(1+.12*math.cos(t)),50-46*math.cos(t)),0,2*math.pi,50),AMBAR,20,1.5)
    p.ov(50,58,25,27,AMBAR[1:4],16,1.1); poe(p,giro(luzp(X['Formiga'],R('3c1404 58240a 7c3a10')),-20),50,58,84/X['Formiga'].width)
    return p.ov(36,26,8,11,AMBAR[4:],3).ov(66,84,8,4,AMBAR[3:4],2).img()
def presa(r=OSSO,cabo=COURO):
    q=[(92,64),(66,74),(42,66),(24,44),(14,8),(4,40),(10,66),(28,88),(56,98),(94,94)]
    p=P().pol(q,r,9,1.5).pol([(70,71),(96,61),(98,97),(72,98)],cabo,6,1.3)
    for x in(76,84,92): p.linha([(x,66),(x+1,98)],2,OURO[3])
    p.fura(po((0,40),(14,44),(8,52),(17,58),(4,62))).linha([(20,60),(32,68),(30,78)],2.2,r[0]).linha([(40,74),(48,84)],2.2,r[1]); return p.img()
def ferrao():
    p=P().ov(38,30,33,28,AMBAR,12,1.5)
    for a in(0,1,2): x=26+a*15; p.cor(lambda d,x=x:d.line([(q[0]*2,q[1]*2) for q in arco(x-14,30,14,34,-85,85)],fill=255,width=13),NEGRO[1])
    p.pol([(52,40),(68,30),(82,56),(95,95),(70,74)],NEGRO,7,1.6).pol([(60,40),(66,37),(84,70),(94,94),(76,72)],NEGRO[3:],3); return poe(p,gota(VENENO),66,88,.2).img()
def lingua():
    p=P().lin([(22,8),(40,30),(66,34),(74,52),(54,64),(32,60),(22,74),(38,90),(66,88),(86,76)],19,SANGUE,8,1.5).linha([(26,12),(42,31),(66,36),(72,52),(54,62),(32,60),(24,74),(38,88),(66,86)],2.6,SANGUE[0]).ov(86,75,14,12,SANGUE,6,1.4)
    for x,y in((32,26),(60,30),(46,68),(30,82),(60,92),(82,72)): p.ov(x,y,2.6,2.2,SANGUE[4:],1)
    p.pol([(6,2),(34,2),(32,16),(8,16)],PAU,4,1.3).ov(20,9,3.4,3.4,FERRO[2:],2); return p.img()
def pele():
    q=[(50,8),(62,2),(72,14),(94,10),(98,26),(78,38),(80,60),(97,78),(84,90),(66,78),(56,82),(52,99),(46,82),(34,78),(16,90),(3,78),(20,60),(22,38),(2,26),(6,10),(28,14),(38,2)]
    p=P().pol(q,ESPIRITO[1:],12,1.2).pol([(38,34),(62,34),(64,68),(50,76),(36,68)],ESPIRITO[3:],6,.8)
    for s in(-1,1):
        for y,a in((28,3),(42,6),(56,4),(68,0)): x=50+s*30; p.pol([(x,y-4),(50+s*10,y+a),(x,y+3)],MARINHO[:2],2)
        p.linha([(50+s*38,14),(50+s*32,24)],4,MARINHO[0]).linha([(50+s*40,76),(50+s*33,84)],4,MARINHO[0])
    return p.img()
def clava():
    p=P().lin([(50,60),(50,96)],12,PAU,4,1.4).pol([(40,64),(26,38),(26,14),(38,3),(62,3),(74,14),(74,38),(60,64)],PAU,13,1.6)
    for y in(78,84,90): p.linha([(43,y),(57,y+3)],2.6,OSSO[2])
    p.pol([(27,40),(73,40),(68,51),(32,51)],FERRO,4,1.3)
    for x,y,s in((26,14,-1),(25,31,-1),(74,14,1),(75,31,1)): p.pol([(x,y-6),(x+s*15,y-3),(x,y+6)],FERRO[1:],3,1.5)
    for x,y in((41,16),(58,22),(44,31)): p.pol(estrela(x,y,4,8,4.4),FERRO[1:],3,1.7)
    return giro(p.linha([(52,8),(58,14)],2,PAU[0]).img(),36)
def pluma(r,w=60,h=180):
    p=P().pol([(50,0),(66,16),(70,48),(62,78),(50,88),(38,78),(30,48),(34,16)],r,9,1.4).lin([(50,8),(50,99)],3,r[-1:],2)
    for y in(26,42,58,72): p.linha([(50,y),(32,y-13)],2,r[0]).linha([(50,y),(68,y-13)],2,r[0])
    return p.img().resize((w,h),0)
def escudo_penas():
    p=P()
    for k,g in enumerate(range(-140,141,28)): r=(SANGUE,VERDE,AMBAR)[k%3]; i=giro(pluma(r,34,84),g); a=math.radians(g); poe(p,i,50+34*math.sin(a),50-34*math.cos(a))
    p.ov(50,50,31,31,OURO,5,1.4).ov(50,50,26,26,COURO,8,1.3)
    for k in range(8): a=k*math.pi/4; p.pol([(50+math.cos(a-.25)*9,50+math.sin(a-.25)*9),(50+math.cos(a)*23,50+math.sin(a)*23),(50+math.cos(a+.25)*9,50+math.sin(a+.25)*9)],(TEAL if k%2 else OSSO)[2:],2)
    return p.ov(50,50,9,9,OURO,4,1.5).img()
def gorro():
    p=P().pol([(8,82),(12,54),(24,28),(44,10),(64,6),(80,16),(94,36),(99,62),(90,70),(82,52),(74,42),(80,62),(82,82)],SANGUE,13,1.7).linha([(74,42),(64,30),(48,30)],3,SANGUE[0]).linha([(26,42),(34,60)],2.6,SANGUE[1]).linha([(44,20),(56,16)],2.4,SANGUE[4])
    p.pol([(4,78),(86,78),(90,96),(2,96)],SANGUE[:3],6,1.6).pol([(26,50),(44,46),(47,62),(30,66)],COURO[1:],3)
    for a in((29,53),(37,51),(44,57),(33,64),(41,62)): p.linha([(a[0]-2.5,a[1]),(a[0]+2.5,a[1])],1.6,OSSO[4])
    for x in range(12,84,12): p.pol(estrela(x,87,4,5,2.4),OURO[2:],2)
    return p.img()
def trompa():
    c=[(8,12),(12,36),(24,56),(44,68),(66,64),(80,48),(86,28)]; e=[3,5,7.5,10,13,16,19]; L_,R_=[],[]
    for i,(x,y) in enumerate(c):
        a,b=c[max(0,i-1)],c[min(6,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; g=math.hypot(dx,dy); L_.append((x-dy/g*e[i],y+dx/g*e[i])); R_.append((x+dy/g*e[i],y-dx/g*e[i]))
    p=P().lin([(14,40),(20,96),(56,98),(72,70)],4,COURO,3).pol(L_+R_[::-1],OSSO,11,1.7)
    for k,w in((1,7),(3,8),(5,9)): p.lin([L_[k],R_[k]],w,OURO,3,1.5)
    for k in(2,4): p.linha([L_[k],R_[k]],2.2,OSSO[1])
    p.ov(6,9,6,6,OURO,3,1.4).ov(87,24,20,10,OURO,4,1.4).ov(87,23,15,6.5,NEGRO[:1],2); return p.ov(44,68,4.5,4.5,SANGUE[1:],2).img()
def pegada():
    p=P().pol([(8,18),(30,4),(74,6),(94,24),(96,74),(76,95),(26,96),(5,78)],PEDRA[:4],10,1.2)
    b=lambda e,r:[p.pol([(50+(x-50)*e,48+(y-48)*e) for x,y in((42,16),(54,14),(62,22),(60,38),(68,56),(58,68),(36,68),(30,56),(40,40),(36,24))],r,4)]
    b(1.12,NEGRO[:1]); b(.96,FOLHA[2:])
    for x,y,g in((30,75,5),(40,80,4.6),(50,81,4.6),(60,79,5),(70,73,7)): p.ov(x,y,g+1.6,g+1.6,NEGRO[:1],1).ov(x,y,g,g,FOLHA[3:],2)
    return p.linha([(78,12),(84,30),(78,40)],2.2,PEDRA[0]).linha([(12,60),(22,66)],2.2,PEDRA[0]).img()
def semente():
    p=P().lin([(50,52),(48,34),(54,18)],6,FOLHA,3,1.4).pol([(53,22),(60,4),(84,2),(82,20),(66,28)],FOLHA,7,1.5).pol([(48,36),(38,18),(16,16),(20,34),(36,42)],FOLHA,7,1.5).linha([(55,21),(78,7)],2,FOLHA[4]).linha([(46,35),(22,20)],2,FOLHA[4])
    p.pol([(50,44),(72,50),(82,68),(72,88),(50,98),(28,88),(18,68),(28,50)],PAU,14,1.5).pol([(50,46),(56,58),(48,66),(56,76),(49,92),(44,76),(40,66),(46,58)],VENENO[3:],3)
    return p.linha([(28,60),(26,76),(34,88)],2.4,PAU[0]).linha([(70,58),(74,74),(66,87)],2.4,PAU[0]).img()
# ─── Gelo ───
def frasco(dentro,rolha=PAU,gola=OURO,r=None):
    """garrafa redonda de vidro com alguma coisa dentro"""
    p=P().pol([(38,2),(62,2),(60,20),(40,20)],rolha,4,1.3).pol([(38,18),(62,18),(62,36),(38,36)],GELO[1:],5,1.2).ov(50,64,36,34,GELO[1:],8,1.2).ov(50,64,30,28,(r if r is not None else MARINHO)[:3],12,1.)
    dentro(p); p.lin(arco(50,64,28,26,185,235),4.5,GELO[4:],2).ov(71,78,4,3,GELO[3:],1); return p.pol([(34,26),(66,26),(66,34),(34,34)],gola,4,1.3).img()
uivo=lambda:frasco(lambda p:poe(poe(p,anel(ESPIRITO),52,74,.24),X['lobo'],51,64,1.06/ (X['lobo'].width/100)),r=MARINHO)
def saco_fundo():
    p=P().pol([(26,38),(74,38),(92,60),(94,84),(80,98),(20,98),(6,84),(8,60)],COURO,17,1.5).ov(50,32,33,14,COURO[1:],6,1.4).ov(50,32,26,9.5,NEGRO[:1],2)
    for x,y,g in((38,31,1.6),(52,35,1.4),(62,30,1.6),(46,28,1.2)): p.ov(x,y,g,g,ESPIRITO[4:],1)
    p.lin([(18,44),(50,53),(82,44)],5,ROXO,3,1.4).pol([(76,44),(88,58),(80,62),(72,48)],ROXO,3); p.pol([(56,68),(74,66),(76,84),(58,86)],ROXO[1:4],3)
    for x,y in((57,72),(58,81),(75,70),(75,80),(66,67),(67,85)): p.linha([(x-2.5,y),(x+2.5,y)],1.6,OSSO[4])
    return p.ov(48,12,11,11,OURO,5,1.5).ov(48,12,6,6,OURO[1:3],2).img()
def pena_aco():
    return giro(P().pol([(50,0),(66,18),(72,44),(66,72),(54,84),(46,84),(34,72),(28,44),(34,18)],ACO,8,1.6).pol([(50,2),(50,82),(38,72),(31,44),(36,20)],ACO[2:],4).cor(lambda d:[d.line([(100,y*2),((50+s*24)*2,(y-16)*2)],fill=255,width=4) for y in(28,42,56,70) for s in(-1,1)],ACO[0]).fura(lambda d:[po((74,46),(60,50),(73,53))(d),po((26,60),(40,60),(28,68))(d)]).lin([(50,12),(50,99)],4,ACO[3:],2).pol([(44,84),(56,84),(55,92),(45,92)],OURO,3,1.4).img(),32)
def escama():
    p=P().pol([(50,98),(16,72),(6,40),(18,12),(50,2),(82,12),(94,40),(84,72)],TEAL,14,1.6)
    for e in(.76,.52,.28): p.lin([(50+(x-50)*e,2+(y-2)*e) for x,y in((8,42),(18,72),(50,97),(82,72),(92,42))],3,TEAL[:1],1)
    p.linha([(50,4),(50,94)],2.4,TEAL[4]).ov(28,24,8,6,TEAL[4:],3)
    for x,y,g,a in((70,18,20,.5),(84,30,16,.9),(60,10,15,.1)): p.pol([(x-6*math.cos(a),y-6*math.sin(a)),(x+g*math.sin(a),y-g*math.cos(a)),(x+6*math.cos(a),y+6*math.sin(a)),(x-4,y+9)],GELO[1:],3,1.6)
    return p.img()
def veu():
    p=P().pol([(50,12),(74,18),(86,40),(92,70),(99,96),(84,90),(74,99),(66,88),(68,60),(62,38),(50,32),(38,38),(32,60),(34,88),(26,99),(16,90),(1,96),(8,70),(14,40),(26,18)],MARINHO,9,1.8).pol([(50,30),(63,38),(69,60),(66,86),(50,94),(34,86),(31,60),(37,38)],NEGRO[:1],2)
    for s_ in(-1,1):
        for q in([(30,30),(38,58),(42,88)],[(22,26),(28,52),(28,90)]): p.lin([(50+s_*x,y) for x,y in q],4,MARINHO[2:],3,1.4)
        for x,y in((24,64),(36,76),(30,44)): p.pol(estrela(50+s_*x,y,4,5.5,2),GELO[4:],1)
        p.pol([(50+s_*x,y) for x,y in((12,50),(5,53),(6,57),(13,54))],ESPIRITO[3:],1)
    p.pol([(20,30),(18,16),(28,20),(32,4),(42,16),(50,0),(58,16),(68,4),(72,20),(82,16),(80,30),(64,24),(50,22),(36,24)],GELO,5,1.6).lin([(20,31),(36,25),(50,23),(64,25),(80,31)],4,OURO,3,1.4); return p.ov(50,24,5.5,6.5,AGUA,3,1.5).img()
def marfim():
    p=P()
    for s in(-1,1):
        f=lambda q:[(50+s*x,y) for x,y in q]; p.pol(f([(6,18),(30,18),(38,44),(34,72),(16,98),(20,66),(16,42)]),OSSO,8,1.6)
        for y in(40,50,60): p.linha(f([(17,y+3),(37,y)]),2.4,OSSO[1])
        p.pol(f([(4,8),(32,8),(33,24),(5,24)]),OURO,5,1.4)
    return p.lin([(18,8),(50,2),(82,8)],5,MARINHO[1:],3).pol([(42,10),(58,10),(58,30),(50,38),(42,30)],MARINHO,4,1.3).linha([(50,14),(50,31)],2.6,OURO[3]).linha(arco(50,23,6,7,10,170),2.4,OURO[3]).img()
def coracao_gelado():
    p=de(coracao(GELO))
    for q in([(50,18),(38,42),(52,58),(48,92)],[(38,42),(12,36)],[(52,58),(84,44)],[(38,42),(24,66)]): p.linha(q,2.6,GELO[0])
    p.pol([(52,22),(68,14),(82,30),(62,44)],GELO[3:],3).pol([(18,24),(30,14),(40,22),(28,36)],GELO[4:],2).ov(48,55,8,9,AGUA[:3],3)
    for x,y,g in((18,46,26),(33,60,26),(66,60,28),(80,46,22)): p.pol([(x-6,y),(x+6,y),(x,y+g)],GELO[2:],2,1.5)
    return p.img()
def anzol():
    p=P().lin([(70,18),(70,62)]+arco(46,62,24,28,0,175),10,FERRO,5,1.5).pol([(16,64),(22,36),(42,60),(30,58),(27,66)],FERRO,4,1.6).lin(arco(70,12,8,8,0,359),5,FERRO,3,1.4)
    p.lin([(70,4),(52,2),(40,12),(24,8),(8,18)],5,PAU[1:],3,1.4)
    for y in(27,33,39): p.lin([(63,y),(77,y+2)],4,SANGUE[1:],2)
    return p.pol([(62,42),(50,58),(56,64),(66,54)],SANGUE,4,1.4).pol([(77,42),(92,54),(86,62),(75,54)],SANGUE,4,1.4).img()
def frasco_escuro():
    def d(p): p.ov(50,72,29,20,SANGUE[:4],8,1.1).ov(50,59,27,6,SANGUE[2:],2); [p.ov(x,y,g,g,SANGUE[3:],1) for x,y,g in((34,74,2.6),(66,70,3),(58,84,2))]; poe(p,X['Esqueleto'],50,70,36*2/X['Esqueleto'].width)
    return frasco(d,OSSO,COURO,NEGRO)
def peitoral():
    p=P().pol([(22,8),(38,14),(50,24),(62,14),(78,8),(94,26),(84,42),(86,72),(72,92),(50,98),(28,92),(14,72),(16,42),(6,26)],AZUL,13,1.6).pol([(22,8),(38,14),(50,24),(62,14),(78,8),(80,16),(62,24),(50,34),(38,24),(20,16)],OURO,3,1.4).pol([(16,68),(84,68),(83,77),(17,77)],OURO,3,1.4).linha([(50,34),(50,66)],2.4,AZUL[0]).ov(50,72,7,7,GELO,3,1.5)
    p.linha([(80,18),(62,36),(70,46),(48,58),(56,66)],5,NEGRO[0]).linha([(82,20),(65,37),(73,47),(52,59)],1.6,AZUL[4])
    for x,y,a in((14,28,-.6),(86,30,.7),(84,84,2.2)): p.pol([(x-6*math.cos(a),y-6*math.sin(a)),(x+20*math.sin(a),y-20*math.cos(a)),(x+6*math.cos(a),y+6*math.sin(a))],GELO[1:],3,1.6)
    return p.img()
def osso():
    p=P().lin([(22,50),(78,50)],20,OSSO,8,1.5)
    for x,y in((14,38),(14,62),(86,38),(86,62)): p.ov(x,y,13,14,OSSO,8,1.5)
    for x in(34,64): p.pol([(x-6,37),(x+6,37),(x+6,63),(x-6,63)],FERRO,4,1.4).ov(x,45,2,2,FERRO[4:],1).ov(x,56,2,2,FERRO[4:],1)
    p.linha([(46,42),(52,50),(47,58)],2.2,OSSO[0]).lin([(64,63),(66,78),(60,90)],4,SANGUE[1:],2).lin([(66,64),(76,76),(76,90)],4,SANGUE[1:],2); return giro(p.img(),-38)
sopro=lambda:frasco(lambda p:poe(p,chama(ESPIRITO),50,64,.52),FERRO,FERRO,MARINHO)
REL=[('Tenda',[('Moeda furada',moeda_furada),('Dado viciado',dado),('Martelo do pedreiro',martelo),('Bota velha',bota_velha),('Lanterna',lanterna),('Sino rachado',sino),('Cantil',cantil),('Ampulheta',ampulheta),('Contrato assinado',contrato)]),
 ('Natural',[('Coroa roída',coroa),('Ovo âmbar',ovo),('Presa lascada',presa),('Ferrão',ferrao),('Língua seca',lingua),('Pele listrada',pele),('Clava do Ogro',clava),('Escudo de penas',escudo_penas),('Gorro vermelho',gorro),('Trompa',trompa),('Pegada ao contrário',pegada),('Semente viva',semente)]),
 ('Gelo',[('Uivo preso',uivo),('Saco sem fundo',saco_fundo),('Pena de aço',pena_aco),('Escama fria',escama),('Véu',veu),('Marfim',marfim),('Coração gelado',coracao_gelado),('Anzol',anzol),('Frasco escuro',frasco_escuro),('Peitoral partido',peitoral),('Osso do cerco',osso),('Sopro engarrafado',sopro)])]
CHEFE=dict(zip([n for _,l in REL[1:] for n,_ in l],'Rei Rato|Formiga Rainha|Javali de Guerra|Rainha Vespa|Sapo-Boi|Tigre Fantasma|Ogro|Rainha Amazona|Saci Velho|Centauro Capitão|Curupira Ancião|Ent Ancião|Lobo Alfa|Duende Ladrão-Mor|Rainha Harpia|Serpente Anciã|Dama da Nevasca|Morsa Almirante|Yeti|Ipupiara Rei|Capelobo Ancião|General Congelado|Mamute de Cerco|Dragão de Gelo'.split('|')))
# ─── Runas: o sinal é riscado na pedra (linhas de 0 a 100) e brilha na cor do efeito ───
_=lambda *q:list(q)
SINAL={'Eco de dor':(ROXO,[arco(50,50,9,9,0,360),arco(50,50,22,22,-60,60),arco(50,50,22,22,120,240),arco(50,50,36,36,-50,50),arco(50,50,36,36,130,230)]),
'Crítico brutal':(SANGUE,[_((50,8),(50,92)),_((14,30),(86,70)),_((86,30),(14,70)),_((38,20),(50,8),(62,20)),_((38,80),(50,92),(62,80))]),
'Toque venenoso':(VENENO,[_((50,6),(74,46),(76,62),(64,78),(50,82),(36,78),(24,62),(26,46),(50,6)),_((38,58),(46,66)),_((62,54),(54,66)),_((50,82),(50,97))]),
'Brasa':(FOGO,[_((50,94),(24,80),(20,56),(36,38),(40,56),(54,8),(62,38),(78,54),(76,80),(50,94)),_((50,90),(42,74),(52,60),(58,76),(50,90))]),
'Geada':(GELO,[_((50,6),(50,94)),_((12,28),(88,72)),_((88,28),(12,72)),_((38,12),(50,24),(62,12)),_((38,88),(50,76),(62,88)),_((12,44),(26,36),(24,20)),_((88,56),(74,64),(76,80)),_((88,44),(74,36),(76,20)),_((12,56),(26,64),(24,80))]),
'Faísca':(RAIO,[_((64,4),(28,54),(52,54),(36,96),(76,40),(50,40),(64,4))]),
'Corte fundo':(SANGUE,[_((12,56),(56,8)),_((20,82),(84,14)),_((46,92),(90,44))]),
'Óleo':(R('54467a 7c68b0 a890dc d0c0f8 f4ecff'),[_((50,6),(76,48),(76,66),(64,80),(36,80),(24,66),(24,48),(50,6)),_((8,94),(30,90),(50,95),(70,90),(92,94)),arco(48,58,13,13,60,150)]),
'Peso':(AMBAR,[_((24,40),(76,40),(90,92),(10,92),(24,40)),arco(50,26,15,16,-215,35),_((36,66),(64,66)),_((50,56),(50,78))]),
'Quebra-casco':(ACO,[_((50,94),(14,68),(12,16),(50,6),(88,16),(86,68),(50,94)),_((58,10),(42,36),(60,48),(40,68),(52,90))]),
'Caçador':(FOLHA,[_((8,92),(88,12)),_((62,8),(92,8),(92,38)),arco(18,82,70,70,-88,-2),_((14,16),(84,86))]),
'Carrasco':(SANGUE,[_((50,4),(50,98)),_((50,24),(74,8),(90,20),(94,42),(86,62),(72,68),(50,48)),_((50,24),(26,8),(10,20),(6,42),(14,62),(28,68),(50,48))]),
'Corrente':(AGUA,[[(32+c*28-b*15,32+c*28+b*15) for c,b in((math.cos(k*math.pi/12),math.sin(k*math.pi/12)) for k in range(25))],[(68+c*28-b*15,68+c*28+b*15) for c,b in((math.cos(k*math.pi/12),math.sin(k*math.pi/12)) for k in range(25))]]),
'Estouro':(FOGO,[estrela(50,50,8,45,24)+[(50,5)],arco(50,50,9,9,0,360)]),
'Ganância':(OURO,[arco(50,50,42,42,0,360),_((66,30),(48,26),(34,36),(48,50),(64,58),(56,74),(34,70)),_((50,16),(50,84))]),
'Medo':(ROXO,[_((14,94),(14,42),(28,14),(50,6),(72,14),(86,42),(86,94),(70,80),(50,94),(30,80),(14,94)),arco(36,44,6,8,0,360),arco(64,44,6,8,0,360),arco(50,68,7,8,0,360)]),
'Silêncio':(VENTO,[_((2,44),(24,56),(50,60),(76,56),(98,44)),_((20,34),(16,74)),_((40,38),(38,82)),_((60,38),(62,82)),_((80,34),(84,74))]),
'Sede':(R('8c1430 d02848 ff5870 ff9ca0 ffe4e0'),[_((14,14),(86,14),(80,46),(62,60),(38,60),(20,46),(14,14)),_((50,60),(50,90)),_((26,92),(74,92)),_((18,32),(82,32))])}
PEDRAS=[[(20,6),(54,2),(82,10),(94,40),(90,78),(70,97),(28,96),(8,76),(6,34)],[(30,3),(70,5),(92,24),(93,64),(80,92),(46,98),(14,88),(6,54),(12,18)],[(16,14),(48,2),(80,6),(95,32),(92,72),(74,94),(36,98),(10,84),(5,46)]]
def runa(n):
    cor,tr=SINAL[n]; k=list(SINAL).index(n); q=PEDRAS[k%3]; p=P().pol([(x,min(99,y+2)) for x,y in q],NEGRO[:2],3).pol(q,R('26283a 3c4056 5a6078 80889c b0b8c8'),12,1.5); m=lambda t:[(50+(x-50)*.58,49+(y-50)*.6) for x,y in t]
    rnd=random.Random(k)
    for i in range(3): x,y=q[rnd.randrange(9)]; x,y=50+(x-50)*.9,50+(y-50)*.9; p.linha([(x,y),(x+(50-x)*.22+rnd.uniform(-5,5),y+(50-y)*.22+rnd.uniform(-5,5))],2,(38,40,58))
    for t in tr: p.linha(m(t),12,tuple(cor[0]*.75))
    for t in tr: p.linha(m(t),7.4,tuple(cor[2]))
    for t in tr: p.linha(m(t),3.4,tuple(cor[4]))
    return p.img()
def pronto(i,s=50): X['_']=i; return camada('_',s)
def apagada(i): a=np.array(i).astype(float); l=a[...,:3]@[.3,.59,.11]; a[...,:3]=np.stack([l*.42+14,l*.42+13,l*.44+18],2); return Image.fromarray(a.astype(np.uint8))
def tudo(): return {n:pronto(f()) for _,l in REL for n,f in l},{n:pronto(runa(n),48) for n in SINAL}
def folhas(rel,run,S):
    from PIL import ImageFont; F=lambda s:ImageFont.truetype(D+'/../../../../TD/Assets/Resources/Hud/Fonte/Jersey10.ttf',s)
    def casa(o,d,i,n,x,y,sub='',cor=(240,234,226)):
        d.rectangle((x,y,x+148,y+148),fill=(44,34,34),outline=(120,86,54),width=4); o.paste(i.resize((104,104),0),(x+22,y+22),i.resize((104,104),0)); d.text((x+74,y+168),n,font=F(27),fill=cor,anchor='mm'); sub and d.text((x+74,y+194),sub,font=F(22),fill=(170,158,150),anchor='mm')
    def nova(t,h): o=Image.new('RGB',(1500,h),(24,20,26)); d=ImageDraw.Draw(o); d.text((50,18),t,font=F(64),fill=(255,214,110)); return o,d
    o,d=nova('RELÍQUIAS',1690); y=100
    for t,l in REL:
        d.text((50,y),dict(Tenda='VENDIDAS NA TENDA',Natural='CHEFES DO NATURAL',Gelo='CHEFES DO GELO')[t],font=F(36),fill=(210,200,190)); y+=46
        for k,(n,_) in enumerate(l): casa(o,d,rel[n],n,86+k%6*236-(0),y+k//6*224,CHEFE.get(n,''))
        y+=224*2+20
    d.text((50,y),'NA ESTANTE, ANTES DE ACHAR',font=F(36),fill=(210,200,190)); y+=46
    o2=Image.new('RGB',(1500,y+190),(24,20,26)); o2.paste(o,(0,0)); d=ImageDraw.Draw(o2)
    for k,n in enumerate(('Coroa roída','Ovo âmbar','Escudo de penas','Uivo preso','Véu','Anzol')): casa(o2,d,apagada(rel[n]),'???',86+k*236,y)
    o2.save(S+'/Reliquias.png'); o,d=nova('RUNAS',870); y=112
    for k,n in enumerate(SINAL): casa(o,d,run[n],n,86+k%6*236,y+k//6*236,'já existe' if k<3 else '')
    o.save(S+'/Runas.png')
if __name__=='__main__':
    S=sys.argv[1]; os.makedirs(S,exist_ok=True); rel,run=tudo(); assert len(rel)==33 and len(run)==18
    for i in [*rel.values(),*run.values()]: assert i.size==(T,T) and set(np.unique(np.array(i)[...,3]))<={0,255}
    folhas(rel,run,S)
