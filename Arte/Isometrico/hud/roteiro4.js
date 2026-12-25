// um capitulo por raca: escolha, salao, partida, painel da torre, pausa, bestiario, fim e volta. window.CAP = indice
(()=>{window.gravando=true;const ci=window.CAP,r=['goblin','humano','elfo','anao'][ci],DUR=66;relogio=ci*3.1;let s=0,cx=1300,cy=950;const m=$('mao'),E=[],F=(t0,q,f)=>E.push([t0,q,f]),car=r=>()=>$('carta_'+r),men=n=>()=>[...$('menu').children].find(b=>b.textContent.includes(n)),slot=i=>()=>$('slots').querySelectorAll('.slot')[i],clk=(t0,q)=>F(t0,q,()=>q().click());
 if(!$('escolha').open)abre('escolha');setRaca(['anao','goblin','humano','elfo'][ci]);
 F(1.4,car(r),()=>car(r)().focus());clk(3.4,car(r));
 ['Talentos','Relíquias','Heróis','Inventário','Estatísticas','Conquistas','Chefes'].forEach((n,i)=>F(12+i*.55,men(n),()=>men(n)().focus()));
 clk(17,()=>$('jogar'));const P=[[[1560,730],[1160,855]],[[440,480],[680,305]],[[360,730],[520,680]],[[1480,480],[1240,305]]][ci],q=[[1,0],[0,1],[2,0],[1,2]][ci];
 F(17.6,[960,700],()=>{ond=ci});clk(19.4,slot(q[0]));F(20.6,P[0],()=>clica(mx,my));clk(22.4,()=>$('pri').children[2]);clk(23.8,()=>$('pri').children[0]);
 clk(25,slot(q[1]));F(26.2,P[1],()=>clica(mx,my));F(28.4,[1000,700],()=>{sel=null});clk(36,()=>$('bv'));clk(41,()=>$('bv'));clk(41.4,()=>$('bv'));
 clk(44.5,()=>$('bp'));clk(46.6,()=>$('pausa').querySelector('[data-a]'));[1,2,3,4].forEach((k,i)=>F(48+i*1.3,()=>$('lista').querySelectorAll('button')[k],()=>$('lista').querySelectorAll('button')[k].focus()));clk(53.4,()=>$('best').querySelector('[data-f]'));
 F(55,[960,640],()=>{if(ci===3){hp=0;treme=.6;queda=0}else{ond=8;fila=[];for(const o of mon)if(o.hp>0)fere(o,999)}});clk(61.5,()=>$('fim').querySelector('[data-s]'));
 window.passoVideo=()=>{const dt=.04;m.style.display='block';s+=dt;const e=E[0];if(e){const q=typeof e[1]==='function'?e[1]():e[1];if(s>=e[0]-.9&&q){let X,Y;if(Array.isArray(q))[X,Y]=q;else{const r=q.getBoundingClientRect();X=r.left+r.width/2;Y=r.top+r.height*.6}const k=Math.min(1,dt/Math.max(dt,e[0]-s)*2);cx+=(X-cx)*k;cy+=(Y-cy)*k;if(s>=e[0]){cx=X;cy=Y;mx=X;my=Y;e[2]();E.shift()}}}
  const d=document.querySelector('dialog[open]');(d||$('palco')).append(m);mx=cx;my=cy;for(let i=0;i<(noSalao()||d?1:vel);i++)vai(dt);grande(s);const p=m.parentElement;if(p.id!=='palco'){const r=p.getBoundingClientRect();m.style.left=cx-r.left+'px';m.style.top=cy-r.top+'px'}else{m.style.left=cx+'px';m.style.top=cy+'px'}return s<DUR}})()
