"""entrada.html (de aj4) -> castelos.html: castelo, sombra, fogo e torres por raca."""
s = open("entrada.html", encoding="utf8").read()
def tr(a, b):
    global s; assert s.count(a) == 1, (s.count(a), a[:70]); s = s.replace(a, b)
tr("c.drawImage(im['cena'+e],0,0);", "c.drawImage(im.campo,0,0);c.drawImage(im['som_'+raca+e],480,10);")
i = s.index("L.push({k:-500,f(){c.drawImage(im['castelo'+e],0,0);"); j = s.index("INFO.luzes.forEach(p=>L.push", i)
s = s[:i] + """L.push({k:-500,f(){c.drawImage(im['cast_'+raca+e],480,10);const F=FOGOS[raca];if(e<2)[[3,-3],[3,3],[-3,-3],[-3,3]].forEach((p,i)=>{if(F.c&&!(e===1&&i===0))fogo(p[0],p[1],F.c,i)});if(e<2)F.x.forEach((p,i)=>fogo(p[0],p[1],p[2],i+7));if(raca==='elfo'&&e<2)for(let n=0;n<16;n++){const u=(t*(.10+n%5*.02)+n*.137)%1,[X,Y]=P2(Math.sin(n*2.4)*1.9,Math.cos(n*2.4)*1.9,6.3-u*4.6);c.fillStyle=n%3?'#b8f0c0':'#5ce8d8';const z=n%4?2:4;c.fillRect(X+Math.round(Math.sin(t*1.3+n)*5)*2,Y,z,z)}if(e){fogo(1.3,-.2,e>1?.9:2.75,5);fogo(2.4,-2.2,1.2,6)}}});""" + s[j:]
tr("function fogo(x,y,z,k){", "const FOGOS={goblin:{c:3.3,x:[]},humano:{c:3.5,x:[]},elfo:{c:0,x:[]},anao:{c:3.2,x:[[0,0,5.34],[1.35,.95,3.33]]}};function fogo(x,y,z,k){")
tr("i=im['t_'+n];", "i=im['t_'+raca+'_'+n];")
s = s.replace("'t_besta'", "'t_goblin_besta'").replace("'t_fogo'", "'t_goblin_fogo'").replace("'t_veneno'", "'t_goblin_veneno'")
tr("[0,1].forEach(k=>{const i=document.querySelector(`[data-n=u${k}] img`)", "['besta','fogo','veneno'].forEach(k=>{const i=document.querySelector(`[data-n=${k}] img`);if(i)i.src=IMG['m_t_'+r+'_'+k]});[0,1].forEach(k=>{const i=document.querySelector(`[data-n=u${k}] img`)")
tr("tor.forEach(q=>L.push({k:q.x-q.y,","tor.forEach(q=>L.push({k:K(q),")
tr("<title>TD - entrada e HUD por raça", "<title>TD - castelos, torres e HUD por raça")
open("castelos.html", "w", encoding="utf8").write(s)
m = open("montar2.py", encoding="utf8").read()
def tm(a, b):
    global m; assert m.count(a) == 1, a; m = m.replace(a, b)
tm('for k in ("cena", "castelo"): [pal(f"{k}{e}", f"{V}{k}{e}.png") for e in range(3)]', '''b("campo", "../racas/campo.png")
for f in glob.glob("../racas/cast_*.png") + glob.glob("../racas/som_*.png") + glob.glob("../racas/t_*_*.png"): b(f.replace("\\\\", "/").split("/")[-1][:-4], f)
for f in glob.glob("../racas/t_*_*.png"):
    q = Image.open(f); q = q.crop(q.getbbox()); q.save("tmp_t.png"); b("m_" + f.replace("\\\\", "/").split("/")[-1][:-4], "tmp_t.png")''')
tm('for n in "t_besta t_fogo t_veneno pirata".split()', 'for n in "pirata".split()'); tm('open("entrada.html"', 'open("castelos.html"'); tm("TD - prototipo entrada e HUD.html", "TD - prototipo castelos e HUD.html")
open("montar3.py", "w", encoding="utf8").write(m)
