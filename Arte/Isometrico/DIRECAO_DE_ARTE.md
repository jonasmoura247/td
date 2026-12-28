# Direção de arte: pixel art 3D isométrica

Pedido do Jonas em 28/12/2026. Uma prioridade por vez, com aprovação visual antes de passar para a próxima. Antes de trocar um sistema, avaliar o impacto.

## Regras
- Nada de 3D realista com filtro pixelado, nem material fotorrealista: o visual é artesanal.
- Todo efeito respeita a densidade de pixels do jogo.
- Sem exagero de motion blur ou bloom.
- Personagens, inimigos, cenário e habilidades com a mesma luz, sombra, cor e proporção.
- Partículas não podem atrapalhar a leitura do combate. Qualidade sem perder desempenho.

## Prioridades (o que já vi no projeto em 28/12/2026)
1. **Identidade e renderização**: pixel nítido, paleta única, low-poly pintado à mão, silhueta forte, luz direcional, sombra de contato, materiais e normais estilizados, mesma densidade de pixels.
   Já existe na arte pronta (3D renderizado para sprite, paleta por material, luz única). Câmera Pixel Perfect está no Mapa_1. Falta: conferir a nitidez com o jogo rodando.
2. **Animação e combate**: transição entre animações, reação ao golpe, preparação, continuidade, rastros, explosão em camadas, fogo animado, fumaça que some, fragmentos, magia com runas e ondas, dano visível, tremor de tela controlado.
   Em andamento: torres e efeitos (só em montagem). Não achei no código: reação ao golpe, rastro, tremor de tela.
3. **Partículas e ambiente**: poeira, folhas, vento, luzinhas, fumaça, neblina, nuvens, chuva, elementos interativos. Otimizar.
   Existe: água e cenário animado (`Rio.cs`, `CenarioAnimado.cs`). Não achei partículas, vento nem clima.
4. **Luz e atmosfera**: luz global, oclusão, raios de sol, bloom leve, neblina de profundidade, luz por ambiente, color grading, reflexos, luz de magia e fogo.
   Existe: oclusão já pintada nos sprites. Luz 2D só na cena de teste.
5. **Cenário e detalhes**: vegetação e terreno variados, objetos destrutíveis, marcas de impacto, queimaduras, água, história no cenário, objetos animados.
   Existe: mapa Natural e castelos com estágios de estrago. Falta: marcas no chão e destrutíveis.
6. **Pós-processamento**: color grading, vinheta sutil, desfoque controlado ou desligado, upscale nítido, anti-aliasing certo, LOD, limite de efeitos ao mesmo tempo.
   Falta quase tudo.

## Torres e combinações (28/12/2026)
- O topo de toda torre é uma arma que projeta algo: balestra, canhão, morteiro. Nada de flor, frasco ou fogueira solta. Gerador: `mapas/natural/armas.py`.
- Efeitos feitos no mesmo 3D pintado das torres: `mapas/natural/efeitos.py`. O gás de veneno atual foi aprovado e fica (vem do pixelfx, licença MIT: incluir o aviso no jogo).
- Inimigo marcado (veneno, queimando) mostra a marca no corpo. Combinação pedida: **veneno + fogo = dano explosivo**. As outras combinações ainda dependem de aprovação.

## Checklist de qualidade (58 itens do Jonas)
- **Modelagem**: low-poly controlado; silhueta que se lê pequena; proporção estilizada; peças separadas; geometria artesanal; volume isométrico; LOD.
- **Materiais**: densidade de pixel única; paleta controlada; pintura à mão; relevo estilizado; diferença entre metal, madeira, pedra e tecido; oclusão; variação de material.
- **Luz e atmosfera**: luz global; sombra dinâmica e de contato; direção clara; bloom controlado; raios de luz; color grading; neblina; clima.
- **Partículas** (área em que ele mais quer investir): formatos variados; GPU se precisar; rastros; impacto; explosão em camadas (flash, expansão, fragmentos, dissipação); fumaça e fogo animados; energia mágica; fragmentos do ambiente; reação ao dano.
- **Animação**: esqueleto; transições; preparação; continuidade; reação ao golpe; cabelo, capa e acessórios; respiração parado; ritmo; squash and stretch.
- **Câmera e pós**: isométrica constante; pixel perfeito; motion blur só onde precisar; tremor leve; profundidade de campo desligada ou mínima; vinheta sutil; upscale nítido; anti-aliasing que não estrague o pixel.
- **Cenário**: vegetação ao vento; folhas e pétalas; objetos interativos; marcas de queimado e rachadura; água; variação de terreno; história no cenário; ciclo de luz e clima.
