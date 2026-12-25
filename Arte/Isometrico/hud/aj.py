t=open("hud.html",encoding="utf8").read()
def tr(a,b):
    global t; assert t.count(a)==1,(a[:60],t.count(a)); t=t.replace(a,b)
tr("livro:['#d8573a #f1ede2 #7a2a1c','1111.111|12213221|12213221|12213221|12213221|12213221|11113111|.333333.']","livro:['#c9893f #f1ede2 #7a4a1c','.111111.|13111112|13122112|13122112|13111112|13111112|13222222|.111111.']")
tr("function solta(b,l){const[ux,uy]=LADO[l],r=13.4,j=(rnd()-.5)*2.6;","function solta(b,l){const[ux,uy]=LADO[l],r=13.4,j=[-.2,1.5,-1.8,.7,-1,2.1][vaga++%6];")
tr("j*1.1,ty","j*1.25,ty"); tr("uy*k:j*1.1","uy*k:j*1.25"); tr("avisoAte,acabou,semente;","avisoAte,acabou,semente,vaga=0;"); tr("semente=11;","semente=11;vaga=0;")
tr("window.vai=","""// abertura do video: os cinco de perto, andando, atacando, apanhando e caindo
window.vitrine=s=>{$('hud').hidden=true;c.setTransform(1,0,0,1,0,0);c.drawImage(im.cena0,0,0);c.fillStyle='rgba(14,20,42,.80)';c.fillRect(0,0,1920,1080);
 [['lobo',360,440],['esqueleto',960,440],['aranha',1560,440],['zumbi',660,900],['rato',1260,900]].forEach(([b,x,y],i)=>{const a=s-i*.12;for(let j=-40;j<=40;j+=4){const w=Math.round(200*Math.sqrt(1-j*j/1700)/4)*4;c.fillStyle='#31426c';c.fillRect(x-w,y+j,w*2,4)}
  let an='andar',f=Math.max(0,a)*B[b].pe,d=[0,1,2,3,4,5,6,7][Math.floor(Math.max(0,a)/.5)%8];if(a>4){an='atacar';d=0;f=(a-4)%1.1;if(a>6.2){an='andar';f=a*B[b].pe}if(a>8.6){an='morrer';f=a-8.6}}
  const A=ANIM[an],n=Math.floor(f/A[2]),q=A[0]+(an==='andar'?n%8:Math.min(n,A[1]-1)),hs=[6.4,7.5,8.6],k=hs.filter(h=>a>h).length,v=[1,.68,.3,0][k],bate=hs.some(h=>a>h&&a<h+.1);
  if(bate)c.filter='brightness(2.2)';spr(c,b,d,q,x,y,3);c.filter='none';c.textAlign='center';
  if(k){const top=y+R[b][0][0][5]*3-34;if(k<3||a<9.2){c.fillStyle='#000';c.fillRect(x-81,top,162,24);c.fillStyle=hsv(v);c.fillRect(x-78,top+3,Math.round(156*v),18)}const u=a-hs[k-1];if(u<.7){c.font='60px J';c.fillStyle='#070a12';c.fillText([32,38,30][k-1],x+124,top+4-u*50);c.fillStyle='#fff';c.fillText([32,38,30][k-1],x+120,top-u*50)}}
  c.font='50px J';c.fillStyle='#f1ede2';c.fillText(B[b].nome,x,y+100)})};
window.vai=""")
open("hud.html","w",encoding="utf8").write(t)
