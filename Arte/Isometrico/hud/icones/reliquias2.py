"""36 relíquias dos chefes do Magma, do Deserto e da Sombria, no mesmo kit das primeiras. reliquias2.py <pasta de saída>"""
import os,sys
from reliquias import *
LAVA=R('3c1010 8c2410 e05818 ffa832 fff0a0'); CARVAO=R('1c1418 342830 54444c 7c686c b0a09c'); AREIA=R('6c4420 a07038 cc9c58 ecc888 fff0c8'); PRATA=R('3c4460 6c7898 a4b0c8 d8e0f0 ffffff'); LAPIS=R('101c58 1c38a0 3060d8 6498f8 c0dcff'); PODRE=R('28301c 485430 6c7c48 98a868 ccd4a0'); ABOBORA=R('6c2008 b04408 e87414 ffa43c ffe090'); PALHA=R('5c3c10 94681c c89c34 ecc860 fff0a8'); NOITE=R('140c24 281c44 443068 6c5098 a890d0')
m2=lambda q:[(100-x,y) for x,y in q]
def anelp(p,x,y,rx,ry,w,r,a=0,b=359): return p.lin(arco(x,y,rx,ry,a,b),w,r,max(2,w*.5),1.4)
# ─── Magma ───
def espelho():
    p=P().lin([(50,68),(50,96)],11,COBRE,4,1.4)
    for s in(0,1): f=m2 if s else list; p.pol(f([(30,14),(14,2),(18,26)]),COBRE,4,1.5)
    p.ov(50,38,34,36,COBRE,7,1.5).ov(50,38,26,28,NEGRO[:3],6); poe(p,chama(LAVA),50,40,.42)
    p.linha([(33,30),(44,18)],3,OSSO[4]).linha([(36,38),(42,32)],2,OSSO[4])
    return p.ov(50,76,8,5,OURO,3,1.5).ov(50,96,8,4,COBRE,3,1.4).img()
def calice():
    p=P().pol([(18,18),(82,18),(76,44),(62,58),(38,58),(24,44)],OURO,12,1.6).pol([(45,56),(55,56),(54,82),(46,82)],OURO,4,1.4).ov(50,67,9,5,SANGUE,3,1.5).ov(50,90,26,8,OURO,5,1.5).ov(50,18,32,10,OURO,4,1.3).ov(50,18,26,6.5,SANGUE[1:4],3)
    p.pol([(64,22),(74,20),(73,46),(69,54),(65,44)],SANGUE,3,1.5)
    for x in(34,50): p.ov(x,40,4.5,5.5,SANGUE[1:],2,1.4)
    return p.img()
def faixa():
    p=P().pol([(74,50),(94,62),(99,92),(86,84),(78,97),(68,66)],SANGUE,5,1.4).pol([(66,52),(76,70),(70,99),(60,88),(48,94),(56,62)],SANGUE[:4],5,1.4)
    p.pol([(4,20),(36,26),(70,30),(76,54),(36,50),(2,42)],SANGUE,8,1.3).linha([(5,26),(70,36)],2.4,OURO[3]).linha([(4,38),(72,49)],2.4,OURO[3]).ov(74,44,10,14,SANGUE,5,1.6)
    poe(p,X['Esqueleto'],36,37,.28); return p.linha([(82,62),(90,80)],2.2,SANGUE[0]).linha([(66,68),(64,86)],2.2,SANGUE[0]).img()
def coleira():
    p=P(); anelp(p,50,44,40,26,14,COURO)
    for x,y,g in((14,62,-130),(32,74,-155),(68,74,155),(86,62,130)):
        a=math.radians(g); dx,dy=math.sin(a),-math.cos(a); p.pol([(x-dy*7-dx*4,y+dx*7-dy*4),(x+dx*19,y+dy*19),(x+dy*7-dx*4,y-dx*7-dy*4)],FERRO,3,1.6)
    for x,y in((12,32),(30,21),(50,18),(70,21),(88,32)): p.ov(x,y,3.4,3.4,FERRO[2:],2)
    p.pol([(42,60),(58,60),(58,78),(42,78)],OURO,4,1.4); return p.ov(50,86,12,12,OURO,5,1.5).pol([(50,77),(56,88),(50,94),(44,88)],LAVA[1:],3).img()
def cauda():
    p=P().lin([(12,88),(34,90),(56,80),(66,60),(58,42),(60,26)],20,LAVA[:4],8,1.5).ov(14,86,10,11,LAVA[:4],6,1.5).ov(10,86,6,8,SANGUE[:3],3)
    for x,y in((26,84),(40,82),(53,74),(60,60),(54,46)): p.ov(x,y,4.4,3.6,NEGRO[:3],2)
    return poe(p,chama(),66,24,.5).img()
