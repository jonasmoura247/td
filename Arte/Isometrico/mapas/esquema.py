from PIL import Image, ImageDraw, ImageFont
F=lambda s,b=True: ImageFont.truetype('C:/Windows/Fonts/'+('segoeuib.ttf' if b else 'segoeui.ttf'),s)
W,H=1080,2300
im=Image.new('RGB',(W,H),(24,26,34)); d=ImageDraw.Draw(im)
d.text((40,28),'5 mundos, 5 jeitos de defender',font=F(46),fill='white')
d.text((40,90),'Esquema das rotas (não é a arte final)',font=F(28,False),fill=(170,178,195))
# coordenadas 0-100 x 0-60 ; rotas = lista de caminhos ; ultimo ponto = castelo
M=[('1. Natural','Uma estrada só, cheia de curvas.','Aprender onde a torre pega 2 curvas.',(74,112,62),(196,164,110),
    [[(0,12),(60,12),(60,28),(18,28),(18,46),(82,46)]],[],[]),
   ('2. Gelo','Duas entradas que se juntam no fim.','Defender a junção ou dividir? No gelo correm mais.',(150,186,208),(236,244,250),
    [[(0,10),(38,10),(38,30),(82,30)],[(0,50),(38,50),(38,30),(82,30)]],[((14,10),(32,10)),((14,50),(32,50))],[]),
   ('3. Magma','A lava fecha uma ponte e abre a outra.','A rota muda no meio da partida.',(66,44,44),(150,112,96),
    [[(0,30),(28,30),(28,10),(66,10),(66,30),(86,30)],[(0,30),(28,30),(28,50),(66,50),(66,30),(86,30)]],[],[(47,10,'abre'),(47,50,'fecha')]),
   ('4. Deserto','Castelo no meio, ataque dos 4 lados.','Tempestade de areia encurta o alcance das torres.',(196,160,98),(236,212,156),
    [[(0,30),(50,30)],[(100,30),(50,30)],[(50,0),(50,30)],[(50,60),(50,30)]],[],[]),
   ('5. Floresta Sombria','Trilha que se divide em três, na névoa.','Só se vê o inimigo perto de torre ou tocha.',(36,48,50),(112,104,92),
    [[(0,30),(22,30),(22,8),(74,8),(74,30),(88,30)],[(0,30),(88,30)],[(0,30),(22,30),(22,52),(74,52),(74,30),(88,30)]],[],[])]
y=150
for n,(t,a,b,chao,via,rotas,gelo,pontes) in enumerate(M):
    x0,y0,w,h=40,y,560,380
    d.rounded_rectangle((x0,y0,x0+w,y0+h),18,fill=chao)
    P=lambda p:(x0+20+p[0]*(w-40)/100, y0+20+p[1]*(h-40)/60)
    for larg,cor in((50,tuple(int(c*.6) for c in via)),(40,via)):
        for r in rotas:
            q=[P(p) for p in r]; d.line(q,fill=cor,width=larg)
            for c in q: d.ellipse((c[0]-larg/2,c[1]-larg/2,c[0]+larg/2,c[1]+larg/2),fill=cor)
    for s,e in gelo: d.line((P(s),P(e)),fill=(110,190,240),width=40)
    for px,py,k in pontes:
        c=P((px,py)); cor=(90,200,110) if k=='abre' else (240,90,40)
        d.rectangle((c[0]-34,c[1]-26,c[0]+34,c[1]+26),fill=cor); d.text(c,k,font=F(20),fill='black',anchor='mm')
    for r in {r[0] for r in rotas}:
        c=P(r); d.ellipse((c[0]-19,c[1]-19,c[0]+19,c[1]+19),fill=(214,60,60),outline='white',width=4)
    c=P(rotas[0][-1]); d.rounded_rectangle((c[0]-34,c[1]-34,c[0]+34,c[1]+34),8,fill=(70,110,210),outline='white',width=5)
    d.text(c,'C',font=F(36),fill='white',anchor='mm')
    def wrap(txt,yy,f,cor):
        l=''
        for p in txt.split():
            if d.textlength(l+p,font=f)>410: d.text((630,yy),l,font=f,fill=cor); yy+=f.size+10; l=''
            l+=p+' '
        d.text((630,yy),l,font=f,fill=cor); return yy+f.size+24
    yy=wrap(t,y0+40,F(38),'white'); yy=wrap(a,yy,F(29,False),(222,226,236)); wrap(b,yy,F(29),(255,206,110))
    y+=410
d.ellipse((40,H-62,68,H-34),fill=(214,60,60)); d.text((80,H-68),'entrada dos inimigos',font=F(26,False),fill='white')
d.rounded_rectangle((400,H-64,430,H-34),5,fill=(70,110,210)); d.text((442,H-68),'castelo',font=F(26,False),fill='white')
im.save('esquema_mapas.png')
