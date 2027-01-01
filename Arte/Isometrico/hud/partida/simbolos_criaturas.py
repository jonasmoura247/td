"""Simbolos das 45 criaturas novas e dos chefes: o rosto de cada uma, tirado da propria arte. simbolos_criaturas.py <TD/Assets/Resources/Hud>"""
import os,sys,numpy as np
from PIL import Image
F=os.path.dirname(os.path.abspath(__file__))+'/fontes/criaturas/'; NOME=dict(corposeco='CorpoSeco',maedoouro='MaeDoOuro',semcabeca='SemCabeca',
 lobo_alfa='LoboAlfa',ladrao_mor='LadraoMor',rainha_harpia='RainhaHarpia',serpente_ancia='SerpenteAncia',dama_nevasca='DamaNevasca',morsa_almirante='MorsaAlmirante',ipupiara_rei='IpupiaraRei',capelobo_anciao='CapeloboAnciao',general_congelado='GeneralCongelado',mamute_cerco='MamuteCerco',
 rei_rato='ReiRato',formiga_rainha='FormigaRainha',javali_guerra='JavaliGuerra',rainha_vespa='RainhaVespa',sapo_boi='SapoBoi',tigre_fantasma='TigreFantasma',rainha_amazona='RainhaAmazona',saci_velho='SaciVelho',centauro_capitao='CentauroCapitao',curupira_anciao='CurupiraAnciao',
 diabrete_mor='DiabreteMor',morcego_rei='MorcegoRei',orc_senhor='OrcSenhor',cerbero='Cerbero',salamandra_rainha='SalamandraRainha',sumo_cultista='SumoCultista',mula_infernal='MulaInfernal',elemental_azul='ElementalAzul',tartaruga_vulcao='TartarugaVulcao',boitata_ancestral='BoitataAncestral',
 esqueleto_rei='EsqueletoRei',escaravelho_dourado='EscaravelhoDourado',abutre_rei='AbutreRei',escorpiao_imperador='EscorpiaoImperador',mumia_sacerdotisa='MumiaSacerdotisa',naga_rainha='NagaRainha',corposeco_anciao='CorpoSecoAnciao',genio_maior='GenioMaior',maedoouro_real='MaeDoOuroReal',verme_colossal='VermeColossal',
 viuva_negra='ViuvaNegra',rainha_fada='RainhaFada',zumbi_gigante='ZumbiGigante',rei_espantalho='ReiEspantalho',banshee='Banshee',matinta_ancia='MatintaAncia',bruxa_mestra='BruxaMestra',gargula_guardia='GargulaGuardia',lobisomem_alfa='LobisomemAlfa',cuca_rainha='CucaRainha',
 chefe_goblin='ChefeDosGoblins',chefe_humano='ChefeDosHumanos',chefe_elfo='ChefeDosElfos',chefe_anao='ChefeDosAnoes')