def adaga_ritual():
    lam=[(50,98),(40,84),(56,72),(40,58),(54,46),(42,34),(58,34),(68,46),(56,58),(70,70),(58,84)]
    p=P().pol(lam,CARVAO[1:],5,1.5).linha([(50,38),(60,47),(48,58),(62,71),(50,84)],3,LAVA[3]).lin([(28,34),(72,34)],9,OURO,4,1.5).lin([(50,8),(50,30)],10,SANGUE,4,1.4)
    for y in(14,20,26): p.linha([(44,y),(56,y+2)],2,OURO[3])
    p.ov(50,7,8,8,OURO,4,1.5).ov(50,34,5,5,LAVA[1:],2)
    for x in(28,72): p.ov(x,34,5.5,5.5,OURO,3,1.5)
    return giro(p.img(),38)
def nucleo():
    a=[(44,4),(20,12),(5,38),(10,70),(30,92),(42,84),(34,66),(46,50),(36,34),(48,18)]; b=[(58,8),(82,16),(97,44),(90,74),(70,97),(50,90),(46,68),(58,52),(48,36),(60,22)]
    p=P().ov(50,50,26,34,LAVA[2:],10).pol(a,CARVAO,9,1.5).pol(b,CARVAO,9,1.5)
    for q in(a[5:]+[a[0]],b[5:]+[b[0]]): p.linha(q,3.4,LAVA[3])
    for q in([(36,34),(24,38),(16,32)],[(34,66),(22,70)],[(58,52),(72,48),(84,56)],[(50,88),(66,80)],[(72,48),(76,34)]): p.linha(q,2.6,LAVA[2])
    return p.img()
def ferradura():
    p=P().lin(arco(50,42,31,33,150,390),19,FERRO,8,1.5).lin([(21,56),(26,86)],19,FERRO,7,1.5).lin([(79,56),(74,86)],19,FERRO,7,1.5)
    for s in(0,1): f=m2 if s else list; p.pol(f([(17,76),(36,74),(37,96),(18,96)]),LAVA[1:],5,1.3)
    for x,y in((21,50),(25,66),(29,24),(50,12),(71,24),(79,50),(75,66)): p.ov(x,y,3.2,4,NEGRO[:1],1)
    return poe(p,chama(),50,58,.3).img()
def chama_azul():
    p=P().pol([(20,64),(80,64),(72,88),(28,88)],CARVAO[1:],9,1.5).ov(50,64,33,9,CARVAO[1:],4,1.3).ov(50,64,26,6,NEGRO[:1],2); poe(p,chama(AGUA),50,36,.76).ov(50,92,24,6,CARVAO[1:],4,1.4)
    for x in(34,50,66): p.pol([(x,72),(x+5,78),(x,84),(x-5,78)],AGUA[2:],2)
    return p.img()
def casco():
    p=P().pol([(2,68),(20,58),(80,58),(98,68),(88,86),(64,92),(36,92),(12,86)],AREIA[:4],7,1.4).pol([(6,66),(10,42),(26,20),(50,12),(74,20),(90,42),(94,66),(50,76)],CARVAO[1:],14,1.5)
    for q in([(36,26),(64,26),(74,46),(50,60),(26,46)],): p.pol(q,CARVAO[2:],6,1.5)
    for q in([(36,26),(64,26),(74,46),(50,60),(26,46),(36,26)],[(36,26),(30,18)],[(64,26),(70,18)],[(74,46),(92,50)],[(26,46),(8,50)],[(50,60),(50,75)]): p.linha(q,5,LAVA[1]).linha(q,2.2,LAVA[3])
    for x in(20,36,64,80): p.linha([(x,76),(x+(x-50)*.08,89)],2.4,AREIA[0])
    return p.linha([(50,16),(44,34),(54,40),(48,56)],3.4,NEGRO[0]).img()
def olho_fogo():
    p=P().pol(arco(50,62,48,42,180,360)+arco(50,42,48,42,0,180),LAVA,8,1.3); poe(p,chama(),50,18,.34).ov(50,52,30,29,OSSO[3:],12,1.3).ov(50,52,20,21,LAVA[1:],8,1.5).ov(50,52,6,18,NEGRO[:1],3).ov(42,42,4.5,5,OSSO[4:],2)
    return p.lin(arco(50,60,46,36,190,350),5,SANGUE[:3],3).lin(arco(50,44,46,36,10,170),5,SANGUE[:3],3).img()
