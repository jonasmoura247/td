# acabamento no tamanho do jogo (32 px por unidade); so faz o que falta, um por vez
cd "$(dirname "$0")"; export BLOCO=6
faz() { [ "$(command ls $2 2>/dev/null | command wc -l)" = "$(command ls $1/*_a.png | command wc -l)" ] || python acaba.py $1 $2; }
[ -d t ] && faz t novos/j6_orc
for n in ${*:-ogro minotauro golem espantalho amazona pirata chefe esqueleto zumbi tigre rato harpia fada lobo aranha formiga}; do faz novos/t_$n novos/j6_$n; [ -d novos/t_${n}_m ] && faz novos/t_${n}_m novos/j6_${n}_m; done; echo FEITO
