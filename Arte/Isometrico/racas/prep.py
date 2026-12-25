N="telhaazul telhaverde telhaelfo marmore basalto ouro azul cristal toxico"
R={"telhaazul":"14143c 1e3070 2f5cb0 5293d8 9fd0f0","telhaverde":"14203a 1f4238 3c6a38 6c9a3e b0c858","telhaelfo":"102040 155060 1f8a80 4cc49c b8f0c0","marmore":"3a3c64 6a7298 a0aebe d0d8d0 f0f0dc fffef0","basalto":"16142c 2a2a44 43465e 62687a 8c9294 bcb8a4","ouro":"4a2430 8c4a2c d08a34 f6c850 fff2a8","azul":"101840 1c2e78 2c54b4 4a86dc 90c0f4","cristal":"20a0b0 5ce8d8 d0fff0","toxico":"3c9a28 8ce038 e4ff90"}
for f in ("base.py","pintar_fundo.py"):
    s=open(f,encoding="utf8").read(); a="lona ferrugem\".split()"; assert s.count(a)==1,f; s=s.replace(a,"lona ferrugem "+N+"\".split()")
    if f!="base.py": a=' "cogumelo": "5c1238'; assert a in s; s=s.replace(a," "+", ".join(f'"{k}": "{v}"' for k,v in R.items())+","+a)
    open(f,"w",encoding="utf8").write(s)
s=open("pintar_cena.py",encoding="utf8").read()
def tr(a,b):
    global s; assert s.count(a)==1,(s.count(a),a[:50]); s=s.replace(a,b)
tr('    s=m&(z<.12+onda(x+y,z,.6)*.35)','''    for n_,al,la,fo in (("marmore",.36,.8,.10),("basalto",.42,.9,.22)):                                              # blocos maiores por raca
        k=(mat==I[n_])&~topo; f=np.floor(z/al); u=(x+y)/la+(f%2)*.5; h2,w2=fr(z/al),fr(u); q2=ruido(f,np.floor(u),parte); v[k]+=((q2-.5)*fo)[k]; esc[k&((h2<.09)|(w2<.045))]=1; cla[k&(h2>.86)&(w2>.1)&(q2>.4)]=1; a=k&(q2>.86)&(np.abs(h2-.5+(w2-.5)*.9)<.07)&(w2>.3)&(w2<.7); esc[a]=1
    s=m&(z<.12+onda(x+y,z,.6)*.35)''')
i=s.index('    m=mat==I["telha"]; an='); j=s.index("\n",i); L=s[i:j]
s=s[:i]+'    for t_ in ("telha","telhaazul","telhaverde","telhaelfo"):\n        '+L.strip().replace('I["telha"]','I[t_]')+s[j:]
open("pintar_cena.py","w",encoding="utf8").write(s)