def vulcao():
    p=P().pol([(38,26),(62,26),(74,52),(96,92),(4,92),(26,52)],CARVAO,13,1.6).pol([(36,26),(64,26),(66,36),(58,40),(56,58),(50,48),(44,70),(41,44),(34,38)],LAVA[1:],4,1.3).linha([(62,44),(74,68),(72,80)],3.4,LAVA[2]).linha([(28,62),(22,80)],3,LAVA[2]); poe(p,chama(),50,16,.34)
    for x,y,g in((22,20,5),(78,16,6),(86,34,4)): p.ov(x,y,g,g,CARVAO[1:],3,1.5).ov(x-1,y-1,g*.4,g*.4,LAVA[3:],1)
    return p.pol([(2,88),(98,88),(92,99),(8,99)],OURO,4,1.4).img()
# ─── Deserto ───
def cranio_rei():
    p=P(); poe(p,X['Esqueleto'],50,60,154/X['Esqueleto'].height); return p.pol([(22,30),(16,2),(34,16),(50,0),(66,16),(84,2),(78,30)],OURO,6,1.6).ov(50,22,5,5,SANGUE,3,1.5).ov(32,24,3,3,AGUA[1:],2).ov(68,24,3,3,AGUA[1:],2).img()
def escaravelho():
    p=P()
    for s in(0,1):
        f=m2 if s else list
        for q in([(34,40),(14,32),(8,16)],[(30,58),(8,58),(2,70)],[(34,74),(18,84),(18,98)]): p.lin(f(q),6,OURO[:4],3,1.5)
    p.ov(50,20,17,13,LAPIS,6,1.5).ov(50,36,26,13,OURO,6,1.5)
    for s in(0,1): f=m2 if s else list; p.pol(f([(49,42),(26,42),(18,62),(26,84),(49,97)]),LAPIS,10,1.6).linha(f([(40,46),(33,64),(40,84)]),2.4,OURO[3])
    return p.linha([(50,42),(50,96)],3,OURO[3]).ov(50,35,6,6,SANGUE,3,1.5).ov(43,16,3,3,OURO[3:],1).ov(57,16,3,3,OURO[3:],1).img()
def garra():
    p=P().pol([(40,2),(60,2),(62,40),(38,40)],AMBAR[:4],8,1.5)
    for q in([(42,36),(22,46),(14,62)],[(50,38),(50,60)],[(58,36),(78,46),(86,62)]): p.lin(q,15,AMBAR[:4],6,1.5)
    for q in([(6,58),(22,62),(22,78),(34,92),(12,84)],[(42,58),(58,58),(56,78),(48,98),(42,78)],[(94,58),(78,62),(78,78),(66,92),(88,84)]): p.pol(q,NEGRO[1:],5,1.7)
    for y in(12,21,30): p.linha([(41,y),(59,y)],2.6,AMBAR[0])
    for a in([(28,40),(33,50)],[(72,40),(67,50)],[(44,50),(56,50)]): p.linha(a,2.4,AMBAR[0])
    return p.pol([(36,0),(64,0),(64,9),(36,9)],SANGUE,3,1.5).img()
def cauda_escorpiao():
    p=P()
    for x,y,g in((22,90,11),(40,88,12),(57,80,12.5),(68,64,12.5),(68,46,12),(56,31,11)): p.ov(x,y,g,g*.92,ABOBORA[:4],6,1.6)
    p.ov(36,26,15,13,ABOBORA[:4],7,1.6).pol([(26,18),(38,36),(20,44),(6,60),(10,38)],NEGRO,4,1.7); return poe(p,gota(VENENO),9,76,.24).img()
def faixa_mumia():
    p=P().pol([(58,70),(99,76),(97,92),(54,92)],AREIA[1:],5,1.3).pol([(8,24),(72,24),(72,84),(8,84)],AREIA[1:],13,1.3).ov(40,84,32,11,AREIA[1:],5,1.2)
    for y in(38,52,66,80): p.linha(arco(40,y,32,8,0,180),2.6,AREIA[0])
    p.ov(40,24,32,13,AREIA[2:],4,1.2)
    for k in(23,14): p.linha(arco(40,24,k,k*.4,0,360),2.2,AREIA[0])
    p.ov(40,24,6,3,NEGRO[:1],1).linha([(66,82),(96,85)],2,AREIA[1]); p.fura(lambda d:[po((99,76),(90,80),(99,84))(d),po((99,84),(91,88),(99,93))(d)])
    return p.pol(arco(38,62,19,12,180,360)+arco(38,56,19,12,0,180),TEAL[1:],3).ov(38,59,12,6.5,OSSO[4:],2).ov(38,59,5,6,NEGRO[:1],1).lin([(30,68),(26,79)],3.4,TEAL[1:],2).img()