# canto e lado do quadrado do rosto
R=dict(duende=(2,0,62),morsa=(52,0,78),serpente=(97,0,68),espirito=(28,0,62),cavaleiro=(60,0,54),yeti=(34,0,66),ipupiara=(17,0,68),capelobo=(26,0,78),mamute=(70,0,166),dragao=(180,140,94),
 javali=(76,28,66),vespa=(0,-22,128),sapo=(48,0,72),centauro=(72,0,86),ent=(28,0,140),saci=(10,0,62),curupira=(34,0,70),diabrete=(18,4,58),cao=(88,18,76),morcego=(-18,0,173),
 salamandra=(128,4,76),tartaruga=(-2,0,153),elemental=(30,0,80),cultista=(54,0,56),senhor=(102,0,106),boitata=(108,0,92),mula=(70,0,86),escaravelho=(64,0,98),escorpiao=(0,-16,200),mumia=(8,0,58),
 verme=(0,0,136),naga=(38,0,62),abutre=(78,100,62),genio=(10,0,66),farao=(76,0,78),corposeco=(10,0,56),maedoouro=(6,0,68),fantasma=(20,0,58),lobisomem=(38,0,72),bruxa=(26,0,76),
 gargula=(52,20,64),semcabeca=(44,0,104),lich=(52,0,74),cuca=(10,0,86),matinta=(4,0,72),
 lobo_alfa=(117,23,87),ladrao_mor=(22,0,84),rainha_harpia=(80,34,68),serpente_ancia=(97,0,114),dama_nevasca=(47,21,79),morsa_almirante=(68,10,88),ipupiara_rei=(20,0,84),capelobo_anciao=(34,36,92),general_congelado=(76,6,82),mamute_cerco=(122,168,148),
 rei_rato=(10,0,54),formiga_rainha=(66,28,56),javali_guerra=(66,72,66),rainha_vespa=(44,0,60),sapo_boi=(48,14,72),tigre_fantasma=(24,0,56),rainha_amazona=(2,14,66),saci_velho=(6,0,58),centauro_capitao=(46,8,66),curupira_anciao=(0,18,62),
 diabrete_mor=(16,0,62),morcego_rei=(36,60,66),orc_senhor=(38,0,68),cerbero=(58,12,94),salamandra_rainha=(108,0,64),sumo_cultista=(10,4,66),mula_infernal=(64,0,86),elemental_azul=(26,0,74),tartaruga_vulcao=(70,34,66),boitata_ancestral=(92,0,70),
 esqueleto_rei=(12,0,66),escaravelho_dourado=(78,0,90),abutre_rei=(60,10,62),escorpiao_imperador=(0,0,80),mumia_sacerdotisa=(4,0,76),naga_rainha=(28,0,74),corposeco_anciao=(4,24,70),genio_maior=(34,0,74),maedoouro_real=(0,2,84),verme_colossal=(34,0,102),
 viuva_negra=(56,22,62),rainha_fada=(36,24,70),zumbi_gigante=(18,36,62),rei_espantalho=(40,18,76),banshee=(48,6,70),matinta_ancia=(8,2,66),bruxa_mestra=(0,0,76),gargula_guardia=(56,36,72),lobisomem_alfa=(20,0,76),cuca_rainha=(12,0,76),
 chefe_goblin=(32,42,68),chefe_humano=(26,0,62),chefe_elfo=(2,8,60),chefe_anao=(6,18,68))
def reduz(i,l,lim=.4):
    """media por area, borda dura"""
    a=np.asarray(i).astype(np.float32); al=a[...,3:]/255; q=np.dstack([np.asarray(Image.fromarray(c).resize((l,l),Image.BOX)) for c in np.moveaxis(np.dstack([a[...,:3]*al,al]),2,0)])
    return np.dstack([(q[...,:3]/np.maximum(q[...,3:],1e-3)).clip(0,255),(q[...,3]>lim)*255]).astype(np.uint8)
def simbolo(n,l):
    x,y,s=R[n]; i=Image.open(F+n+'.png').convert('RGBA'); t=Image.new('RGBA',i.size); t.paste(i); a=np.array(t.crop((x,y,x+s,y+s)))
    Y,X=np.mgrid[0:s,0:s]/(s-1)*2-1; a[(np.abs(X)**3+np.abs(Y)**3>1.02)&((Y>0)|(X<0)&(x>0)),3]=0       # o corte do busto e arredondado
    a=np.pad(reduz(Image.fromarray(a),l-2),((1,1),(1,1),(0,0))); m=a[...,3]>0; v=np.pad(m,1); f=(v[2:,1:-1]|v[:-2,1:-1]|v[1:-1,2:]|v[1:-1,:-2])&~m
    a[f]=(22,14,22,255); r=Image.fromarray(a); return r.crop(r.getbbox())
if __name__=='__main__':
    assert len(R)==99
    for n in R:
        for l in(41,46): simbolo(n,l).save(f'{sys.argv[1]}/{NOME.get(n,n.capitalize())}_{l}.png')
