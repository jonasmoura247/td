. ../goblin_ia/pedidos.sh
B="full body, standing on the ground, three-quarter side view facing right, all legs clearly visible and clearly separated from each other. $EST. Single creature, plain flat magenta #FF00FF background, no shadow, no ground, no text."
for s in 1 2; do
bash ../goblin_ia/gera.sh lobo_$s $s "A fierce dire wolf standing on four legs, dark blue-grey shaggy fur, glowing red eyes, snarling with fangs, bushy tail, worn brown leather saddle armor strapped around the chest, tooth necklace, $B"
bash ../goblin_ia/gera.sh formiga_$s $s "A giant warrior ant with six long legs, dark red-brown glossy chitin, three body segments, spiky armored plates on the back, glowing orange eyes, big sharp mandibles, two bent antennae, $B"
bash ../goblin_ia/gera.sh aranha_$s $s "A giant swamp spider with eight long legs, dark olive green hairy body, big round segmented abdomen, cluster of glowing red eyes, long fangs dripping green venom, $B"
done