def olho_pedra():
    p=P().ov(50,50,45,45,PEDRA,16,1.5).ov(50,50,31,24,VERDE,7,1.4).ov(50,50,25,18,AMBAR,7,1.4).ov(50,50,5,17,NEGRO[:1],2).ov(41,43,4,4,AMBAR[4:],1)
    for q in([(50,5),(44,16),(54,24)],[(94,54),(84,58),(80,70)],[(14,76),(26,74),(32,84)]): p.linha(q,2.4,PEDRA[0])
    for a in(20,70,110,160,200,250,290,340): p.ov(50+38*math.cos(math.radians(a)),50+38*math.sin(math.radians(a)),3.2,3.2,VERDE[1:],2)
    return p.img()
def chifre():
    r=R('28242c 4c444c 7c7078 b4a8a4 ece4d4'); q=[(8,98),(4,78),(14,60),(38,50),(62,44),(78,28),(80,2),(95,22),(97,48),(82,70),(56,80),(36,86),(30,98)]
    p=P().pol(q,r,10,1.6)
    for a,b in(((20,57),(36,85)),((36,51),(50,81)),((52,47),(66,77)),((66,40),(82,69)),((76,30),(95,50))): p.linha([a,b],2.4,r[0])
    p.pol([(0,74),(18,62),(40,90),(34,99),(4,99)],OURO,6,1.5).linha([(6,72),(36,97)],2.4,OURO[0]); return p.ov(18,86,6,6,SANGUE,3,1.5).img()
def boneco():
    r=R('3c2c1c 6c5230 9c7c48 c8a86c ecd8a0'); p=P()
    for q,(x,y) in(([(50,46),(14,36)],(8,34)),([(50,46),(86,36)],(92,34)),([(44,66),(32,92)],(30,95)),([(56,66),(68,92)],(70,95))):
        p.lin(q,13,r,5,1.5)
        for k in(-5,0,5): p.lin([(x,y),(x+(k if y>50 else (-5 if x<50 else 5)),y+(4 if y>50 else k))],2.6,PALHA[2:],1)
        a,b=q[1]; p.linha([(a+(7 if a<50 else -7)-5*(y>50)+1,b-6),(a+(4 if a<50 else -4)+5*(y>50),b+4)],3,SANGUE[2])
    p.pol([(34,42),(66,42),(68,74),(32,74)],r,8,1.5).pol([(32,8),(60,4),(70,16),(66,38),(38,40),(30,26)],r,9,1.5)
    for x,y in((42,20),(58,18)): p.ov(x,y,6,6,NEGRO[:1],2).ov(x,y,2.4,2.4,SANGUE[3:],1)
    p.linha([(40,32),(62,30)],2.4,NEGRO[0])
    for x in(44,50,56): p.linha([(x,28),(x,35)],1.8,NEGRO[0])
    for y in(50,57,64): p.lin([(33,y+2),(67,y-2)],3.6,SANGUE[1:],2)
    return p.lin([(54,58),(82,86)],3,FERRO[2:],2).ov(84,88,5.5,5.5,SANGUE[1:],3,1.5).linha([(66,8),(70,2)],2,r[1]).img()
def lampada():
    p=P().lin(arco(84,58,12,14,-110,130),6,OURO,3,1.5).pol([(2,40),(12,38),(28,54),(50,50),(74,50),(84,62),(70,80),(44,82),(24,74)],OURO,12,1.6).pol([(40,80),(64,80),(72,94),(32,94)],OURO,4,1.5).pol([(38,50),(50,40),(62,50)],OURO,4,1.4).ov(50,37,4.5,4.5,SANGUE[1:],2)
    p.ov(54,65,8,6,LAPIS,3,1.5); return poe(p,nuvem(AGUA),18,20,.3).ov(8,31,5,5,AGUA[2:],3).ov(34,8,5,4,AGUA[2:],3).img()
