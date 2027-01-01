"""Quadros prontos (novos/j6_*) -> folhas de 8 direcoes do jogo. exporta.py <Assets/Sprites/Isometrico> [nomes]"""
import sys,os,json,glob,numpy as np
from PIL import Image
B=6; PPU=32; ACOES=[("parado",0,6,.2),("correr",6,8,.07),("atacar",14,10,.09),("morrer",24,12,.1)]; GOLPE=6; CARGA=[("carregar",36,8,.07),("largar",44,6,.11),("carga",50,1,1.)]   # so os trabalhadores
NOME=dict(orc="Orc",ogro="Ogro",minotauro="Minotauro",golem="Golem",espantalho="Espantalho",amazona="Amazona",pirata="Pirata",chefe="ChefeGoblin",esqueleto="Esqueleto",zumbi="Zumbi",tigre="Tigre",rato="Rato",harpia="Harpia",fada="Fada",lobo="Lobo",formiga="Formiga",aranha="Aranha",
    anao_f="AnaoMago",anao_ff="AnaoMagoFeminina",anao_b="AnaoBucaneiro",anao_bf="AnaoBucaneiroFeminina",anao_g="AnaoGuerreiro",anao_gf="AnaoGuerreiroFeminina",anao_m="AnaoMineiro",anao_mf="AnaoMineiroFeminina",elfo_c="ElfoMago",elfo_cf="ElfoMagoFeminina",elfo_a="ElfoAssassino",elfo_af="ElfoAssassinoFeminina",elfo_m="ElfoMineiro",elfo_mf="ElfoMineiroFeminina",gob_l="GoblinLanceiro",gob_lf="GoblinLanceiroFeminina",gob_m="GoblinMineiro",gob_mf="GoblinMineiroFeminina",hum_g="HumanoGuerreiro",hum_gf="HumanoGuerreiroFeminina",hum_m="HumanoMineiro",hum_mf="HumanoMineiroFeminina",hum_a="HumanoArqueiro",hum_af="HumanoArqueiroFeminina",hum_f="HumanoFeiticeiro",hum_ff="HumanoFeiticeiroFeminina",gob_g="Goblin",gob_gf="GoblinFeminina",gob_bm="GoblinFeiticeiro",gob_b="GoblinFeiticeiroFeminina")
NOME.update({n:n.capitalize() for n in "duende morsa serpente espirito cavaleiro yeti ipupiara capelobo mamute dragao javali vespa sapo centauro ent saci curupira diabrete cao morcego salamandra tartaruga elemental cultista senhor boitata mula escaravelho escorpiao mumia verme naga abutre genio farao fantasma lobisomem bruxa gargula lich cuca matinta".split()},corposeco="CorpoSeco",maedoouro="MaeDoOuro",semcabeca="SemCabeca",lobo_alfa="LoboAlfa",ladrao_mor="LadraoMor",rainha_harpia="RainhaHarpia",serpente_ancia="SerpenteAncia",dama_nevasca="DamaNevasca",morsa_almirante="MorsaAlmirante",ipupiara_rei="IpupiaraRei",capelobo_anciao="CapeloboAnciao",general_congelado="GeneralCongelado",mamute_cerco="MamuteCerco",rei_rato="ReiRato",formiga_rainha="FormigaRainha",javali_guerra="JavaliGuerra",rainha_vespa="RainhaVespa",sapo_boi="SapoBoi",tigre_fantasma="TigreFantasma",rainha_amazona="RainhaAmazona",saci_velho="SaciVelho",centauro_capitao="CentauroCapitao",curupira_anciao="CurupiraAnciao",diabrete_mor="DiabreteMor",morcego_rei="MorcegoRei",orc_senhor="OrcSenhor",cerbero="Cerbero",salamandra_rainha="SalamandraRainha",sumo_cultista="SumoCultista",mula_infernal="MulaInfernal",elemental_azul="ElementalAzul",tartaruga_vulcao="TartarugaVulcao",boitata_ancestral="BoitataAncestral",esqueleto_rei="EsqueletoRei",escaravelho_dourado="EscaravelhoDourado",abutre_rei="AbutreRei",escorpiao_imperador="EscorpiaoImperador",mumia_sacerdotisa="MumiaSacerdotisa",naga_rainha="NagaRainha",corposeco_anciao="CorpoSecoAnciao",genio_maior="GenioMaior",maedoouro_real="MaeDoOuroReal",verme_colossal="VermeColossal",viuva_negra="ViuvaNegra",rainha_fada="RainhaFada",zumbi_gigante="ZumbiGigante",rei_espantalho="ReiEspantalho",banshee="Banshee",matinta_ancia="MatintaAncia",bruxa_mestra="BruxaMestra",gargula_guardia="GargulaGuardia",lobisomem_alfa="LobisomemAlfa",cuca_rainha="CucaRainha",chefe_goblin="ChefeDosGoblins",chefe_humano="ChefeDosHumanos",chefe_elfo="ChefeDosElfos",chefe_anao="ChefeDosAnoes",canhao_anao="CanhaoAnao",ovo="Ovo",ninho="Ninho")
TRAB={}   # nome do trabalhador -> de onde vem cada parte: os mineiros antigos ja tinham os 36 quadros
for r,R in(("hum","Humano"),("anao","Anao"),("elfo","Elfo"),("gob","Goblin")):
    for f,F in(("","" ),("f","Feminina")):
        TRAB[f"{r}_w{f}"]=f"{R}Lenhador{F}"; m={"elfo":"elfo_x"}.get(r,r+"_m")+f; NOME.pop(m,0); NOME.pop(r+"_m"+f,0); TRAB[m+"c"]=f"{R}Mineiro{F}"
        if r in("hum","anao"): TRAB[f"{r}_wn{f}"]=f"{R}LenhadorNegro{F}"; TRAB[f"{r}_mn{f}"]=f"{R}MineiroNegro{F}"
