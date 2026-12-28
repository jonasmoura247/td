# Mapas, castelos, HUD e armaduras (aprovado em 28/12/2026)

1. **Mapa Natural** — feito: rota única em zigue-zague, ponte, 4 castelos com 3 estados. No `Mapa_1`; por enquanto as 50 fases abrem nele.
2. (feito em 28/12/2026) **HUD nova do zero**: ouro, vida do castelo, barra de construção embaixo, próxima onda (raça, quantidade, lado, armadura), tropas, até 3 heróis, 5 relíquias, tenda, XP, pausa.
3. **Armaduras, torres e ondas**: a raça do jogador nunca vem contra ele.
   - Goblin: couro sujo (resiste a veneno, fraco a fogo). Humano: ferro (resiste a físico, fraco a magia). Elfo: manto encantado (resiste a magia, fraco a físico). Anão: placa de forja (resiste a fogo, fraco a veneno). Monstros são neutros e têm armadura própria.
   - 3 torres por raça (físico, fogo, veneno), 3 melhorias cada e venda. Magia vem dos magos; o anão precisa ganhar um.
   - Ondas 5, 7, 10, 15, 15, 20, 25, 30, com chefe na 3, 6 e 8 e inimigos mais fortes a cada onda.
4. **Outros mundos**, um por vez: Gelo (duas entradas que se juntam; gelo acelera), Magma (a lava fecha uma ponte e abre outra), Deserto (castelo no meio, 4 lados, tempestade encurta o alcance), Floresta Sombria (trilha abre em três, névoa). As 10 fases do mundo usam o mesmo mapa, cada vez mais difícil.

Cada etapa mostra o visual para aprovação antes de entrar no jogo.

## Gerar de novo
`natural/tudo.sh` (Blender 5.3, ~2 min) → `python recorte.py f/n <TD/Assets/Sprites/Isometrico>` → no Unity, menu **TD > Aplicar Mapa Natural**.