def pepita():
    p=P().pol([(30,16),(56,8),(82,22),(95,48),(84,78),(54,94),(22,86),(5,60),(12,34)],OURO,11,1.7)
    for q in([(30,16),(42,38),(12,34)],[(42,38),(68,34),(82,22)],[(68,34),(74,62),(95,48)],[(42,38),(38,66),(74,62)],[(38,66),(22,86)],[(74,62),(54,94)]): p.linha(q,2,OURO[1])
    for x in(40,62): p.ov(x,52,5,7,NEGRO[:1],2).ov(x-1,49,2,2,OSSO[4:],1)
    return p.linha(arco(51,62,7,5,20,160),2.4,OURO[0]).pol(estrela(84,14,4,13,4),OSSO[4:],2).pol(estrela(10,16,4,8,2.6),OSSO[4:],2).img()
def dente():
    p=P().pol([(14,24),(28,10),(72,10),(86,24),(76,54),(58,98),(44,80),(26,54)],OSSO,14,1.7).pol([(10,10),(28,2),(74,2),(92,12),(88,30),(70,24),(56,32),(40,24),(24,32),(12,28)],SANGUE,7,1.5)
    return p.linha([(44,38),(50,56),(46,68)],2.4,OSSO[1]).linha([(68,36),(62,56)],2.4,OSSO[1]).ov(34,42,3,7,OSSO[4:],2).img()
def mascara():
    p=P().pol([(50,2),(76,10),(90,40),(98,80),(74,92),(26,92),(2,80),(10,40),(24,10)],OURO,11,1.4)
    for s in(0,1):
        f=m2 if s else list
        for a,b,c,d in(((24,22),(14,36),(13,42),(26,30)),((25,38),(10,50),(8,58),(26,48)),((26,56),(6,66),(4,75),(28,66)),((30,74),(12,84),(24,90),(34,84))): p.pol(f([a,b,c,d]),LAPIS,3,1.3)
    p.pol([(30,26),(70,26),(74,50),(64,76),(50,84),(36,76),(26,50)],OURO[1:],13,1.6)
    for x in(39,61): p.ov(x,46,8,4.5,OSSO[4:],2).ov(x,46,3.5,4.5,NEGRO[:1],1)
    for s in(0,1): f=m2 if s else list; p.linha(f([(30,38),(46,39)]),3,LAPIS[0]).linha(f([(31,46),(22,50)]),2.4,LAPIS[0])
    p.linha([(50,46),(50,58)],2.4,OURO[1]).linha([(43,67),(57,67)],3,OURO[0]).pol([(44,80),(56,80),(54,99),(46,99)],LAPIS,3,1.5); return p.pol([(45,26),(43,8),(50,0),(57,8),(55,26)],SANGUE,3,1.5).img()
# ─── Sombria ───
def novelo():
    p=P().ov(48,48,40,40,BRANCO,15,1.3)
    for k in(-26,-13,0,13,26): w=math.sqrt(1600-k*k); p.linha(arco(48,48+k,w,10,10,170),2,BRANCO[1]).linha(curva(lambda t:(48+k+6*math.sin(t),48+math.cos(t)*w),0,math.pi,16),1.6,BRANCO[0])
    p.lin([(74,78),(88,88),(76,96),(96,98)],3.4,BRANCO[2:],2); return poe(p,luzp(X['Aranha'],R('140c1c 2c1c34 5c2438 b02838')),46,46,.5).img()
def varinha():
    p=P().lin([(30,96),(60,44)],8,PAU,3,1.5)
    for k in(0,1,2): x,y=35+k*8,87-k*14; p.linha([(x-4,y-4),(x+5,y+1)],2.4,FOLHA[3])
    p.pol([(56,54),(40,50),(36,38),(52,42)],FOLHA,3,1.5)
    for a in range(0,360,72): t=math.radians(a-90); p.ov(66+17*math.cos(t),28+17*math.sin(t),11.5,11.5,ROXO[1:],6,1.5)
    p.ov(66,28,8.5,8.5,OURO[1:],4,1.5)
    for x,y,g in((24,18,11),(92,62,10),(30,70,0),(86,84,6)): g and p.pol(estrela(x,y,4,g,g*.3),OURO[3:],2)
    return p.img()
def mao_podre():
    p=P(); poe(p,luzp(X['mao'],PODRE),50,48,.9); p.pol([(26,76),(74,76),(70,92),(60,86),(52,98),(44,88),(32,95)],COURO[:4],4,1.4)
    for x,y in((38,58),(60,64)): p.ov(x,y,5,4,ROXO[:3],2).ov(x,y,2,2,VENENO[3:],1)
    return p.img()
