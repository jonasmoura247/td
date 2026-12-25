N12="orc ogro tigre minotauro golem formiga espantalho amazona harpia fada pirata goblin_chefe"
{ for n in $N12; do for a in parado andar atacar morrer; do echo "$n $a jogo 44"; done; done; for n in lobo esqueleto zumbi rato aranha; do echo "$n parado jogo 44"; done; } | xargs -P 6 -L1 bash um2.sh
