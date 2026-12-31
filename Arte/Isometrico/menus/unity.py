"""Arte dos menus para o Unity (Resources/Menus), das mesmas pecas do prototipo. unity.py
Folhas: <nome>.png + <nome>.txt com "peca x y w h pivoX pivoY". A cena do titulo vai pronta de noite; so o que cruza o caminho e as tochas vira peca solta."""
import os,sys,json,shutil,numpy as np
from math import hypot
from PIL import Image,ImageDraw
A=os.path.dirname(os.path.abspath(__file__)); H=A+'/../hud/'; sys.argv[1:]=[os.path.abspath(A+'/../../../TD/Assets/Resources/Menus')]
import prepara as p
S=p.S
BRANCO=('branco',Image.new('RGBA',(4,4),'white'),0,0); U=lambda x,y:(960+x*32,540-y*32)
def atlas(pecas,nome,W):
    p.atlas([BRANCO,*pecas],nome,W); d=json.load(open(S+nome+'.json')); os.remove(S+nome+'.json')
    open(S+nome+'.txt','w',newline='\n').write('\n'.join(' '.join(map(str,[n,*v])) for n,v in d.items()))
def titulo():
    m=json.load(open(p.I+'MapaNatural.json')); c=json.load(open(p.I+'Castelos.json')); M=p.folha('MapaNatural'); C=p.folha('Castelos'); cx,cy=U(*[c['posicoes'][0][k] for k in 'xy'])
    fogos=[(*U(f['x'],f['y']),f['pe']-.1) for f in m['fogos']]+[(cx+f['x']*32,cy-f['y']*32,-99) for f in c['fogos'] if f['nome']=='goblin_0']
    luz=Image.new('RGB',(480,270),'#7c7cbc'); quente=Image.new('RGB',(480,270),'#b088a0')
    for i in range(9): h=24+i*11; luz.paste(Image.blend(luz,quente,.09).crop((0,0,480,h)),(0,0))
    a=np.array(luz).astype(int); Y,X=np.mgrid[0:270,0:480]
    for x,y,_ in fogos:
        for r in(34,25,16): a[(X-x/4)**2+(Y-y/4)**2<r*r]+=(0x34,0x20,0x0c)
    luz=np.array(Image.fromarray(a.clip(0,255).astype('uint8')).resize((1920,1080),0)).astype(int)
    pecas=[[q['y'],M[q['nome']],*U(q['x'],q['y'])] for q in m['posicoes'] if q['nome']!='agua']; pecas.append([c['posicoes'][0]['y']-1,C['castelo_goblin_0'],cx,cy]); pecas.sort(key=lambda q:-q[0])
    for q in pecas: (im,px,py),x,y=q[1:]; q[2:]=[round(x-px),round(y-py)]; q[1]=im
    def acende(im,x,y):
        a=np.array(im); h,w=a.shape[:2]; l=np.ones((h,w,3),int)*255; x0,y0,x1,y1=max(0,x),max(0,y),min(1920,x+w),min(1080,y+h)
        if x1>x0 and y1>y0: l[y0-y:y1-y,x0-x:x1-x]=luz[y0:y1,x0:x1]
        a[...,:3]=a[...,:3]*l//255; return Image.fromarray(a)
    ag=next(q for q in m['posicoes'] if q['nome']=='agua'); chao=Image.open(p.R+'Sprites/Isometrico/ChaoNatural.png').convert('RGBA'); quadros=[]; so,sx,sy=C['sombra_goblin_0']
    for f in range(8):
        g=chao.copy(); im,px,py=M[f'agua_{f}']; x,y=U(ag['x'],ag['y']); g.alpha_composite(im,(round(x-px),round(y-py))); g.alpha_composite(so,(round(cx-sx),round(cy-sy)))
        for _,im,x,y in pecas:
            r=(max(0,x),max(0,y)); g.alpha_composite(im,r,(r[0]-x,r[1]-y)) if r[0]<1920 and r[1]<1080 and x+im.width>0 and y+im.height>0 else None
        quadros.append(acende(g,0,0).convert('RGB'))
    dif=np.any([np.any(np.array(q)!=np.array(quadros[0]),2) for q in quadros],0); xs,ys=np.where(dif.any(0))[0],np.where(dif.any(1))[0]; cx0=(xs[0],ys[0],xs[-1]+1,ys[-1]+1); quadros[0].save(S+'titulo_fundo.png',optimize=True)
    # pecas que podem cobrir quem anda ou uma tocha, mais as que cobrem essas
    rota=[(q['x'],q['y']) for q in m['rota']]; alvo=[(x-16,y-44,x+16,y+6,k) for x,y,k in fogos if k>-99]
    for (a0,b0),(a1,b1) in zip(rota,rota[1:]):
        n=max(1,int(hypot(a1-a0,b1-b0)/.4))
        for i in range(n): x,y=a0+(a1-a0)*i/n,b0+(b1-b0)*i/n; X_,Y_=U(x,y); alvo.append((X_-52,Y_-92,X_+52,Y_+10,y))
    fr=set()
    for k in range(len(pecas)):
        y,im,x,z=pecas[k]; b=(x,z,x+im.width,z+im.height)
        if any(y<t[4] and b[0]<t[2] and b[2]>t[0] and b[1]<t[3] and b[3]>t[1] for t in alvo): fr.add(k); alvo.append((*b,y))
    F=[]; L=[]
    for i,k in enumerate(sorted(fr)): y,im,x,z=pecas[k]; F.append((f'p{i}',acende(im,x,z),0,0)); L.append(f'peca p{i} {x} {z} {y:.3f}')
    for n in p.ANDAM: f=p.folha(n+'Isometrico'); F+=[(f'{n}_d{d}_{q}',*f[f'd{d}_q{q:02}']) for d in range(8) for q in range(6,14)]
    F+=[(n,*v) for n,v in C.items() if n.startswith('fogo_')]+[(f'agua_{i}',q.crop(cx0).convert('RGBA'),0,0) for i,q in enumerate(quadros)]
    L+=[f'fogo - {x:.0f} {y:.0f} {k:.3f}' for x,y,k in fogos]+[f'rota - {x:.4f} {y:.4f} 0' for x,y in rota]+[f'agua - {cx0[0]} {cx0[1]} 0']
    atlas(F,'titulo',4090); open(S+'cena.txt','w',newline='\n').write('\n'.join(L)); print('soltas',len(fr),'de',len(pecas),'agua',cx0)