def chapeu():
    p=P().ov(50,74,48,17,PALHA,8,1.4).pol([(24,72),(32,32),(44,8),(60,4),(56,20),(70,38),(78,72)],PALHA,13,1.6)
    for q in([(40,24),(34,58)],[(52,16),(50,56)],[(60,34),(66,58)],[(10,78),(26,80)],[(38,86),(44,80)],[(64,86),(60,80)],[(88,80),(76,78)]): p.linha(q,2,PALHA[1])
    p.pol([(25,58),(76,58),(79,72),(50,78),(22,72)],SANGUE,4,1.4); poe(p,giro(pluma(NEGRO,34,84),38),80,42)
    for x,y in((2,70),(96,80),(20,88)): p.lin([(x,y),(x+(4 if x<50 else -4),y-10)],3,PALHA[2:],2)
    return p.img()
def pente():
    p=P()
    for k in range(9): x=12+k*9.5; p.pol([(x-3,48),(x+3,48),(x+1.4,94-abs(k-4)*2.5),(x-1.4,94-abs(k-4)*2.5)],PRATA,2,1.6)
    p.pol([(5,54),(6,34),(22,20),(38,26),(50,10),(62,26),(78,20),(94,34),(95,54)],PRATA,8,1.6).linha([(10,47),(90,47)],2,PRATA[0])
    p.ov(50,32,7.5,8.5,AGUA,4,1.5)
    for x in(24,76): p.ov(x,35,4.5,4.5,AGUA,3,1.5)
    return p.lin([(68,50),(74,66),(66,80),(78,98)],2.2,PRATA[3:],1).img()
def apito():
    p=P().lin([(70,30),(90,16),(70,4),(40,6),(20,22)],4,SANGUE,2,1.4).pol([(8,40),(60,30),(78,36),(60,52),(14,58)],PAU,7,1.6).ov(66,58,27,26,PAU,12,1.6).ov(66,58,12,11,NEGRO[:1],3).pol([(30,33),(42,31),(40,45),(32,46)],NEGRO[:1],2)
    p.linha([(12,42),(15,57)],3,OURO[3]).linha(arco(66,58,20,19,20,160),2.4,OURO[2]); poe(p,giro(pluma(NEGRO,32,76),160),28,78); return p.ov(20,60,4,4,SANGUE[1:],2).img()
def abobora():
    p=P()
    for x,w in((22,21),(78,21),(36,22),(64,22),(50,20)): p.ov(x,60,w,35,ABOBORA,11,1.5)
    p.pol([(44,28),(42,14),(52,2),(62,4),(56,16),(58,28)],VERDE[:4],4,1.5)
    for s in(0,1): f=m2 if s else list; p.pol(f([(22,56),(30,40),(44,58)]),OURO[3:],3)
    p.pol([(50,58),(55,67),(45,67)],OURO[3:],2); return p.pol([(16,70),(30,74),(36,70),(44,76),(54,70),(62,76),(70,72),(84,70),(70,88),(60,84),(50,91),(40,84),(30,88)],OURO[3:],4).img()
def caldeirao():
    p=P().lin([(26,84),(20,97)],8,CARVAO,3).lin([(74,84),(80,97)],8,CARVAO,3).ov(50,62,42,33,NEGRO,15,1.6).ov(50,38,40,12,NEGRO[1:],5,1.5).ov(50,37,33,8.5,VENENO[1:],4)
    for x,y,g in((34,28,8),(54,22,10),(68,32,6),(44,8,5),(64,6,3.5)): p.ov(x,y,g,g,VENENO[1:],4,1.5)
    for x in(41,63): p.ov(x,60,8,8,VERDE,4,1.5).ov(x,60,4.4,4.4,OSSO[4:],2).ov(x,60,2.2,3.6,NEGRO[:1],1)
    p.ov(52,70,18,9,VERDE,5,1.5); p.linha([(38,71),(52,74),(66,71)],2.2,VERDE[0]); anelp(p,6,50,5,8,4,FERRO); return anelp(p,94,50,5,8,4,FERRO).img()
def asa_pedra():
    p=P().pol([(84,98),(70,76),(56,86),(48,66),(32,76),(26,54),(6,58),(12,30),(34,8),(62,4),(88,14),(97,44),(95,76)],PEDRA,11,1.5)
    for q in([(88,16),(70,76)],[(84,14),(48,66)],[(76,10),(26,54)],[(64,6),(8,56)]): p.lin(q,4.5,PEDRA[1:],3,1.6)
    p.pol([(80,14),(92,0),(96,18)],PEDRA[1:],3,1.5).linha([(90,40),(82,52),(90,62),(84,76)],2.4,PEDRA[0])
    for x,y in((36,22),(44,16),(62,62)): p.ov(x,y,5,3,FOLHA[1:],2)
    return p.img()
