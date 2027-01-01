"""Junta as relíquias (e a versão apagada de cada uma) e as runas em uma folha para o jogo."""
import json,os
from PIL import Image
from reliquias import tudo,apagada,REL,SINAL,D
from reliquias2 import tudo2,REL2
A=D+'/../../../../TD/Assets/Resources/'
IDS='moeda dado martelo bota lanterna sino cantil ampulheta contrato coroa ovo presa ferrao lingua pele clava penas gorro trompa pegada semente uivo saco pena escama veu marfim coracao anzol frasco peitoral osso sopro espelho calice faixa coleira cauda adaga nucleo ferradura chama casco olho_fogo vulcao cranio escaravelho garra escorpiao sagrada olho_pedra chifre boneco lampada pepita dente mascara novelo varinha mao chapeu pente apito abobora caldeirao asa lua caixinha livro'.split()
RUNAS='runa_eco_guerreiro runa_crit_guerreiro toque_venenoso runa_brasa runa_geada runa_faisca runa_corte runa_oleo runa_peso runa_casco runa_cacador runa_carrasco runa_corrente runa_estouro runa_ganancia runa_medo runa_silencio runa_sede'.split()
rel,run=tudo(); rel.update(tudo2()); nomes=[n for _,l in REL for n,_ in l]+[x[0] for _,l in REL2 for x in l]; assert len(set(IDS))==len(rel)==len(nomes)==69 and len(RUNAS)==len(SINAL)==18
for i,n in zip(IDS,nomes): print(i,'=',n,end='; ')
L=[(i,rel[n]) for i,n in zip(IDS,nomes)]+[('apagada_'+i,apagada(rel[n])) for i,n in zip(IDS,nomes)]+[(i,run[n]) for i,n in zip(RUNAS,SINAL)]
for v in 'olho carvao bussola'.split(): L.append(('apagada_'+v,apagada(Image.open(f'{A}Hud/reliq_{v}_46.png').convert('RGBA'))))
P=54; f=Image.new('RGBA',(12*P,-(-len(L)//12)*P)); R=[]
for k,(n,i) in enumerate(L):
    x,y=k%12*P+1,k//12*P+1; f.paste(i,(x,y)); R.append(dict(nome=n,x=x,y=y,w=i.width,h=i.height,pivoX=i.width//2,pivoY=i.height//2))
os.makedirs(A+'Reliquias',exist_ok=True); f.save(A+'Reliquias/icones.png'); json.dump(dict(pixelsPorUnidade=32,sprites=R),open(A+'Reliquias/icones.json','w'),separators=(',',':')); print(len(R),f.size)
