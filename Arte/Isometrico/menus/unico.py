"""menus.html + arte/ -> um html so, que abre em qualquer lugar"""
import base64,os,mimetypes,json,sys
t=open('menus.html',encoding='utf8').read(); M={}; mimetypes.add_type('image/webp','.webp')
for n in sorted(os.listdir('arte')):
    if n=='Jersey10.ttf' : continue
    b=open('arte/'+n,'rb').read()
    if n.endswith('.json'): M[n]=b.decode(); continue
    M[n]=f'data:{mimetypes.guess_type(n)[0]};base64,'+base64.b64encode(b).decode()
usa=[n for n in M if n.endswith('.json') or any(k in n for k in('pausa_painel','botao_','casa76','selecionado','castelo_')) or n in t or n.startswith(('f_','band_','tal_','runa_','reliq_','cria','mapa','castelos','chao','mundo','salao','pergaminho','partida')) or n.endswith(('_46.png','_salao.png','_anim.png')) or n in('livro.png','moeda.png','cadeado.png','tenda_goblin.png')]
t=t.replace('url(arte/Jersey10.ttf)','url(data:font/ttf;base64,'+base64.b64encode(open('arte/Jersey10.ttf','rb').read()).decode()+')').replace('<script>','<script>const ARTE='+json.dumps({n:M[n] for n in usa})+';window.ARTE=ARTE;</script><script>',1)
open(sys.argv[1],'w',encoding='utf8').write(t); print(len(t)//1024,'KB',len(usa))