def lua():
    p=P().ov(50,58,40,40,PRATA,13,1.5).fura(el(64,48,30,30)).lin([(38,20),(46,6),(64,2),(84,8)],3.6,PRATA[1:],2).ov(36,21,5,5,PRATA,2,1.5)
    for x,y in((20,62),(36,86),(25,40)): p.ov(x,y,4,3.6,PRATA[1:3],2)
    return p.pol([(40,80),(48,70),(46,54),(54,44),(60,28),(66,16),(69,28),(82,30),(80,37),(70,42),(74,56),(76,80)],NOITE[1:],5,1.6).ov(69,31,2,2,AMBAR[3:],1).img()
def caixinha():
    p=P().pol([(8,54),(70,54),(70,92),(8,92)],ROXO,8,1.4).pol([(70,54),(92,42),(92,78),(70,92)],ROXO[:4],6,1.2).pol([(8,54),(30,42),(92,42),(70,54)],NEGRO[:2],3).pol([(30,42),(92,42),(86,14),(24,14)],ROXO,7,1.3).pol([(35,37),(85,37),(81,19),(31,19)],AGUA[:3],4)
    for q in([(8,54),(70,54),(92,42)],[(70,54),(70,92)],[(8,92),(70,92),(92,78)]): p.linha(q,3,OURO[3])
    p.ov(39,73,8,8,OURO,4,1.5).lin([(92,62),(99,62),(99,52)],3.4,OURO,2).ov(58,28,8,8,OURO[3:],3).ov(62,26,6.5,7,AGUA[:2],2)
    for x,y in((22,20),(8,34)): p.ov(x-4,y+9,5,4,OURO[2:],2).lin([(x,y+8),(x,y-9),(x+8,y-5)],2.6,OURO[2:],1)
    return p.img()
def livro():
    p=P().pol([(18,8),(78,4),(88,82),(28,92)],NOITE,8,1.5).pol([(28,92),(88,82),(90,92),(32,99),(20,90)],OSSO[1:],3).pol([(18,8),(28,5),(38,90),(28,92),(20,86)],NOITE[:3],4,1.3)
    for x,y,a in((75,7,1),(84,78,1),(36,11,0),(42,87,0)): p.ov(x,y,5.5,5.5,OURO,3,1.5)
    poe(p,luzp(X['Esqueleto'],VENENO),58,45,.42)
    for y in(24,48,70): p.linha([(20+y*.11,y),(31+y*.11,y-1.5)],3,OURO[2])
    return p.pol([(76,38),(96,36),(97,48),(78,50)],FERRO,3,1.5).img()