if __name__=='__main__':
    titulo(); atlas([(f'{n}_{q}',*f[f'd0_q{q:02}']) for n in p.MONSTROS+p.TROPAS for f in[p.folha(n+'Isometrico')] for q in(*range(6),*range(14,24))],'cria',4096)
    def limpa(o): a=np.array(Image.open(p.R+o).convert('RGB')); h,w=a.shape[:2]; z=round(w*.052); x,y=round(w*.952)-z//2,round(h*.922)-z//2; a[y:y+z,x:x+z]=a[y:y+z,x-z-8:x-8]; return Image.fromarray(a)
    for i,(o,n) in enumerate((('Natural',''),('Gelo','_gelo'),('Magma','_magma'),('Deserto','_deserto'),('DarkFlorest','_sombria'))): limpa(f'Scenes/Mapas/Mapamundo_{i+1}/Mapa{o}.png').save(S+f'mundo{n}.png',optimize=True)
    im=limpa('Scenes/SaloesDeReliquia/SalaoReliquiaGoblin/SalaoReliquiaGoblin.jpg'); im=im.resize((990,540),0).crop((45,0,945,540)); im.save(S+'reliquias.png',optimize=True)
    for o,n,l in(('Scenes/Lobby/IconsLobbys/mapa.png','pergaminho',420),*((f'Sprites/Bandeiras/{o}.png','band_'+n,190) for o,n in(('BadeiraGoblin','goblin'),('BandeiraHumano','humano'),('BandeiraElfo','elfo'),('BandeiraAnao','anao')))): im=Image.open(p.R+o).convert('RGBA'); im=im.crop(im.getbbox()); im.thumbnail((l,l),0); im.save(S+n+'.png',optimize=True)
    A=json.load(open(H+'anim.json')); T=[]
    for r,v in A.items():
        T+=[f'{r} q {n} '+' '.join(map(str,q)) for n,q in v['q'].items()]+[f'{r} s {n} {ms}' for n,ms in v['seq']]
        for k in('salao','anim'): shutil.copy(H+f'pecas/{r}_{k}.png',S)
    open(S+'anim.txt','w',newline='\n').write('\n'.join(T))
    # letreiro: faixas de cor na altura das letras, contorno de 5 e pe de 10
    from PIL import ImageFont
    fonte=ImageFont.truetype(p.R+'Resources/Hud/Fonte/Jersey10.ttf',236); L=Image.new('RGBA',(1100,440)); faixas=((.24,'#fff3b8'),(.46,'#ffd968'),(.66,'#eea23c'),(.82,'#b8602a'),(1,'#7c3a22'))
    for i,t in enumerate(('TOWER','DEFENSE')):
        m=Image.new('L',(1100,300)); ImageDraw.Draw(m).text((24,24),t,font=fonte,fill=255); m=m.crop((0,m.getbbox()[1],1100,m.getbbox()[3])).point(lambda v:255*(v>127)); h=m.height; y=16+i*(h+46)
        for dx,dy in((5,0),(-5,0),(0,5),(0,-5),(5,5),(-5,5),(5,-5),(-5,-5),(0,10),(5,10),(-5,10)): L.paste('#1c0f0c',(dx,y+dy),m)
        c=Image.new('RGB',(1100,h)); u=0
        for f,k in faixas: c.paste(k,(0,round(u*h),1100,round(f*h))); u=f
        L.paste(c,(0,y),m)
    L.crop((0,0,L.getbbox()[2]+8,L.getbbox()[3]+8)).save(S+'logo.png',optimize=True)
