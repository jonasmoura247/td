import pickle,sys
from PIL import Image
N=sys.argv[1:] or "orc ogro tigre minotauro golem formiga espantalho amazona harpia fada pirata goblin_chefe".split()
S=Image.new("RGB",(4*420,(len(N)+3)//4*440),(96,110,80))
for k,n in enumerate(N):
    a=pickle.load(open(f"dados/{n}_teste.pkl","rb"))[0]; im=Image.fromarray(a[2]); im=im.resize((im.width*2,im.height*2),0); S.paste(im,(k%4*420+(420-im.width)//2,k//4*440+430-im.height),im)
S.save("v.png")