REL2=[('Magma',[
('Espelho de brasa',espelho,'Diabrete-Mor','8% de chance de o golpe de uma tropa acertar duas vezes'),
('Cálice vermelho',calice,'Morcego Rei','Tropas corpo a corpo se curam em 6% do dano que causam'),
('Faixa de guerra',faixa,'Orc Senhor da Guerra','Tropas com menos de 30% de vida batem 30% mais forte'),
('Coleira de três',coleira,'Cérbero','8% de chance de o golpe acertar mais 2 inimigos perto'),
('Cauda em brasa',cauda,'Salamandra Rainha','Quem morre pegando fogo deixa fogo no chão'),
('Adaga do ritual',adaga_ritual,'Sumo Cultista','Quando uma tropa morre, as que estão perto se curam 15%'),
('Núcleo partido',nucleo,'Golem','12% de chance de o tiro da torre se partir em outro alvo'),
('Ferradura quente',ferradura,'Mula Infernal','8% de chance de o golpe de uma tropa pôr fogo no inimigo'),
('Chama azul',chama_azul,'Elemental Azul','Fogo causa 20% mais dano'),
('Casco rachado',casco,'Tartaruga Vulcão','Tropas paradas no posto levam 12% menos dano'),
('Olho de fogo',olho_fogo,'Boitatá Ancestral','8% de chance de cegar: o inimigo erra o próximo golpe'),
('Pedra do vulcão',vulcao,'Senhor do Vulcão','A cada 25 mortes, uma pedra de lava cai nos inimigos')]),
('Deserto',[
('Crânio coroado',cranio_rei,'Esqueleto Rei','12% de chance de a tropa não morrer e ficar com 1 de vida'),
('Escaravelho de ouro',escaravelho,'Escaravelho Dourado','Golpes pelas costas causam 20% mais dano'),
('Garra do abutre',garra,'Abutre Rei','Inimigos com menos de 25% de vida levam 20% mais dano'),
('Cauda do escorpião',cauda_escorpiao,'Escorpião Imperador','Inimigos envenenados batem 15% mais fraco'),
('Faixa sagrada',faixa_mumia,'Múmia Sacerdotisa','Inimigos se curam só pela metade'),
('Olho de pedra',olho_pedra,'Naga Rainha','4% de chance de virar o inimigo em pedra por 2 segundos'),
('Chifre do labirinto',chifre,'Minotauro','Bater no mesmo alvo soma 4% de dano por golpe, até 20%'),
('Boneco amarrado',boneco,'Corpo-seco Ancião','Quem mata uma tropa sua perde 15% da própria vida'),
('Lâmpada',lampada,'Gênio Maior','Cada onda sorteia um bônus: dano, velocidade ou ouro'),
('Pepita viva',pepita,'Mãe-do-ouro Real','Mineiros trazem 15% mais ouro'),
('Dente do verme',dente,'Verme Colossal','Inimigos andam 20% mais devagar no começo da estrada'),
('Máscara do Faraó',mascara,'Faraó','Cada chefe morto levanta 2 múmias que lutam por você')]),
('Sombria',[
('Novelo de teia',novelo,'Viúva-Negra','Torres têm 8% de chance de prender o alvo por 1 segundo'),
('Varinha da fada',varinha,'Rainha Fada','Seus poderes causam 20% mais dano'),
('Mão podre',mao_podre,'Zumbi Gigante','Quem bate em uma tropa sua fica 10% mais fraco por 3 s'),
('Chapéu de palha',chapeu,'Rei Espantalho','Inimigos que atacam de longe erram 12% dos tiros'),
('Pente de prata',pente,'Banshee','8% de chance de o golpe interromper o ataque do inimigo'),
('Apito da Matinta',apito,'Matinta Anciã','Tropas e torres têm 6% a mais de chance de crítico'),
('Abóbora acesa',abobora,'Cavaleiro sem Cabeça','10% de chance de o inimigo explodir ao morrer'),
('Caldeirão',caldeirao,'Bruxa-Mestra','3% de chance de virar o inimigo em sapo por 3 segundos'),
('Asa de pedra',asa_pedra,'Gárgula Guardiã','Tropas juntas dividem entre si 20% do dano'),
('Lua de prata',lua,'Lobisomem Alfa','Quem mata um inimigo ataca 20% mais rápido por 3 s'),
('Caixinha de ninar',caixinha,'Cuca Rainha','4% de chance de o golpe fazer o inimigo dormir'),
('Livro dos mortos',livro,'Lich','10% de chance de a tropa morta voltar como esqueleto')])]
def tudo2(): return {n:pronto(f()) for _,l in REL2 for n,f,_,_ in l}
def folha2(rel,S):
    from PIL import ImageFont; F=lambda s:ImageFont.truetype(D+'/../../../../TD/Assets/Resources/Hud/Fonte/Jersey10.ttf',s)
    o=Image.new('RGB',(1800,3*1110+110),(24,20,26)); d=ImageDraw.Draw(o); d.text((50,18),'RELÍQUIAS DOS CHEFES',font=F(64),fill=(255,214,110)); y=106
    for t,l in REL2:
        d.text((50,y),{'Magma':'MAGMA','Deserto':'DESERTO','Sombria':'SOMBRIA'}[t],font=F(44),fill=(210,200,190))
        for k,(n,_,c,e) in enumerate(l):
            x,v=50+k%4*430,y+56+k//4*344; d.rectangle((x+123,v,x+287,v+164),fill=(44,34,34),outline=(120,86,54),width=4); i=rel[n].resize((156,156),0); o.paste(i,(x+127,v+4),i)
            d.text((x+205,v+186),n,font=F(34),fill=(240,234,226),anchor='mm'); d.text((x+205,v+216),c,font=F(25),fill=(170,158,150),anchor='mm'); ls=['']
            for w in e.split(): ls=ls[:-1]+[(ls[-1]+' '+w).strip()] if d.textlength((ls[-1]+' '+w).strip(),font=F(27))<395 else ls+[w]
            for j,s in enumerate(ls): d.text((x+205,v+248+j*28),s,font=F(27),fill=(150,214,150),anchor='mm')
        y+=1110
    o.save(S+'/Reliquias_novas.png')
if __name__=='__main__':
    S=sys.argv[1]; os.makedirs(S,exist_ok=True); rel=tudo2(); assert len(rel)==36 and [len(l) for _,l in REL2]==[12]*3
    for i in rel.values(): assert i.size==(T,T) and set(np.unique(np.array(i)[...,3]))<={0,255}
    folha2(rel,S)
