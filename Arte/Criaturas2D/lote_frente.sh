. ./desc.sh
for s in 1 2; do for n in orc ogro minotauro golem espantalho amazona pirata chefe esqueleto zumbi tigre rato harpia fada; do bash gera_bicho.sh ${n}_$s $s ../goblin_ia/a22.png "${D[$n]}"; done; done
