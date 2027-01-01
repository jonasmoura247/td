"""Junta em <saida> as pecas do prototipo dos menus, tiradas do proprio jogo. prepara.py <saida>"""
import sys,os,json,re,shutil,numpy as np
from PIL import Image
R=os.path.abspath(os.path.dirname(os.path.abspath(__file__))+'/../../../TD/Assets')+'/'; S=sys.argv[1]+'/'; os.makedirs(S,exist_ok=True); I=R+'Sprites/Isometrico/'
MONSTROS='Rato Formiga Aranha Lobo Tigre Harpia Esqueleto Amazona Espantalho Zumbi Orc Ogro Minotauro Golem Fada Javali Vespa Sapo Centauro Ent Saci Curupira Duende Morsa Serpente Espirito Ipupiara Capelobo Cavaleiro Mamute Yeti Dragao Diabrete Cao Morcego Salamandra Tartaruga Elemental Cultista Senhor Boitata Mula Escaravelho Escorpiao Mumia Verme Naga Abutre Genio Farao CorpoSeco MaeDoOuro Fantasma Lobisomem Bruxa Gargula SemCabeca Lich Cuca Matinta LoboAlfa LadraoMor RainhaHarpia SerpenteAncia DamaNevasca MorsaAlmirante IpupiaraRei CapeloboAnciao GeneralCongelado MamuteCerco ReiRato FormigaRainha JavaliGuerra RainhaVespa SapoBoi TigreFantasma RainhaAmazona SaciVelho CentauroCapitao CurupiraAnciao DiabreteMor MorcegoRei OrcSenhor Cerbero SalamandraRainha SumoCultista MulaInfernal ElementalAzul TartarugaVulcao BoitataAncestral EsqueletoRei EscaravelhoDourado AbutreRei EscorpiaoImperador MumiaSacerdotisa NagaRainha CorpoSecoAnciao GenioMaior MaeDoOuroReal VermeColossal ViuvaNegra RainhaFada ZumbiGigante ReiEspantalho Banshee MatintaAncia BruxaMestra GargulaGuardia LobisomemAlfa CucaRainha ChefeDosGoblins ChefeDosHumanos ChefeDosElfos ChefeDosAnoes'.split()
TROPAS=[t+s for t in 'Goblin GoblinLanceiro GoblinFeiticeiro GoblinMineiro HumanoGuerreiro HumanoArqueiro HumanoFeiticeiro HumanoMineiro ElfoAssassino ElfoMago ElfoMineiro AnaoGuerreiro AnaoBucaneiro AnaoMago AnaoMineiro'.split() for s in('','Feminina')]+['Pirata']
ANDAM=['Orc','Lobo','HumanoGuerreiro','Esqueleto']
def atlas(pecas,nome,W=2048):
    """pecas: (nome, imagem, pivoX, pivoY) -> uma folha; igual repetida entra uma vez"""
    x=y=1; h=0; P={}; U={}; L=sorted(pecas,key=lambda p:-p[1].height)
    for n,im,px,py in L:
        k=im.tobytes()
        if k in U: P[n]=[*U[k],im.width,im.height,px,py]; continue
        if x+im.width+1>W: x=1; y+=h+2; h=0
        U[k]=(x,y); P[n]=[x,y,im.width,im.height,px,py]; h=max(h,im.height); x+=im.width+2
    F=Image.new('RGBA',(W,y+h+1))
    for n,im,_,_ in L: F.paste(im,tuple(P[n][:2]))
    F.save(S+nome+'.png',optimize=True); json.dump(P,open(S+nome+'.json','w'),separators=(',',':')); print(nome,F.size,len(P),os.path.getsize(S+nome+'.png')//1024,'KB')
def folha(n):
    f=Image.open(I+n+'.png').convert('RGBA'); return {s['nome']:(f.crop((s['x'],s['y'],s['x']+s['w'],s['y']+s['h'])),s['pivoX'],s['pivoY']) for s in json.load(open(I+n+'.json'))['sprites']}
if __name__=='__main__':
    pc=[]
    for n in MONSTROS+TROPAS:
        f=folha(n+'Isometrico'); pc+=[(f'{n}_{q}',*f[f'd0_q{q:02}']) for q in(*range(6),*range(14,24))]
        if n in ANDAM: pc+=[(f'{n}_d{d}_{q}',*f[f'd{d}_q{q:02}']) for d in range(8) for q in range(6,14)]
    atlas(pc,'cria')
    m=json.load(open(I+'MapaNatural.json')); f=folha('MapaNatural'); atlas([(n,*v) for n,v in f.items()],'mapa',4090)
    f=folha('Castelos'); atlas([(n,*v) for n,v in f.items() if n.endswith('_0') or n.startswith('fogo')],'castelos'); c=json.load(open(I+'Castelos.json'))
    json.dump(dict(pos=[(p['nome'],p['x'],p['y']) for p in m['posicoes']],rota=[(p['x'],p['y']) for p in m['rota']],fogos=[(p['x'],p['y'],p['pe']) for p in m['fogos']],castelo=[c['posicoes'][0][k] for k in 'xy'],chamas=[(p['nome'],p['x'],p['y']) for p in c['fogos'] if p['nome'].endswith('_0')]),open(S+'cena.json','w'),separators=(',',':'))
    def fundo(o,n): 
        im=Image.open(R+o).convert('RGB'); a=np.array(im); h,w=a.shape[:2]
        if n!='chao': # a estrelinha da IA no canto: copia o pedaco vizinho
            z=round(w*.052); x0,y0=round(w*.952)-z//2,round(h*.922)-z//2; a[y0:y0+z,x0:x0+z]=a[y0:y0+z,x0-z-8:x0-8]
        im=Image.fromarray(a); im.save(S+n+'.webp',quality=92,method=6) if n!='chao' else im.save(S+n+'.png',optimize=True)
    for o,n in(('Scenes/Lobby/LobbyGoblins/LobbyGoblin.jpg','f_goblin'),('Scenes/Lobby/LobbyHumanos/FundoHumanoLimpo.png','f_humano'),('Scenes/Lobby/LobbyElfos/Elfos.png','f_elfo'),('Scenes/Lobby/LobbyAnoes/Anoes.png','f_anao'),('Scenes/SaloesDeReliquia/SalaoReliquiaGoblin/SalaoReliquiaGoblin.jpg','salao'),('Scenes/Mapas/Mapamundo_1/MapaNatural.png','mundo'),('Sprites/Isometrico/ChaoNatural.png','chao')): fundo(o,n)
    def peq(o,n,l): im=Image.open(R+o).convert('RGBA'); im=im.crop(im.getbbox()); im.thumbnail((l,l),Image.NEAREST); im.save(S+n+'.png',optimize=True)
    for o,n,l in(('Scenes/Lobby/IconsLobbys/mapa.png','pergaminho',420),*((f'Sprites/Bandeiras/{o}.png','band_'+n,190) for o,n in(('BadeiraGoblin','goblin'),('BandeiraHumano','humano'),('BandeiraElfo','elfo'),('BandeiraAnao','anao'))),*((f'Sprites/Habilidades/{o}.png','tal_'+n,160) for o,n in(('ForcaBruta','bruto'),('PosturaLanceiro','lanceiro'),('Instinto de matilha','matilha'),('Perfidalembranca','lembranca'),('Ritualdaadaga','adaga'))),*((f'Sprites/Runas/{o}.png','runa_'+n,150) for o,n in(('EcoDeDor','eco'),('CriticoBrutal','critico'),('ToqueVenenoso','toque')))): peq(o,n,l)
    for n in os.listdir(R+'Resources/Hud'):
        if n.endswith('.png'): shutil.copy(R+'Resources/Hud/'+n,S+n)
    H=os.path.dirname(os.path.abspath(__file__))+'/../hud/'; shutil.copy(H+'anim.json',S)
    for r in 'goblin humano elfo anao'.split():
        for k in('salao','anim'): shutil.copy(H+f'pecas/{r}_{k}.png',S)
    shutil.copy(R+'Resources/Hud/Fonte/Jersey10.ttf',S+'Jersey10.ttf')
