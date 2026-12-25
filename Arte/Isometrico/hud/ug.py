import re,glob,os
W="C:/Users/Jonas/Desktop/Projetos/Jogos/TD/td-visual-novo/TD/Assets/"
t=open(W+"Scenes/Mapas/Mapa_1/Mapa_1.unity",encoding="utf8",errors="ignore").read()
G={}
for m in glob.glob(W+"**/*.meta",recursive=True):
    if m.endswith((".prefab.meta",".png.meta")): G[re.search(r"guid: (\w+)",open(m,errors="ignore").read()).group(1)]=m[len(W):-5].replace("\\","/")
for g,n in re.findall(r"prefabUnidade: \{fileID: \d+, guid: (\w+).*?nomeInstancia: (\w+)",t,re.S):
    f=G.get(g); s=set(re.findall(r"m_Sprite: \{fileID: -?\d+, guid: (\w+)",open(W+f,errors="ignore").read())) if f else []; print(n,f,[G.get(x) for x in s])
