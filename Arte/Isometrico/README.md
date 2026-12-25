# Fontes da arte isométrica

Tudo é desenhado por script no Blender 5.3 (sem janela) e pintado em pixel art com Python (numpy + Pillow).

- `criaturas/` — 17 criaturas, 8 direções. `bash todas.sh` renderiza em `jogo/`; `python exporta_unity.py <TD/Assets/Sprites/Isometrico>` gera folha + json.
- `racas/` — chão, castelos (3 estados: inteiro, danificado, destruído) e torres das 4 raças. `castelo.py`, `torre.py`, `campo.py` renderizam; `exporta_unity.py` gera as folhas.
- `hud/` — protótipo em HTML das telas e HUDs por raça (`TD - prototipo castelos e HUD.html` abre direto no navegador). Ainda não está no Unity.

No Unity: menu **TD > Aplicar Visual Isometrico** importa as folhas e veste prefabs e Mapa_1.