NOME.update(TRAB); CHAO=dict(harpia=.24,fada=.24,lobo=.32,aranha=.38,formiga=.38); VOA="harpia fada vespa dragao morcego abutre espirito fantasma bruxa lich genio maedoouro naga serpente verme boitata saci sapo rainha_harpia serpente_ancia dama_nevasca rainha_vespa morcego_rei boitata_ancestral naga_rainha genio_maior maedoouro_real verme_colossal rainha_fada bruxa_mestra banshee".split()
def quadro(n,q,d):
    f=f"q{q:02}_d{d}.png"; m=f"novos/j6_{n}_m/{f}"; a=np.asarray(Image.open(m if os.path.exists(m) else f"novos/j6_{n}/{f}").convert("RGBA")); h0=344 if n in VOA else 312
    assert not(a[0].any() or a[-1].any() or a[:,0].any() or a[:,-1].any()),("cortado",n,f); assert set(np.unique(a[...,3]))<={0,255}
    if os.path.exists(t:=f"novos/j6_{n}/tela.json"): w,h,c=json.load(open(t)); return a,a.shape[1]/2,(h-h*c)*4/B+(a.shape[0]-round(h*4/B))/2   # quadro refeito em tela maior: a folga e igual dos dois lados
    h=a.shape[0]*B/4; folga=max(0,round((h-h0)/2/20)*20); H=h0+2*folga; W=a.shape[1]*B/4; W=round(W/20)*20    # tela em unidades do render
    return a,W/2*4/B,(H-(CHAO.get(n,.29)*h0+folga))*4/B
def passo(n):
    """velocidade em que o pe de apoio nao escorrega: quanto ele anda para tras por quadro, visto de lado"""
    if n in VOA: return 3.
    V=[]
    for q in range(6,14):
        a,px,_=quadro(n,q,2); al=a[...,3]>0; y=np.nonzero(al.any(1))[0][-1]; X=np.nonzero(al[y-3:y+1].any(0))[0]; V.append((X.max()+X.min())/2-px)
    D=[V[i]-V[(i+1)%8] for i in range(8)]; D=[x for x in D if x>1]; return 3. if not D else min(6.,float(np.median(D))/.07/PPU)   # na corrida com voo o pe quase nao apoia e a conta estoura
def exporta(n,out):
    T=[]; Q=51 if n in TRAB else 36; AC=ACOES+(CARGA if n in TRAB else [])
    for g in range(8):
        for q in range(Q): a,px,py=quadro(n,q,(g+1)%8); r,c=np.nonzero(a[...,3]); r,c=(r,c) if len(r) else (np.array([int(py)]),np.array([int(px)])); y0,y1,x0,x1=r.min(),r.max()+1,c.min(),c.max()+1; T.append((f"d{g}_q{q:02}",a[y0:y1,x0:x1],px-x0,py-y0))
    for W in(2048,4096):
        x=y=1; h=0; P=[None]*(8*Q)
        for i in sorted(range(8*Q),key=lambda i:-T[i][1].shape[0]):
            a=T[i][1]
            if x+a.shape[1]+1>W: x=1; y+=h+2; h=0
            h=max(h,a.shape[0]); P[i]=(x,y); x+=a.shape[1]+2
        if y+h+1<=4096: break
    F=np.zeros((y+h+1,W,4),np.uint8); assert F.shape[0]<=4096,(n,F.shape); L=[]
    for(m,a,px,py),(x,y) in zip(T,P): F[y:y+a.shape[0],x:x+a.shape[1]]=a; L.append(dict(nome=m,x=x,y=y,w=a.shape[1],h=a.shape[0],pivoX=round(float(px),2),pivoY=round(float(py),2)))
    v=round(passo(n),2); s=f"{out}/{NOME[n]}Isometrico"; Image.fromarray(F).save(s+".png",optimize=True)
    json.dump(dict(pixelsPorUnidade=PPU,sprites=L,quadrosPorDirecao=Q,quadroDoGolpe=GOLPE,velocidadeDoPasso=v,acoes=[dict(inicio=i,quantidade=k,tempo=t) for _,i,k,t in AC]),open(s+".json","w"))
    p=T[Q][1:]; return f"{NOME[n]:12} folha {F.shape[1]}x{F.shape[0]} altura {p[0].shape[0]} pe a {p[0].shape[0]-p[2]:.1f}px da base, passo {v}"
if __name__=="__main__":
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as x:
        for r in x.map(exporta,sys.argv[2:] or NOME,[sys.argv[1]]*len(NOME)): print(r)
