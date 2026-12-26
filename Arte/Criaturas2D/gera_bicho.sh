# gera_bicho.sh nome semente ref "descricao" vista
. ../goblin_ia/pedidos.sh; cd ../bichos
FR="Replace the goblin in the reference image with a different character, keeping exactly the same pose, stance, arm and leg positions, framing and facing direction (three-quarter view facing right)"
CO="Replace the goblin in the reference image with a different character seen from BEHIND, keeping exactly the same back-view pose, stance, arm and leg positions, framing and direction; the face is not visible"
[ -f $1.png ] || bash ../goblin_ia/gera.sh $1 $2 "$([ "$5" = costas ] && echo $CO || echo $FR). New character: $4. No goblin features, no red scarf, no goblin helmet. $EST. Arms clearly separated from the torso, legs clearly apart. Single figure, plain flat magenta #FF00FF background, no shadow, no ground, no text." $3
