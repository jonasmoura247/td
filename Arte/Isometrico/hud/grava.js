async (page) => {
 const D='C:/Users/Jonas/AppData/Local/Temp/claude/s/527644595209/scratchpad/hud/quadros/';
 await page.setViewportSize({width:1920,height:1080}); await page.goto('http://127.0.0.1:8772/hud_pronto.html?'+Date.now()); await page.waitForFunction('window.pronto===true',null,{timeout:60000});
 await page.evaluate(()=>{window.gravando=true; mx=960;my=620; let s=0,cx=1200,cy=700,n=0; const m=$('mao'); window.leg=0;
  const slot=i=>()=>$('slots').querySelectorAll('.slot')[i]; const E=[]; // [tempo, x, y ou elemento, acao]
  const poe=(t0,i,x,y)=>{E.push([t0,slot(i),()=>slot(i)().click()],[t0+1.3,[x,y],()=>clica(mx,my)])};
  poe(1.6,1,1580,740); E.push([5.2,()=>$('pri').children[2],()=>$('pri').children[2].click()],[6.6,[1100,880],()=>{sel=null}]);
  poe(17.5,0,460,500); E.push([20.6,[1000,860],()=>{sel=null}]); window.poe2=[31,2,340,740]; poe(31,2,340,740); E.push([34,[1000,860],()=>{sel=null}]);
  E.push([45,()=>$('bp'),()=>$('bp').click()],[47.6,()=>$('pausa').querySelector('[data-a]'),()=>$('pausa').querySelector('[data-a]').click()]);
  [1,2,3,4].forEach(i=>E.push([48.8+i*1.5,()=>$('lista').querySelectorAll('button')[i],()=>$('lista').querySelectorAll('button')[i].click()]));
  E.push([56.8,()=>$('best').querySelector('[data-f]'),()=>$('best').querySelector('[data-f]').click()],[57.6,[960,700],()=>{ond=8;fim()}]);
  window.passoVideo=()=>{const dt=.04; if(n*dt<10.4){vitrine(n*dt);if(n===259)c.setTransform(1,0,0,1,0,0);n++;return true} $('hud').hidden=false; m.style.display='block'; n++; s+=dt; const e=E[0]; if(e){const q=typeof e[1]==='function'?e[1]():e[1]; if(s>=e[0]-.9&&q){let X,Y; if(Array.isArray(q))[X,Y]=q; else{const r=q.getBoundingClientRect();X=r.left+r.width/2;Y=r.top+r.height*.6} const k=Math.min(1,dt/Math.max(dt,e[0]-s)*2); cx+=(X-cx)*k;cy+=(Y-cy)*k; if(s>=e[0]){cx=X;cy=Y;mx=X;my=Y;e[2]();E.shift()}}}
   if(document.querySelector('dialog[open]'))document.querySelector('dialog[open]').append(m); else $('palco').append(m); mx=cx;my=cy; vai(dt); const dl=m.parentElement; if(dl.id!=='palco'){const r=dl.getBoundingClientRect();m.style.left=cx-r.left+'px';m.style.top=cy-r.top+'px'}else{m.style.left=cx+'px';m.style.top=cy+'px'} grande(s); return s<61}; });
 globalThis.__q=0; const lista=globalThis.__amostra; let i=0, vivo=true;
 (async()=>{ try{ while(vivo){ vivo=await page.evaluate(()=>passoVideo()); await page.screenshot({path:D+String(i).padStart(5,'0')+'.jpg',type:'jpeg',quality:93}); i++; } await page.screenshot({path:D+'fim.png'}); }catch(e){ await page.evaluate(m=>{document.title='ERRO '+m},String(e)).catch(()=>{}); } })();
 return 'gravando';
}
