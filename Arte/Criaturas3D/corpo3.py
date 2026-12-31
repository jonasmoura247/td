from morte import *
"""Oficina de humanoides: corpo animado (CC0) + cabeca esculpida, roupa, arma e ossos extras (rabo, capa, cabelo, asas, arma, orbe)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from base3 import *
Q=os.path.dirname(os.path.abspath(__file__))+"/../quat/"; CC=V((0,-.045,1.655)); RP=V((0,0,1.55)); DED=("index","middle","ring","pinky","thumb")
S=lambda p: 1 if p.x>=0 else -1
g1=lambda x,c,r: math.exp(-((x-c)/r)**2)
PAL=dict(terra=(["3a2620","6a4a34","96704c"],(.3,.7),(9,9,9),.1),dente1=(["f4ecdc"],),escuro2=(["120a14","24161e","3a2428"],(.3,.7),(9,9,9),.1),bota=(["140e18","2c2028","483239","694b48","8c6a5c"],(.16,.38,.64,.94),(9,9,9),.18),couro=(["1a1018","3a2228","60382f","8a553e","b8835c"],(.16,.38,.64,.94),(9,9,9),.18),aco=(["1c1e30","444a62","7a849c","b0bccc","eef4f8"],(.14,.34,.58,.86),(6,6,6),.10),ferro=(["18161e","3a3640","5e5a66","8a8690","b8b4bc"],(.16,.38,.64,.94),(9,9,9),.15),
 ferrugem=(["1c1014","4a2820","7a4428","a4683a","c89460"],(.16,.38,.66,.98),(12,12,12),.28),osso=(["3c2c30","7a6654","b8a684","e4d8b4","fbf6e0"],(.14,.32,.52,.80),(9,9,9),.10),dente=(["6a5a50","c8b898","f8f0dc"],(.2,.5),(9,9,9),.05),escuro=(["140c16"],),ouro=(["3a2420","78502c","b48a44","ecd07c"],(.2,.45,.8),(6,6,6),.08),
 pelo=(["1a1218","3a2620","5e4028","8a6640"],(.18,.42,.78),(18,18,18),.25),madeira=(["1e1216","4a2c20","76482c","a0703e"],(.2,.45,.8),(9,3,9),.15),palha=(["4a3014","8a6020","c49434","ecc85c"],(.18,.42,.76),(20,20,20),.25),branco=(["5c6078","9aa2b8","d0d6e0","fafcff"],(.16,.38,.70),(16,16,8),.22))
ABA=dict(couro="ouro",ferrugem="ferro",pena2="pena",roxo="ouro",verm="couro",bota="couro")
class Gente:
    def __init__(s,n,base="ual",ombro=.06,quadril=.03,br=.4,pn=.35,tw=1.15,td=1.2,barriga=0,musc=.5,mao=1.4,cab=1.3,olhar=-20,ppu=60,pes=1.3,pescoco=1.2,ossos=(),nuca=-30,pal={},H=(320,272,.36)):
        cab*=1.17; mao*=1.14; pes*=1.10; s.n=n; s.nuca=nuca; s.pal=PAL|pal; s.cab=cab; s.ppu=ppu; s.H=H; random.seed(7); s.arm,(s.o,)=abre(Q+("ual2/fem.glb" if base=="fem" else "ual/ual.glb"))
        for f in(["ual/ual.glb"] if base=="fem" else [])+["ual2/ual2.glb"]:
            antes=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=Q+f); [bpy.data.objects.remove(o) for o in set(bpy.data.objects)-antes]
        arm,o=s.arm,s.o; bpy.context.view_layer.objects.active=arm; bpy.ops.object.mode_set(mode="EDIT"); MV={}; eb=arm.data.edit_bones
        for b in eb: b.use_connect=False
        for b in eb:
            q=b.name; d=ombro if q.startswith(("clav","upper","lower","hand")+DED) else quadril if q.startswith(("thigh","calf","foot","ball")) else 0; d*=1 if q.endswith("_l") else -1; c=q.startswith("clav"); d=d*.3 if c else d; b.head.x+=d; b.tail.x+=d*(3 if c else 1); MV[q]=d
        s.J={b.name:b.head.copy() for b in eb}; q=Quaternion((1,0,0),math.radians(olhar)); s.RC=lambda p: RP+q@((V(p)-RP)*cab)+V((0,-.03,-.03)); s.hd=s.J["hand_r"]+V((-.10,-.03,-.06))
        for nome,pai,p in list(ossos)+[("arma","hand_r",s.hd),("orbe","arma",s.hd+V((0,-.9,0)))]:
            b=eb.new(nome); p=s.RC(p) if nome.startswith("cab") else V(p); b.head=p; b.tail=p+V((0,0,.1)); b.parent=eb[pai]; s.J[nome]=p
        bpy.ops.object.mode_set(mode="OBJECT"); s.mw=solda(o,0 if base=="fem" else 1); s.W=pesos(o); J=s.J; P=[]
        for p,w in zip([s.mw@v.co for v in o.data.vertices],s.W):
            t=max(1e-6,sum(w.values())); p=p+V((sum(MV.get(k,0)*x for k,x in w.items())/t,0,0)); L="_l" if p.x>0 else "_r"; sg=S(p); x=abs(p.x); r=p.copy()
            ar,ma,pe,ft,tr,h,ne=peso(w,"upperarm","lowerarm"),peso(w,"hand",*DED),peso(w,"thigh","calf"),peso(w,"foot","ball"),peso(w,"spine","pelvis","clav"),peso(w,"Head"),peso(w,"neck")
            if ar+ma>.01:
                u,e,m=J["upperarm"+L],J["lowerarm"+L],J["hand"+L]; c=V((p.x,u.y,u.z)); f=(x-abs(u.x))/(abs(e.x)-abs(u.x)); k=1+ar*br*(1+.7*g1(f,.55,.32)+.7*g1(f,1.45,.30)); k*=sext(math.atan2(p.z-c.z,p.y-c.y)); r=c+(p-c)*k
                if ma>0: m=m+V((sg*.07,-.01,0)); r=r.lerp(m+(p-m)*mao,ma)
            if pe+ft>.01:
                c=V((J["thigh"+L].x,.01,p.z)); k=1+pe*pn*(1+.48*g1(p.z,.78,.13)+.45*g1(p.z,.36,.10)); k*=sext(math.atan2(p.y-c.y,p.x-c.x),fase=math.pi/6); r=c+(p-c)*k; r.z=p.z
                if ft>0: m=V((c.x,-.03,0)); r=r.lerp(m+V(((p.x-m.x)*pes*1.1,(p.y-m.y)*pes*.95,p.z*pes)),ft)
            if tr>.01:
                q_=V((p.x*(tw+.26*(tw-.9)*2*g1(p.z,1.36,.14)),p.y*(td+.22*td*musc*g1(p.z,1.35,.12)),p.z)); d=0
                if musc and p.y<.02:
                    for a in(-1,1):
                        d+=.050*math.exp(-((q_.x-a*.13)/.095)**2-((p.z-1.36)/.07)**2)
                        for z in(1.20,1.12,1.04): d+=.024*math.exp(-((q_.x-a*.045)/.032)**2-((p.z-z)/.026)**2)
                q_.y-=d*1.3*musc
                if barriga and p.y<.10: q_.y-=barriga*g1(p.z,1.13,.17)*max(0,1-(p.x/.26)**2)
                q_.x*=1+barriga*1.6*g1(p.z,1.12,.17); an=math.atan2(q_.y/.72,q_.x); ot=1-.8+.8*.96/math.cos((an%(math.pi/4))-math.pi/8); q_.x*=ot; q_.y*=ot; r=r.lerp(q_,tr/(tr+ar+ma+pe+ft+h+ne+1e-6))
            if h>.5: r=V((0,0,1.60))+(p-V((0,0,1.62)))*.30
            elif ne>.4: r=V((0,0,p.z))+(p-V((0,0,p.z)))*pescoco
            P.append(r)
        s.P=P; grava(o,s.mw,P); o.data.materials.clear(); s.M=[]; s.I={}; s.E=Peca(); s.N=[(s.mw.to_3x3()@v.normal).normalized() for v in o.data.vertices]; s.HV=[]
    def m(s,n):
        if n not in s.I: d=s.pal[n]; s.I[n]=len(s.M); s.M.append(tinta(n,d[0],0,liso=True) if len(d)==1 else tinta(n,*d)); s.o.data.materials.append(s.M[-1])
        return s.I[n]
    def pinta(s,regra):
        """regra(centro,pesos)-> nome do material; None apaga a face"""
        fora=[]
        for p in s.o.data.polygons:
            c=sum((s.P[i] for i in p.vertices),V())/len(p.vertices); n=regra(c,s.W[p.vertices[0]]); 
            if n is None: fora.append(p.index)
            else: p.material_index=s.m(n)
        if fora:
            b=bmesh.new(); b.from_mesh(s.o.data); b.faces.ensure_lookup_table(); bmesh.ops.delete(b,geom=[b.faces[i] for i in fora],context="FACES_ONLY"); b.to_mesh(s.o.data); b.free()
    # ---- cabeca
    def cabeca(s,mat,r,esc,cor=None,n=36):
        a=len(s.E.v); fa=len(s.E.f); s.E.bola(CC,r,s.m(mat),"Head",n); s.E.v[a:]=[CC+esc(v-CC) for v in s.E.v[a:]]; s.HV=s.E.v[a:]
        if cor:
            for i in range(fa,len(s.E.f)):
                c=sum((s.E.v[j] for j in s.E.f[i]),V())/len(s.E.f[i])-CC; k=cor(c); 
                if k: s.E.m[i]=s.m(k)
    def face(s,x,z,fora=.004): z+=CC.z; v=min((v for v in s.HV if v.y<CC.y),key=lambda v:(v.x-x)**2+(v.z-z)**2); return V((x,v.y-fora,z))
    def lado(s,y,z): return max((v.x for v in s.HV if abs(v.y-CC.y-y)<.03 and abs(v.z-CC.z-z)<.03),default=.12)
    def olhos(s,x,z,r,mat,sobr=None,pup=None,ri=1):
        for k in(-1,1):
            s.E.bola(s.face(k*x,z+r*.1,-.006),(r*1.60,r*.45,r*1.20),s.m("escuro"),"Head",8); s.E.bola(s.face(k*x,z,.018),(r*1.25,r*.6,r*.95),s.m(mat),"Head",8)
            if pup: s.E.bola(s.face(k*x*.93,z,.028),(r*.42,r*.4,r*.72),s.m(pup),"Head",6)
            if sobr: s.E.mecha(s.face(k*x*.30,z+r*1.55),(k,.12,.26*ri),(0,-1,0),.115,.019,s.m(sobr),"Head",.1)
    def fios(s,cond,passo,comp,larg,dire,mat,osso="Head",jit=.25,curva=.25):
        pts=[]
        for v in s.HV:
            c=v-CC
            if cond(c) and all((v-q).length>passo*1.3 for q in pts): pts.append(v); n=c.normalized(); s.E.mecha(v-n*.01,V(dire(c) if callable(dire) else dire)+n*.35+V([random.uniform(-jit,jit) for _ in "xyz"]),n,comp*random.uniform(.85,1.35),larg*1.5,s.m(mat),osso,curva)
    def pelos(s,cond,passo,comp,larg,dire,mat,jit=.25):
        pts=[]; k=s.m(mat)
        for i,p in enumerate(s.P):
            if cond(p,s.W[i]) and all((p-q).length>passo*1.3 for q in pts): pts.append(p); s.E.mecha(p-s.N[i]*.01,V(dire(p) if callable(dire) else dire)+s.N[i]*.5+V([random.uniform(-jit,jit) for _ in "xyz"]),s.N[i],comp*random.uniform(.9,1.4),larg*1.5,k)
    # ---- roupa
    def cint(s,z):
        q=[p for p,w in zip(s.P,s.W) if abs(p.z-z)<.02 and peso(w,"spine","pelvis","thigh")>.6]; a,b=min(p.y for p in q),max(p.y for p in q); return max(abs(p.x) for p in q),(b-a)/2,(a+b)/2
    def anel(s,z,h,mat,osso="pelvis",f=.018,n=20):
        x,y,cy=s.cint(z); s.E.tubo([(0,cy,z-h/2),(0,cy,z+h/2)],[1,1],s.m(mat),osso,n); 
        for i in range(n*2): a=2*math.pi*(i%n)/n; s.E.v[-2*n+i]=V((math.cos(a)*(x+f),cy+math.sin(a)*(y+f),z-h/2+(i//n)*h))
        return cy-y-f
    def cinto(s,z=.99,mat="couro",fivela="aco",h=.065):
        y=s.anel(z,h,mat); 
        if fivela: s.E.bola((0,y-.008,z),(.05,.02,.042),s.m(fivela),"pelvis",10); s.E.bola((0,y-.026,z),(.024,.012,.02),s.m("escuro"),"pelvis",8)
    def saia(s,itens,z=.975,f=.022):
        """itens: (angulo em graus: 0=frente, largura, comprimento, material); acompanha as coxas"""
        X,Y,cy=s.cint(z); K=5
        for a,la,co,mt in itens:
            a=math.radians(a); d=V((math.sin(a),-math.cos(a),0)); t=V((math.cos(a),math.sin(a),0)); o=V((d.x*(X+f),cy+d.y*(Y+f),z)); vs=[];fs=[];b=len(s.E.v); sd=min(1,max(0,.5+o.x/.22))
            for i in range(K+1):
                u=i/K; q=o+V((0,0,-co*u))+d*.05*math.sin(u*2); j=.05 if i==K else 0; vs+=[q-t*la*(1-.25*u)+V((0,0,-j*random.random())),q+d*.012+V((0,0,-j*1.6*random.random())),q+t*la*(1-.25*u)+V((0,0,-j*random.random()))]
            for i in range(K): fs+=[[i*3+k,i*3+k+1,i*3+k+4,i*3+k+3] for k in(0,1)]
            s.E.add(vs,fs,s.m(mt))
            for i in range(K+1):
                g=min(.8,i/K*1.1)
                for k in range(3): s.E.w[b+i*3+k]={"pelvis":1-g,"thigh_l":g*sd,"thigh_r":g*(1-sd)}
    def tubos(s,parte,z0,z1,r0,r1,mat):
        """anel em volta da perna (altura) ou do braco (fracao cotovelo->mao)"""
        for k in(-1,1):
            L="_l" if k>0 else "_r"
            if parte=="perna": x=s.J["thigh"+L].x; s.E.tubo([(x,.02,z0),(x,.02,z1)],[r0,r1],s.m(mat),"calf"+L,10)
            else: e,h=s.J["lowerarm"+L],s.J["hand"+L]; s.E.tubo([e.lerp(h,z0),e.lerp(h,z1)],[r0,r1],s.m(mat),"lowerarm"+L,10)
    def ombreira(s,mat,k=1,lados=(-1,1),placas=3,espinho=None,franja=None):
        for q in lados:
            L="_l" if q>0 else "_r"; u=s.J["upperarm"+L]; x=abs(u.x)
            for j in range(placas):
                R=(.175-.012*j)*k; X=x-.05+.085*j*k; Z=u.z+.05-.035*j*k; n=5; A=[]
                for f,(dx,rr) in enumerate(((-.04,.55),(.044,1.),(.070,1.05),(.072,.88))): A+=[V((q*(X+dx*k*1.5),u.y-.01+math.cos(a)*R*rr,Z+math.sin(a)*R*rr*.95+(.03*k if f in(1,2) and a==math.pi/2 else 0))) for a in [math.pi*(-.12+1.24*i/(n-1)) for i in range(n)]]
                b=len(s.E.m); s.E.add(A,[[f*n+i,f*n+i+1,(f+1)*n+i+1,(f+1)*n+i] for f in range(3) for i in range(n-1)]+[list(range(n))],s.m(mat),"upperarm"+L if j else "clavicle"+L)
                for f in range(4,8): s.E.m[b+f]=s.m(ABA.get(mat,mat))
            if espinho:
                for a,b in((-.3,0),(.25,.55),(.25,-.55)): s.E.mecha((q*(x+.02+a*.1),u.y+b*.12,u.z+.14*k),(q*.35,b*.5,1),(0,-1,0),.13*k,.034,s.m(espinho),"upperarm"+L,0)
            if franja:
                for a in range(9): t=math.pi*a/8; s.E.mecha((q*(x+.13*k),u.y+math.cos(t)*.11*k,u.z+.02+math.sin(t)*.09*k),(q*.8,math.cos(t)*.6,math.sin(t)*.3-.4),(q*.3,0,1),.10,.034,s.m(franja),"upperarm"+L)
    def capa(s,mat,barra=None,z0=1.50,z1=.38,la0=.17,la1=.34,y0=.13):
        K,N_=9,9; vs=[];w=[]
        for i in range(K+1):
            u=i/K; z=z0+(z1-z0)*u; la=la0+(la1-la0)*u**.7
            for j in range(N_+1):
                a=j/N_*2-1; vs.append(V((a*la,y0+.09*u+.05*(1-a*a)-.06*abs(a)*(1-u)+.018*math.sin(a*9),z-(random.random()*.10 if i==K else 0)))); p=u*3; b=min(2,int(p)); f=p-b; w.append({"spine_03":1.} if u<.03 else {f"capa{b+1}":1-f*(b<2),**({f"capa{b+2}":f} if b<2 else {})})
        fs=[[i*(N_+1)+j,i*(N_+1)+j+1,(i+1)*(N_+1)+j+1,(i+1)*(N_+1)+j] for i in range(K) for j in range(N_)]; b=len(s.E.v); c=len(s.E.m); s.E.add(vs,fs,s.m(mat)); s.E.w[b:]=w
        if barra:
            for i in range(K): s.E.m[c+i*N_]=s.E.m[c+i*N_+N_-1]=s.m(barra)
    def rabo(s,mat,r=(.045,.04,.035,.025),anel=None,ponta=None):
        for i in range(4): a=s.J[f"rabo{i+1}"]; b=s.J[f"rabo{i+2}"] if i<3 else a+(a-s.J["rabo3"]); s.E.tubo([a,b],[r[i],r[min(3,i+1)]*(1 if i<3 else .5)],s.m(ponta if ponta and i==3 else anel if anel and i%2 else mat),f"rabo{i+1}",8); s.E.bola(b,r[min(3,i+1)]*(1 if i<3 else .5),s.m(mat if not ponta or i<2 else ponta),f"rabo{i+1}",8)
    def botas(s,mat="bota",z=.36,trim="couro",r=.105):
        """cano dobrado em pontas, correia com fivela, biqueira e sola"""
        for k in(-1,1):
            L="_l" if k>0 else "_r"; q=[p for p,w in zip(s.P,s.W) if abs(p.z-z)<.03 and peso(w,"calf")>.6 and p.x*k>0]; x=sum(p.x for p in q)/len(q); y=sum(p.y for p in q)/len(q); R=max((p.xy-V((x,y))).length for p in q)+.016
            s.E.tubo([(x,y,z-.06),(x,y,z+.03)],[R*.96,R*1.20],s.m(trim),"calf"+L,6); q=[p for p,w in zip(s.P,s.W) if abs(p.z-.17)<.03 and peso(w,"calf","foot")>.6 and p.x*k>0]; c=sum(q,V())/len(q); R2=max((p.xy-c.xy).length for p in q)
            s.E.tubo([(c.x,c.y,.155),(c.x,c.y,.195)],[R2+.012]*2,s.m(trim),"calf"+L,6); s.E.caixa((c.x,c.y-R2-.012,.175),(.05,.03,.05),s.m("aco"),"calf"+L)
            q=[p for p,w in zip(s.P,s.W) if peso(w,"foot","ball")>.6 and p.x*k>0 and p.z<.06]; a,b=min(p.y for p in q),max(p.y for p in q); xa,xb=min(p.x for p in q),max(p.x for p in q); m=(xa+xb)/2; l=(xb-xa)/2+.008
            for y0,y1,o in((a-.012,a+(b-a)*.30,"ball"+L),(a+(b-a)*.30,b+.012,"foot"+L)): s.E.add([V((m+dx*l*(.78 if y_==a-.012 else 1),y_,zz)) for zz in(-.012,.026) for dx,y_ in((-1,y0),(1,y0),(1,y1),(-1,y1))],[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]],s.m("escuro2"),o)
    # ---- arma: cabo no eixo y (ponta em -y), fio para -x
    def cabo(s,a,b,r=.02,mat="madeira"): s.E.tubo([s.hd+V((0,a,0)),s.hd+V((0,b,0))],[r,r*.92],s.m(mat),"arma",8)
    def chapa(s,pts,mat,esp=.016,fio=()):
        n=len(pts); vs=[s.hd+V((a,b,z)) for z in(-esp,esp) for a,b in pts]
        for i in fio: vs[i].z=s.hd.z-.002; vs[i+n].z=s.hd.z+.002
        s.E.add(vs,[list(range(n)),list(range(n,2*n))[::-1]]+[[i,(i+1)%n,n+(i+1)%n,n+i] for i in range(n)],s.m(mat),"arma")
    # ---- fotos
    def fecha(s,liso=()):
        s.E.v=[s.RC(v) if isinstance(w,str) and (w=="Head" or w.startswith("cab")) else v for v,w in zip(s.E.v,s.E.w)]; s.x=s.E.objeto("extras",s.arm,s.P,s.W,s.mw,s.M)
        for p in s.x.data.polygons: p.use_smooth=p.material_index not in [s.I.get(n) for n in liso]
    def fotos(s,TUDO,out,quais,dirs,wa0=-28,punho=True):
        arm=s.arm; W,H,ch=s.H; g,mz=prepara(arm,s.ppu,W,H,chao=ch); c=bpy.context.scene; os.makedirs(out,exist_ok=True); F={}
        if punho:
            acao(arm,"Sword_Idle"); c.frame_set(0); F={b.name:b.matrix_basis.copy() for b in arm.pose.bones if b.name.startswith(DED)}
            for n in list(F):
                if n.endswith("_l"): q=F[n[:-2]+"_r"].to_quaternion(); F[n]=Quaternion((q.w,q.x,-q.y,-q.z)).to_matrix().to_4x4()
            for a in bpy.data.actions:
                for la in a.layers:
                    for st in la.strips:
                        for cb in st.channelbags:
                            for fc in list(cb.fcurves):
                                if any(f'"{d}' in fc.data_path for d in DED): cb.fcurves.remove(fc)
        def gira(n,e,esc=None):
            if n in arm.pose.bones: B=arm.data.bones[n].matrix_local.to_3x3(); R_=B.inverted()@(Matrix.Rotation(math.radians(e[2]),3,"Z")@Matrix.Rotation(math.radians(e[1]),3,"Y")@Matrix.Rotation(math.radians(e[0]),3,"X"))@B; arm.pose.bones[n].matrix_basis=R_.to_4x4()@Matrix.Scale(esc if esc is not None else 1,4)
        for i,k in enumerate(TUDO):
            if quais!="tudo" and str(i) not in quais.split(","): continue
            a,f=k["a"],float(k["f"]); acao(arm,a); [setattr(arm.pose.bones[n],"matrix_basis",m) for n,m in F.items()]; c.frame_set(int(f),subframe=f-int(f)); fa=k.get("fase",0)*2*math.pi; bal=k.get("bal",1.); ve=k.get("vento",0)
            gira("arma",(0,k.get("roda",0),wa0+k.get("wa",0))); gira("orbe",(0,0,0),max(.001,k.get("orb",0)))
            for n in range(1,5): gira(f"rabo{n}",(ve*.25*(n<2)+5*math.sin(fa*2-n),0,(9+n*3)*bal*math.sin(fa-n*.8)))
            for n in range(1,4): gira(f"capa{n}",(ve*(.9 if n==1 else .25)+5*bal*math.sin(fa*2-n*.9),0,2*bal*math.sin(fa-n))); gira(f"cab{n}",(ve*(.8 if n==1 else .2)+6*bal*math.sin(fa*2-n*.9),0,8*bal*math.sin(fa-n*.7)))
            for sg,L in((1,"_l"),(-1,"_r")): z=k.get("asa",12); gira("asa"+L,(0,-sg*z,sg*k.get("asaz",0))); gira("asb"+L,(0,-sg*k.get("asb",z*.5),0))
            ext=k.get("osso",{}); 
            for n,e in ext.items():                                # ajuste por cima da pose da biblioteca
                pb=arm.pose.bones[n]; pb.matrix_basis=pb.matrix_basis@Matrix.Rotation(math.radians(e[0]),4,"X")@Matrix.Rotation(math.radians(e[2]),4,"Z")
            mor=k.get("mor"); morto=mor or a=="Death01" and f>14; dq=lambda b: b.matrix.to_quaternion()@arm.data.bones[b.name].matrix_local.to_quaternion().inverted(); ID=Quaternion()
            def poe(n,D): bpy.context.view_layer.update(); pb=arm.pose.bones[n]; pb.matrix=Matrix.Translation(pb.matrix.translation)@(D@arm.data.bones[n].matrix_local.to_quaternion()).to_matrix().to_4x4()
            bpy.context.view_layer.update()
            if not morto and "Head" not in ext: poe("Head",dq(arm.pose.bones["Head"]).slerp(Quaternion((1,0,0),math.radians(k.get("nuca",s.nuca))),k.get("firme",.88)))   # olhar firme para a frente
            for n in("capa1","cab1","rabo1"):                      # pendem pela gravidade, nao pelo tronco
                if n in arm.pose.bones and not morto: bpy.context.view_layer.update(); pb=arm.pose.bones[n]; poe(n,Quaternion((1,0,0),math.radians(ve*(1 if n!="rabo1" else .3)+5*bal*math.sin(fa*2-1)))@dq(pb.parent).slerp(ID,.8)@Quaternion((0,0,1),math.radians((10 if n=="rabo1" else 5)*bal*math.sin(fa-.8))))
            if "escudo" in arm.pose.bones and (k.get("guarda") or any("escudo" in o.vertex_groups for o in vivos_(arm))):      # em pe, na frente e do lado de fora do braco, seja qual for a pose do antebraco
                guarda(arm,k,i,mor,dq,poe)
            if "mira" in k: poe("arma",Quaternion((1,0,0),math.radians(k["mira"])))      # lanca apontada para o alvo, nao para onde a mao vira
            if k.get("solta"): arm.pose.bones["arma"].matrix_basis=Matrix.Scale(.001,4)
            al=k.get("al",0); esc=k.get("esc",1)
            if mor:
                g.scale=(1,1,1); bpy.context.view_layer.update(); efeitos(s,g,arm,i-24)
                al=k["assento"] if "assento" in k else assenta(g,k.get("pi",0),k.get("rola",0),k["chao"]) if vivos(g) and esc>.01 else k["chao"]; print("ASSENTO",i,al); inteiro=not vivos(g); al=0 if inteiro else al
            for d in dirs:
                r=math.radians(45*d); av=k.get("av",0); g.location=(av*math.sin(r),-av*math.cos(r),al); g.scale=(esc,)*3; Mg=None
                if mor and s.sol:                                # soltos vivem no chao da criatura, sem girar com o corpo
                    g.rotation_euler=(math.radians(k.get("pi",0)),math.radians(k.get("rola",0)),math.radians(45*d+k.get("ya",0))); bpy.context.view_layer.update(); inv=g.matrix_world.inverted()@Matrix.Rotation(r,4,"Z")
                    for z in s.sol: z.poe(k["t"]); z.o.matrix_parent_inverse=inv
                fotografa(g,mz,out,f"q{i:02}",[d],0,k.get("pi",0),k.get("ya",0),k.get("rola",0))
def guarda(arm,k,i,mor,dq,poe):
    """guarda de escudo (medida em Idle_Shield_Loop e no cavaleiro do KayKit): cotovelo dobrado para fora, antebraco na frente do ombro
    e o escudo em pe, preso nas costas do antebraco. esc_m: punho em relacao ao ombro, no giro do tronco; na morte vai com o braco"""
    B=arm.pose.bones; at=bpy.context.view_layer.update; at(); u,e,h=B["upperarm_l"],B["lowerarm_l"],B["hand_l"]
    if not mor or i<26:
        t_=dq(B["spine_02"])@Vector((0,-1,0)); G=Quaternion((0,0,1),math.atan2(t_.x,-t_.y)*k.get("esc_g",.5)); S=u.matrix.translation.copy(); a=(e.matrix.translation-S).length; b=(h.matrix.translation-e.matrix.translation).length
        d=G@Vector(k.get("esc_m",(-.08,-.70,-.52)))*(a+b); l=min(d.length,(a+b)*.98); d.normalize(); c=(a*a-b*b+l*l)/(2*l); p=G@Vector(k.get("esc_c",(.95,.25,-.35))); p=(p-d*p.dot(d)).normalized(); E=S+d*c+p*math.sqrt(max(0,a*a-c*c))
        def vai(b_,q): b_.matrix=Matrix.Translation(b_.matrix.translation)@(q@b_.matrix.to_quaternion()).to_matrix().to_4x4(); at()
        vai(u,(e.matrix.translation-S).rotation_difference(E-S)); o=e.matrix.translation.copy(); vai(e,(h.matrix.translation-o).rotation_difference(S+d*l-o)); h.matrix_basis=Matrix(); at()
    m=dq(e)@Quaternion((1,0,0),math.radians(-90))@Quaternion((0,1,0),math.pi); f=(h.matrix.translation-e.matrix.translation); n=f.cross(Vector((0,0,1)))
    if n.length<.05: D=m
    else: n.normalize(); n=-n if n.y>0 and abs(n.y)>abs(n.x) or n.x<0 and abs(n.x)>=abs(n.y) else n; D=Quaternion((0,0,1),math.atan2(n.x,-n.y)*.45)@Quaternion((1,0,0),math.radians(k.get("esc_rx",-8)))
    poe("escudo",D.slerp(m,min(1,max(0,i-25)/4)) if mor else D)
def vivos_(arm): return [o for o in arm.children_recursive if o.type=="MESH" and not o.hide_render]
def q(a,f,**k): return dict(a=a,f=f)|k
def ciclo(a,fim,n,**k): return [q(a,i*fim/n,fase=i/n,**k) for i in range(n)]
MORTE=lambda **k:[q("Death01",f,bal=.3,**k) for f in(4,10,16,22,28,36,46,58)]
