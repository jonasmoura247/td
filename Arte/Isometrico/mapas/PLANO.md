# Mapas, castelos, HUD e armaduras (aprovado em 28/12/2026)

1. **Mapa Natural** — feito: rota única em zigue-zague, ponte, 4 castelos com 3 estados. No `Mapa_1`; por enquanto as 50 fases abrem nele.
2. (feito em 28/12/2026) **HUD nova do zero**: ouro, vida do castelo, barra de construção embaixo, próxima onda (raça, quantidade, lado, armadura), tropas, até 3 heróis, 5 relíquias, tenda, XP, pausa.
3. **Armaduras, torres e ondas**: a raça do jogador nunca vem contra ele.
   - Goblin: couro sujo (resiste a veneno, fraco a fogo). Humano: ferro (resiste a físico, fraco a magia). Elfo: manto encantado (resiste a magia, fraco a físico). Anão: placa de forja (resiste a fogo, fraco a veneno). Monstros são neutros e têm armadura própria.
   - 3 torres por raça (físico, fogo, veneno), 3 melhorias cada e venda. Magia vem dos magos; o anão precisa ganhar um.
   - Ondas 5, 7, 10, 15, 15, 20, 25, 30, com chefe na 3, 6 e 8 e inimigos mais fortes a cada onda.
4. **Outros mundos**, um por vez: Gelo (duas entradas que se juntam; gelo acelera), Magma (a lava fecha uma ponte e abre outra), Deserto (castelo no meio, 4 lados, tempestade encurta o alcance), Floresta Sombria (trilha abre em três, névoa). **Mudança pedida em 28/12/2026: cada fase tem um mapa diferente, cada vez mais difícil** (50 mapas). Rotas propostas das 50 fases em `fases.py`, esperando aprovação.

5. **Tamanho aprovado em 28/12/2026: 3840x2160** (120 x 67,5 unidades), com a câmera andando e se ajustando a cada tela (`CameraResponsiva`). As 50 fases já estão no jogo (`Resources/Mapas/<fase>.prefab`), com teste de inimigo andando em cada estrada. Traçados em `natural/campo_fases.py`. **Nenhuma fase pode repetir o caminho de outra** (pedido do usuário): `fases.py` compara as 50 e dá erro acima de 70%. Os mundos 2 a 5 abrem no menu ao vencer a fase 10 do anterior (`MenuMapa`). As 15 criaturas atuais têm habilidade própria e só aparecem no seu mundo (29/12/2026, `ComposicaoDaOnda.Mundos`); Gelo e Sombria usam por enquanto um lobo e um zumbi gigantes como chefe. Faltam as criaturas novas (começando pelo Gelo), as regras de cada mundo e a dificuldade por fase.

Cada etapa mostra o visual para aprovação antes de entrar no jogo.

## Gerar de novo
`natural/tudo.sh` (Blender 5.3, ~2 min) → `python recorte.py f/n <TD/Assets/Sprites/Isometrico>` → no Unity, menu **TD > Aplicar Mapa Natural**.

Gelo: `gelo/jogo.sh <TD/Assets/Sprites/Isometrico>` → no Unity, **TD > Aplicar Mapa Gelo**. Para testar: **TD > Jogar o Mapa de Gelo**.

Mapas grandes: `natural/campo.sh <fase> goblin:0` desenha uma fase para aprovar (`2`, `gelo_2`, `magma_1`...). Da fase 2 em diante o castelo é o da fase 1 e só a sombra muda: basta `goblin:0`, o `recorte.py` e, no Unity, `-executeMethod AplicarMapaDeFase.PeloTerminal -fases natural_2,natural_3`. Fase 1: Para o jogo: `campo.sh <fase> <as 12 raca:estado> jogo` → `python recorte.py f/c<fase> <TD/Assets/Sprites/Isometrico> Natural<fase>` → no Unity, **TD > Aplicar Mapa Natural 1**. Para testar: **TD > Jogar o Mapa Natural 1**.
