. ./desc.sh; . ../goblin_ia/pedidos.sh
until [ -s fada_c1.png ]; do sleep 3; done; sleep 4
q() { bash ../goblin_ia/gera.sh $1 $2 "$3" $4; }
for n in orc ogro minotauro golem espantalho amazona pirata chefe esqueleto zumbi tigre rato harpia fada; do r=1; case $n in ogro|espantalho) r=2;; esac
q ${n}_m 7 "Keep exactly the same character, same colors, same clothes and same art style as the reference image, change only the pose: lying defeated flat on the ground on the stomach, body fully horizontal, head on the right side, eyes shut, limbs limp, the weapon lying on the ground in front, no blood. Single figure, plain flat magenta #FF00FF background, no shadow, no ground, no text." ${n}_$r.png; done
for n in lobo formiga aranha; do r=2; [ $n = lobo ] && r=1
q ${n}_m 7 "Keep exactly the same creature, same colors and same art style as the reference image, change only the pose: collapsed flat on the ground on its belly, legs limp and spread, head down on the right side, eyes shut, defeated, no blood. Single creature, plain flat magenta #FF00FF background, no shadow, no ground, no text." ${n}_$r.png
q ${n}_c1 1 "Keep exactly the same creature, same colors and same art style as the reference image, but seen from BEHIND at a three-quarter back angle, walking away toward the upper right, rear end closest to the viewer, the face is not visible. Same framing and size. Single creature, plain flat magenta #FF00FF background, no shadow, no ground, no text." ${n}_$r.png; done
