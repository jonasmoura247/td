using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Janelas do lobby. Cada uma lê os dados da jornada e se refaz depois de cada escolha.</summary>
public partial class MenuLobby
{
    // Criatura do bestiário -> desenho na folha de criaturas e armadura que ela veste na batalha.
    private static readonly Dictionary<string, (string criatura, System.Func<(float, float, float, float)> armadura)> Bichos = new()
    {
        ["gob_guerreiro"] = ("Goblin", () => TabelaDeArmaduras.Da(TipoRaca.Goblin)), ["gob_lanceiro"] = ("GoblinLanceiro", () => TabelaDeArmaduras.Da(TipoRaca.Goblin)), ["gob_guerreiro_n"] = ("Goblin", () => TabelaDeArmaduras.Da(TipoRaca.Goblin)),
        ["hum_guerreiro"] = ("HumanoGuerreiro", () => TabelaDeArmaduras.Da(TipoRaca.Humano)), ["elf_assassino"] = ("ElfoAssassino", () => TabelaDeArmaduras.Da(TipoRaca.Elfo)), ["elf_mago"] = ("ElfoMago", () => TabelaDeArmaduras.Da(TipoRaca.Elfo)), ["ana_guerreiro"] = ("AnaoGuerreiro", () => TabelaDeArmaduras.Da(TipoRaca.Anao)),
        ["mob_espantalho"] = ("Espantalho", () => TabelaDeArmaduras.Do(typeof(MobEspantalho))), ["mob_zumbie"] = ("Zumbi", () => TabelaDeArmaduras.Do(typeof(MobZumbie))), ["mob_esqueleto"] = ("Esqueleto", () => TabelaDeArmaduras.Do(typeof(MobEsqueleto))), ["mob_orc"] = ("Orc", () => TabelaDeArmaduras.Do(typeof(MobOrc))),
        ["mob_lobo"] = ("Lobo", () => TabelaDeArmaduras.Do(typeof(MobLobo))), ["mob_aranha"] = ("Aranha", () => TabelaDeArmaduras.Do(typeof(MobAranha))), ["mob_harpia"] = ("Harpia", () => TabelaDeArmaduras.Do(typeof(MobHarpia))), ["mob_formiga"] = ("Formiga", () => TabelaDeArmaduras.Do(typeof(MobFormiga))),
        ["mob_tigre"] = ("Tigre", () => TabelaDeArmaduras.Do(typeof(MobTigre))), ["mob_amazon"] = ("Amazona", () => TabelaDeArmaduras.Do(typeof(MobAmazona))), ["mob_golempedra"] = ("Golem", () => TabelaDeArmaduras.Do(typeof(MobGolemPedra))), ["mob_minotauro"] = ("Minotauro", () => TabelaDeArmaduras.Do(typeof(MobMinotauro))),
        ["mob_ogre"] = ("Ogro", () => TabelaDeArmaduras.Do(typeof(MobOgre))), ["mob_rato"] = ("Rato", () => TabelaDeArmaduras.Do(typeof(MobRato))), ["mob_fada"] = ("Fada", () => TabelaDeArmaduras.Do(typeof(MobFada)))
    };

    static MenuLobby()
    {
        // As criaturas mais novas têm o mesmo nome no script, no desenho e no bestiário.
        foreach (System.Type t in TabelaDeArmaduras.TodosOsMonstros)
            if (!Bichos.Values.Any(b => "Mob" + b.criatura == t.Name)) Bichos.TryAdd(t.Name.ToLowerInvariant().Replace("mob", "mob_"), (t.Name[3..], () => TabelaDeArmaduras.Do(t)));
    }

    private string _aberta, _no, _bicho, _item, _confirma;
    private int _abaBestiario, _abaEstatisticas;

    /// <summary>Símbolo de uma criatura do bestiário, ou null se ela ainda não tem desenho.</summary>
    public static string DesenhoDoBicho(string id) => Bichos.TryGetValue(id, out var b) ? b.criatura : null;

    private static void Salvar(System.Action<DadosSlotSave> muda) => SaveSlotManager.Instance.AtualizarSlotAtivo(muda);

    // ─── Talentos ───

    private void Talentos()
    {
        string foco = EmFoco;
        TalentTreeDatabase arvore = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry[] nos = arvore != null ? arvore.ObterNos(Dados.raca) : null;
        if (nos == null || nos.Length == 0)
        {
            Paragrafo(Janela("Talentos", 1000, 420), $"Os {RacasDoMenu.De(Dados.raca).nome.ToLowerInvariant()} ainda não têm talentos.", 0, 110, 888, _texto);
            Focar(null);
            return;
        }
        arvore.RecalcularPontosDisponiveis(Dados);
        if (nos.All(n => !string.IsNullOrEmpty(n.caminho)))
        {
            Caminhos(arvore, nos);
            Focar(foco);
            return;
        }
        RectTransform j = Janela("Talentos", 1560, 880);
        Ficha(j, "Pontos: " + Colorir(Dados.talentos.pontosDisponiveis.ToString(), Dourado), 1330, 4, 36, true);

        // Uma linha por nível; os talentos ficam centrados nela.
        List<TalentNodeEntry[]> linhas = nos.Where(n => n != null).GroupBy(n => n.nivelMinimoRaca).OrderBy(g => g.Key).Select(g => g.OrderBy(n => n.coluna).ToArray()).ToList();
        Vector2 Centro(int linha, int i) => new Vector2(430 + (i - (linhas[linha].Length - 1) / 2f) * 280f, 230 + linha * 230);
        bool Tem(TalentNodeEntry n) => Dados.talentos.nosDesbloqueados.Contains(n.id);
        for (int passo = 0; passo < 2; passo++) // contorno e, por cima, a linha
            for (int l = 1; l < linhas.Count; l++)
                for (int i = 0; i < linhas[l - 1].Length; i++)
                foreach (int k in Enumerable.Range(0, linhas[l].Length))
                {
                    Vector2 a = Centro(l - 1, i), b = Centro(l, k);
                    Color cor = passo == 0 ? _contorno : Tem(linhas[l - 1][i]) ? Dourado : _placa;
                    float g = passo == 0 ? 8f : 4f, meio = (a.y + b.y) / 2f;
                    Retangulo(j, a.x - g, a.y, 2 * g, meio - a.y + g, cor);
                    Retangulo(j, Mathf.Min(a.x, b.x) - g, meio - g, Mathf.Abs(a.x - b.x) + 2 * g, 2 * g, cor);
                    Retangulo(j, b.x - g, meio - g, 2 * g, b.y - meio, cor);
                }
        TalentNodeEntry no = nos.FirstOrDefault(n => n != null && n.id == _no) ?? linhas[0][0];
        _no = no.id;
        for (int l = 0; l < linhas.Count; l++)
        {
            bool umSo = linhas[l].Length > 1 && linhas[l].All(n => !string.IsNullOrEmpty(n.grupoEscolhaId) && n.grupoEscolhaId == linhas[l][0].grupoEscolhaId);
            Escrever(j, $"Nível {linhas[l][0].nivelMinimoRaca}" + (umSo ? ": escolha um" : ""), 0, l == 0 ? 116 : 230 + l * 230, 30, _suave);
            for (int i = 0; i < linhas[l].Length; i++)
            {
                TalentNodeEntry n = linhas[l][i];
                Vector2 c = Centro(l, i);
                bool tem = Tem(n), pode = TalentosRegras.MotivoBloqueio(n, arvore, Dados) == null;
                Image casa = Casa(j, c.x - 74, c.y - 74, 148, n.icone, 104, null, () => { _no = n.id; Talentos(); }, "Talento_" + n.id, n == no);
                if (!tem && !pode) foreach (Image im in casa.GetComponentsInChildren<Image>().Where(x => x.sprite == n.icone)) im.color = new Color(.38f, .36f, .4f);
                if (tem) Ficha(casa.transform, Colorir("Aprendido", Bom), 18, 126, 24);
            }
        }

        RectTransform d = Caixa(j, 948, 104, 500, 660);
        Icone(d, no.icone, 34, 34, 128, 128);
        Paragrafo(d, no.ObterNomeCurto(), 182, 40, 300, _texto, 44);
        Paragrafo(d, Descricao(no), 34, 192, 432, _texto);
        float fx = Ficha(d, "Nível " + no.nivelMinimoRaca, 37, 386);
        Ficha(d, "Custa " + Colorir(no.custoPontos + (no.custoPontos > 1 ? " pontos" : " ponto"), Dourado), fx, 386);
        string motivo = TalentosRegras.MotivoBloqueio(no, arvore, Dados);
        if (Tem(no))
        {
            Escrever(d, "Aprendido", 250, 520, 36, Bom, TextAnchor.MiddleCenter);
            Botao(d, "Desfazer", 34, 552, 432, () => { Salvar(x => TalentosRegras.TentarReverter(no.id, arvore, x)); Talentos(); });
        }
        else
        {
            bool troca = !string.IsNullOrEmpty(no.grupoEscolhaId) && nos.Any(n => n != null && n.grupoEscolhaId == no.grupoEscolhaId && Tem(n));
            if (motivo != null || troca) Paragrafo(d, motivo ?? "Troca o talento que você já escolheu nesta linha.", 34, 454, 432, motivo != null ? Ruim : _suave, 28);
            Botao(d, "Aprender", 34, 536, 432, () => { Salvar(x => TalentosRegras.TentarDesbloquear(no.id, arvore, x)); Talentos(); }, h: 92, tamanho: 42, ligado: motivo == null);
        }
        Focar(foco);
    }

    // Três caminhos de seis, os poderes da batalha e, à direita, o que está escolhido.
    private void Caminhos(TalentTreeDatabase arvore, TalentNodeEntry[] nos)
    {
        const int Lado = 104, Entre = 118;
        TalentNodeEntry[] poderes = arvore.ObterPoderes(Dados.raca);
        int nivel = Dados.ObterNivelRaca(Dados.raca);
        Color fraca = _suave * .8f;
        fraca.a = 1f;
        bool Tem(TalentNodeEntry n) => Dados.talentos.nosDesbloqueados.Contains(n.id);
        bool Falta(TalentNodeEntry n) => n.anteriorId != "" && !Dados.talentos.nosDesbloqueados.Contains(n.anteriorId);
        string Motivo(TalentNodeEntry n) => TalentosRegras.MotivoBloqueio(n, arvore, Dados);

        RectTransform j = Janela("Talentos", 1800, 980);
        Ficha(j, "Pontos: " + Colorir(Dados.talentos.pontosDisponiveis.ToString(), Dourado), 1580, 4, 36, true);
        Ficha(j, $"{RacasDoMenu.De(Dados.raca).nome} nível {nivel}", 290, 4, 36);
        TalentNodeEntry no = nos.Concat(poderes).FirstOrDefault(n => n.id == _no) ?? nos[0];
        _no = no.id;

        void Quadro(TalentNodeEntry n, float x, float y, bool acesa)
        {
            Image casa = Casa(j, x, y, Lado, n.icone, Lado, null, () => { _no = n.id; Talentos(); }, "Talento_" + n.id);
            if (!acesa) foreach (Image im in casa.GetComponentsInChildren<Image>().Where(i => i.sprite == n.icone)) im.color = new Color(.38f, .36f, .4f);
            if (n == no) Icone(casa.transform, Desenho("selecionado_" + Raca), -13, -13, 130, 130);
        }

        foreach (var caminho in nos.GroupBy(n => n.coluna))
        {
            TalentNodeEntry[] c = caminho.OrderBy(n => n.linha).ToArray();
            int x = caminho.Key * 336;
            Caixa(j, x + 4, 92, 316, 772);
            Escrever(j, c[0].caminho, x + 22, 122, 38, Dourado);
            Escrever(j, $"{c.Count(Tem)}/{c.Length}", x + 304, 122, 30, _suave, TextAnchor.MiddleRight);
            for (int k = 0; k < c.Length; k++)
            {
                TalentNodeEntry n = c[k];
                int y = 150 + k * Entre;
                bool tem = Tem(n), pode = !tem && Motivo(n) == null;
                if (k < c.Length - 1)
                {
                    Retangulo(j, x + 66, y + 100, 16, 26, _contorno);
                    Retangulo(j, x + 70, y + 98, 8, 28, tem ? Tem(c[k + 1]) ? Dourado : _suave : _placa);
                }
                Quadro(n, x + 22, y, tem || pode);
                Paragrafo(j, n.nomeExibicao.Replace("-", "-\n"), x + 142, y + 14, 176, tem || pode ? _texto : fraca, 30);
                string estado = tem ? "Aprendida" : pode ? "Pode aprender" : nivel < n.nivelMinimoRaca ? $"Nível {n.nivelMinimoRaca}" : Falta(n) ? "Falta a anterior" : "Faltam pontos";
                Escrever(j, estado, x + 142, y + 86, 24, tem ? Bom : pode ? Dourado : fraca);
            }
        }

        Caixa(j, 1012, 92, 200, 772);
        Escrever(j, "Poderes", 1112, 122, 38, Dourado, TextAnchor.MiddleCenter);
        for (int k = 0; k < poderes.Length; k++)
        {
            int y = 154 + k * 178;
            bool aberto = nivel >= poderes[k].nivelMinimoRaca;
            Quadro(poderes[k], 1060, y, aberto);
            Escrever(j, poderes[k].nomeExibicao, 1112, y + 130, 24, aberto ? _texto : fraca, TextAnchor.MiddleCenter);
            Escrever(j, aberto ? "Na batalha" : "Nível " + poderes[k].nivelMinimoRaca, 1112, y + 154, 22, aberto ? Bom : fraca, TextAnchor.MiddleCenter);
        }

        RectTransform d = Caixa(j, 1244, 92, 440, 772);
        Icone(d, no.icone, 142, 36, 156, 156);
        Paragrafo(d, no.nomeExibicao, 20, 210, 400, _texto, 46, TextAnchor.UpperCenter);
        Paragrafo(d, no.descricaoTooltip, 34, 284, 372, _texto, 30);
        float fx = Ficha(d, "Nível " + no.nivelMinimoRaca, 34, 500);
        if (poderes.Contains(no))
        {
            Paragrafo(d, "Poder de batalha: não gasta ponto. " + (nivel >= no.nivelMinimoRaca ? "Use pelos botões da esquerda ou pelas teclas Q, W, E e R." : $"Abre sozinho no nível {no.nivelMinimoRaca}."), 34, 560, 372, _suave, 28);
            return;
        }
        Ficha(d, "Custa " + Colorir(no.custoPontos + (no.custoPontos > 1 ? " pontos" : " ponto"), Dourado), fx, 500);
        if (Tem(no))
        {
            TalentNodeEntry proxima = nos.FirstOrDefault(n => n.anteriorId == no.id && Tem(n));
            Escrever(d, "Aprendida", 220, 574, 36, Bom, TextAnchor.MiddleCenter);
            if (proxima != null) Paragrafo(d, "Desfazer também desfaz as seguintes.", 34, 600, 372, _suave, 26, TextAnchor.UpperCenter);
            Botao(d, "Desfazer", 34, 660, 372, () => { Salvar(x => TalentosRegras.TentarReverter(no.id, arvore, x)); Talentos(); }, h: 88, tamanho: 42);
            return;
        }
        string motivo = Motivo(no);
        if (motivo != null) Paragrafo(d, motivo, 34, 566, 372, Ruim, 28);
        else if (no.custoPontos > 1) Paragrafo(d, "Final do caminho: forte, e com um preço.", 34, 566, 372, Dourado, 28);
        Botao(d, "Aprender", 34, 660, 372, () => { Salvar(x => TalentosRegras.TentarDesbloquear(no.id, arvore, x)); Talentos(); }, h: 88, tamanho: 42, ligado: motivo == null);
    }

    /// <summary>O texto do banco começa repetindo o nome em negrito; aqui o nome já é o título.</summary>
    private static string Descricao(TalentNodeEntry no)
    {
        string t = no.ObterTextoTooltipCompleto(), nome = $"<b>{no.nomeExibicao}</b>";
        t = (t.StartsWith(nome) ? t.Substring(nome.Length) : t).Replace("<b>", "").Replace("</b>", "");
        return string.Join("\n", t.Split('\n').Where(l => !l.Contains("Nível mínimo da raça"))).Trim(); // o nível já está na plaquinha
    }

    // ─── Heróis ───

    private void Herois()
    {
        RectTransform j = Janela("Heróis", 1360, 860);
        IReadOnlyList<ContratoHeroi> contratos = HeroisManager.Instance != null ? HeroisManager.Instance.GetContratosAtivos() : new List<ContratoHeroi>();
        HeroiDef h = herois.entradas.First(e => e != null); // ponytail: só existe o Pirata; com mais heróis, entra uma lista para escolher qual ver
        RectTransform palco = Caixa(j, 4, 96, 520, 640);
        Animar(palco, "cria", (g, t) =>
        {
            g.Ret(0, 0, 520, 640, Cor("#5a4668"));
            for (int i = 0; i < 7; i++) g.Ret(60 - i * 10, 500 + i * 14, 400 + i * 20, 14, Cor("#6c5680"));
            g.Sombra(260, 540, 120);
            g.Criatura(SimboloDe(h.nomeExibicao), 260, 540, 4f, t, true);
        });
        Escrever(j, h.nomeExibicao, 568, 124, 64, _texto);
        float y = 168 + Paragrafo(j, h.descricao, 568, 168, 680, _texto) + 26;
        Paragrafo(j, "Contrate heróis nas tendas do mapa, entre uma fase e outra. O contrato vale por algumas fases e pode ser renovado.", 568, y, 680, _suave);
        Escrever(j, $"Contratados: {contratos.Count} de 3", 568, 530, 36, _texto);
        for (int i = 0; i < 3; i++)
        {
            ContratoHeroi c = i < contratos.Count ? contratos[i] : null;
            string simbolo = c == null ? null : SimboloDe(HeroisManager.Instance.ObterNomeExibicao(c.idHeroi));
            Casa(j, 568 + i * 218, 566, 128, simbolo == null ? null : Desenho(simbolo + "_46"), 82, simbolo == null ? (Color?)null : Cor("#5a4668"));
            if (c == null) Escrever(j, "+", 632 + i * 218, 626, 60, _suave, TextAnchor.MiddleCenter);
            else Escrever(j, c.fasesRestantes == 1 ? "falta 1 fase" : $"faltam {c.fasesRestantes} fases", 632 + i * 218, 714, 27, c.NaPenultimaFase ? Ruim : _suave, TextAnchor.MiddleCenter);
        }
        Focar(null);
    }

    // ─── Relíquias ───

    private Image CasaDeReliquia(Transform p, ReliquiaDef def, float x, float y, float lado, UnityEngine.Events.UnityAction acao, string nome, bool ligado = true)
    {
        string simbolo = def == null ? null : SimboloDaReliquia(def.idReliquia);
        return Casa(p, x, y, lado, simbolo != null ? Desenho(simbolo + "_46") : def != null ? def.icone : null, lado * .65f, def != null ? FundoReliquia : (Color?)null, acao, nome, ligado: ligado);
    }

    private void Reliquias()
    {
        string foco = EmFoco;
        ReliquiasManager m = ReliquiasManager.Instance;
        RectTransform j = Janela("Relíquias", 1560, 880);
        string[] postas = Enumerable.Range(0, 5).Select(m.GetReliquiaNoSlot).ToArray();
        string[] guardadas = m.GetReliquiasPossuidas().Where(id => !postas.Contains(id)).ToArray();
        int livre = System.Array.IndexOf(postas, null);

        Caixa(j, 4, 90, 900, 540);
        Foto(j, "Menus/reliquias", 4, 90, 900, 540);
        for (int i = 0; i < guardadas.Length; i++)
        {
            string id = guardadas[i];
            CasaDeReliquia(j, reliquias.ObterPorId(id), 40 + i % 5 * 172, 250 + i / 5 * 160, 140, () => { m.EquiparNoSlot(livre, id); Reliquias(); }, "Levar_" + id, livre >= 0);
        }
        if (guardadas.Length == 0) Escrever(j, m.GetReliquiasPossuidas().Count == 0 ? "Você ainda não achou nenhuma relíquia." : "Todas já vão com você.", 454, 330, 36, _texto, TextAnchor.MiddleCenter);

        float y = 90;
        foreach (ReliquiaDef def in reliquias.entradas.Where(e => e != null))
        {
            bool tem = m.PossuiReliquia(def.idReliquia);
            string texto = !tem ? "Você ainda não encontrou esta relíquia." : Dados.DescricaoDesbloqueada(def.idReliquia) ? def.descricao : "Vença uma fase com ela para descobrir o que faz.";
            RectTransform c = Caixa(j, 928, y, 516, 162);
            Escrever(c, tem ? def.nomeExibicao : "???", 24, 34, 36, tem ? _texto : _suave);
            Paragrafo(c, texto, 24, 62, 470, _suave, 28);
            y += 188;
        }

        Paragrafo(j, "Levar para a partida", 0, 666, 200, _texto, 36);
        for (int i = 0; i < 5; i++)
        {
            int slot = i;
            if (postas[i] == null) Casa(j, 220 + i * 140, 640, 128, null, 0, null);
            else CasaDeReliquia(j, reliquias.ObterPorId(postas[i]), 220 + i * 140, 640, 128, () => { m.DesequiparSlot(slot); Reliquias(); }, "Tirar_" + postas[i]);
        }
        Paragrafo(j, "Clique numa relíquia para levar. Clique de novo para guardar.", 940, 672, 500, _suave, 28);
        Focar(foco);
    }

    // ─── Inventário ───

    private void Inventario()
    {
        string foco = EmFoco;
        RectTransform j = Janela("Inventário", 1560, 900);
        List<ItemSlot> itens = LootManager.Instance != null ? LootManager.Instance.GetSlots() : new List<ItemSlot>();
        ItemSlot item = itens.FirstOrDefault(s => s.idItem == _item) ?? itens.FirstOrDefault();
        _item = item?.idItem;
        for (int i = 0; i < 35; i++) // ponytail: 35 tipos de item cabem aqui; hoje o jogo tem 1
        {
            float x = i % 7 * 136, y = 104 + i / 7 * 136;
            if (i >= itens.Count) { Casa(j, x, y, 128, null, 0, null); continue; }
            ItemSlot s = itens[i];
            Image c = Casa(j, x, y, 128, LootManager.Instance.GetSpriteParaItem(s.idItem), 82, FundoReliquia, () => { _item = s.idItem; _confirma = null; Inventario(); }, "Item_" + s.idItem, s == item);
            if (s.quantidade > 1) Escrever(c.transform, "x" + s.quantidade, 112, 104, 28, _texto, TextAnchor.MiddleRight);
        }
        RectTransform d = Caixa(j, 984, 104, 460, 672);
        if (item == null)
        {
            Paragrafo(d, "Nenhum item ainda. Os chefes deixam itens cair quando morrem.", 34, 40, 392, _suave);
            Focar(null);
            return;
        }
        Icone(d, LootManager.Instance.GetSpriteParaItem(item.idItem), 130, 34, 200, 200);
        float alto = 262 + Paragrafo(d, item.idItem, 34, 262, 392, _texto, 44) + 14;
        Escrever(d, "Quantidade: " + item.quantidade, 34, Mathf.RoundToInt(alto) + 16, 30, _suave);
        TalentTreeDatabase arvore = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry usa = arvore == null ? null : (arvore.ObterNos(Dados.raca) ?? new TalentNodeEntry[0]).FirstOrDefault(n => n.requisitosItemIds != null && n.requisitosItemIds.Contains(item.idItem));
        if (usa != null) Paragrafo(d, $"Usado para aprender o talento {usa.nomeExibicao}.", 34, alto + 50, 392, _texto);
        bool certeza = _confirma == item.idItem;
        if (certeza) Escrever(d, "Joga 1 fora. Não dá para desfazer.", 230, 546, 28, Ruim, TextAnchor.MiddleCenter);
        Botao(d, certeza ? "Jogar fora mesmo" : "Jogar fora", 34, 570, 392, () =>
        {
            _confirma = certeza ? null : item.idItem;
            if (certeza) LootManager.Instance.RemoverItem(item.idItem, 1);
            Inventario();
        });
        Focar(foco);
    }

    // ─── Bestiário ───

    private void Bestiario()
    {
        string foco = EmFoco;
        BestiarioDatabase db = BestiarioCatalogoUtil.CarregarOuNull(null);
        Dados.NormalizarBestiario();
        RectTransform j = Janela("Bestiário", 1560, 900);
        float x = Aba(j, "Criaturas", 330, 0, _abaBestiario == 0, () => { _abaBestiario = 0; Bestiario(); });
        Aba(j, "Runas", x, 0, _abaBestiario == 1, () => { _abaBestiario = 1; Bestiario(); });
        Ficha(j, "Runas guardadas: " + Colorir(Dados.bestiario.runasGuardadas.Count.ToString(), Dourado), 1330, 4, 36, true);
        if (_abaBestiario == 0) Criaturas(j, db); else Runas(j, db);
        Focar(foco);
    }

    private void Criaturas(RectTransform j, BestiarioDatabase db)
    {
        BestiarioCriaturaDef[] todas = db.ObterCriaturasParaBestiarioDoJogador(Dados.raca).Where(c => Bichos.ContainsKey(c.id)).ToArray();
        BestiarioCriaturaDef atual = todas.FirstOrDefault(c => c.id == _bicho) ?? todas.OrderByDescending(c => BestiarioRegras.ObterMortes(Dados, c.id)).First();
        _bicho = atual.id;
        // Uma aba por lugar: as de cada mundo e as tropas das outras raças.
        string[] lugares = { "Raças", "Natural", "Gelo", "Magma", "Deserto", "Sombria" };
        int Lugar(BestiarioCriaturaDef c) => 1 + ComposicaoDaOnda.Mundos.Keys.ToList().FindIndex(m => ComposicaoDaOnda.Moradores(m).Contains(Bichos[c.id].criatura));
        float ax = 0;
        for (int l = 0; l < lugares.Length; l++)
        {
            BestiarioCriaturaDef primeira = todas.FirstOrDefault(c => Lugar(c) == l);
            if (primeira != null) ax = Aba(j, lugares[l], l == 3 ? 0 : ax, l < 3 ? 104 : 178, Lugar(atual) == l, () => { (_bicho, _confirma) = (primeira.id, null); Bestiario(); });
        }
        todas = todas.Where(c => Lugar(c) == Lugar(atual)).ToArray();
        // Com os 12 chefes são 22 no mesmo quadro: quadrinhos menores.
        (int colunas, int passo, int lado, int desenho, int numero) = todas.Length > 15 ? (6, 135, 126, 69, 24) : (5, 162, 150, 82, 28);
        for (int i = 0; i < todas.Length; i++)
        {
            BestiarioCriaturaDef c = todas[i];
            int m = BestiarioRegras.ObterMortes(Dados, c.id);
            string simbolo = RacasDoMenu.Simbolo(Bichos[c.id].criatura);
            Image casa = Casa(j, i % colunas * passo, 262 + i / colunas * (passo - 2), lado, Desenho(simbolo + "_46"), desenho, m > 0 ? CorDoFundo(simbolo) : Color.Lerp(_placa, _suave, .3f), () => { (_bicho, _confirma) = (c.id, null); Bestiario(); }, "Bicho_" + c.id, c == atual);
            if (m > 0) Escrever(casa.transform, m.ToString(), lado - 20, lado - 28, numero, _texto, TextAnchor.MiddleRight);
            else casa.GetComponentsInChildren<Image>().First(im => im.name == "Icone").color = new Color(0f, 0f, 0f, .6f); // só a silhueta
        }

        int mortes = BestiarioRegras.ObterMortes(Dados, atual.id), estagio = BestiarioRegras.ObterEstagiosCompletos(atual, mortes), meta = atual.marcosMortes.Last();
        string bicho = Bichos[atual.id].criatura;
        RectTransform d = Caixa(j, 864, 112, 580, 672), palco = Area(d, 0, 0, 580, 310);
        palco.gameObject.AddComponent<RectMask2D>();
        float escala = Folha.Abrir("cria").Achar(bicho + "_0", out _, out Vector2 pe) ? EscalaNoQuadro(pe.y) : 3f;
        Animar(palco, "cria", (g, t) =>
        {
            g.Ret(0, 0, 580, 310, Cor("#2f4a34"));
            g.Ret(0, 206, 580, 104, Cor("#3c5e3c"));
            for (int i = 0; i < 26; i++) g.Ret(i * 83 % 580, 212 + i * 47 % 90, 10, 4, Cor("#4c7444"));
            g.Sombra(290, 268, 84);
            g.Criatura(bicho, 290, 268, escala, t, mortes > 0, mortes > 0 ? Color.white : Color.black);
        });
        Escrever(d, mortes > 0 ? atual.nomeExibicao : "Desconhecida", 28, 340, 44, _texto);
        if (mortes == 0) { Paragrafo(d, "Derrote uma para descobrir quem é.", 28, 376, 520, _suave); return; }

        Encher(Barra(d, 30, 378, 520, 18, Verde), 520f, (float)mortes / meta);
        foreach (int marco in atual.marcosMortes.Take(atual.marcosMortes.Length - 1)) Retangulo(d, 30 + 520f * marco / meta - 2, 375, 4, 24, Dourado);
        Escrever(d, $"{mortes} {(mortes == 1 ? "derrota" : "derrotas")}, estágio {estagio} de {atual.QuantidadeEstagios}", 28, 420, 27, _suave);
        var a = Bichos[atual.id].armadura();
        float fx = 31, fy = 446;
        foreach ((string dano, float v) in new[] { ("Físico", a.Item1), ("Fogo", a.Item2), ("Veneno", a.Item3), ("Magia", a.Item4) })
        {
            if (v == 0f) continue;
            fx = Ficha(d, $"{dano}: " + (v >= 1f ? Colorir("imune", Ruim) : v > 0f ? Colorir($"resiste {v * 100:0}%", Ruim) : Colorir($"leva +{-v * 100:0}%", Bom)), fx, fy, 25);
        }

        List<string> postas = BestiarioRegras.RunasNaCriatura(Dados.bestiario, atual.id);
        int custo = BestiarioRegras.CalcularCustoOuroRemocaoRuna(Dados), rx = 28;
        string aviso = null;
        BestiarioRunaDef[] runas = db.ObterRunasOrdenadas();
        foreach (BestiarioRunaDef r in runas)
        {
            bool aqui = postas.Contains(r.id);
            bool pode = aqui ? BestiarioRegras.PodeRemoverRunaComOuro(atual.id, r.id, db, Dados, out string motivo) : BestiarioRegras.PodeEquiparRuna(atual.id, r.id, db, Dados, out motivo);
            if (aqui && pode && _confirma == r.id) aviso = $"Clique de novo para tirar {r.nomeExibicao} por {custo} de ouro.";
            Image casa = Casa(d, rx, 536, 104, r.icone, 68, null, () =>
            {
                if (!aqui) Salvar(s => BestiarioRegras.TentarEquiparRuna(atual.id, r.id, db, s));
                else if (_confirma == r.id) { Salvar(s => BestiarioRegras.TentarRemoverRunaComOuro(atual.id, r.id, db, s)); _confirma = null; }
                else _confirma = r.id;
                Bestiario();
            }, "Runa_" + r.id, aqui, pode);
            int guardadas = Dados.bestiario.runasGuardadas.Count(g => g == r.id);
            if (guardadas > 0) Escrever(casa.transform, "x" + guardadas, 92, 88, 26, _texto, TextAnchor.MiddleRight);
            if (!pode && !aqui) casa.GetComponentsInChildren<Image>().First(im => im.name == "Icone").color = new Color(.38f, .36f, .4f);
            rx += 112;
        }
        int espacos = BestiarioRegras.Espacos(atual, Dados);
        aviso ??= espacos == 0 ? $"O primeiro espaço para runa abre com {atual.marcosMortes[0]} derrotas."
            : postas.Count < espacos ? $"Runas: {postas.Count} de {espacos}. " + (runas.Any(r => BestiarioRegras.PodeEquiparRuna(atual.id, r.id, db, Dados, out _)) ? "Escolha uma." : "Derrote chefes para achar outra.")
            : $"Runas: {postas.Count} de {espacos}. Tirar uma custa {custo} de ouro.";
        Paragrafo(d, aviso, rx + 6, 540, 560 - rx - 6, _suave, 26);
    }

    /// <summary>A maior escala em que a criatura cabe inteira no quadro do bestiário, que tem 268 acima do chão.</summary>
    public static float EscalaNoQuadro(float altura) => new[] { 3f, 2f, 1.5f }.FirstOrDefault(e => altura * e <= 268f) is float f && f > 0f ? f : 1f;

    private void Runas(RectTransform j, BestiarioDatabase db)
    {
        float y = 112;
        foreach (BestiarioRunaDef r in db.ObterRunasOrdenadas())
        {
            RectTransform c = Caixa(j, 4, y, 1440, 194);
            Icone(c, r.icone, 30, 22, 150, 150);
            Escrever(c, r.nomeExibicao, 214, 50, 44, _texto);
            Paragrafo(c, r.descricaoCatalogo, 214, 82, 640, _suave);
            int guardadas = Dados.bestiario.runasGuardadas.Count(g => g == r.id);
            string[] onde = Dados.bestiario.runasEquipadas.Where(e => e.runaId == r.id).Select(e => db.ObterCriatura(e.criaturaId)?.nomeExibicao).ToArray();
            Escrever(c, "Guardadas: " + guardadas, 900, 50, 34, guardadas > 0 ? Bom : _suave);
            Paragrafo(c, onde.Length > 0 ? "Em uso: " + string.Join(", ", onde) : guardadas > 0 ? "Coloque numa criatura na aba Criaturas." : "Ainda não caiu de nenhum chefe.", 900, 82, 510, _suave, 28);
            y += 220;
        }
        Paragrafo(j, $"Runas caem dos chefes: {RecompensaDoChefe.RunaNaPrimeira * 100:0}% de chance na primeira vitória sobre cada um e {RecompensaDoChefe.RunaDepois * 100:0}% nas seguintes.", 6, y - 4, 1430, _texto, 28);
    }

    // ─── Estatísticas ───

    private void Estatisticas()
    {
        string foco = EmFoco;
        DadosEstatisticas e = Dados.estatisticas;
        EstatisticasGlobais g = e.globais;
        string N(long v) => v.ToString("#,0", System.Globalization.CultureInfo.GetCultureInfo("pt-BR")).Replace(",", ".");
        string T(float s) => DadosSlotSave.FormatarTempoJogo(s);
        string Pct(float v) => Mathf.RoundToInt(v) + "%";
        (string aba, (string nome, string valor)[] itens)[] abas =
        {
            ("Geral", new[] { ("Partidas", N(g.totalPartidas)), ("Vitórias", N(g.totalVitorias)), ("Derrotas", N(g.totalDerrotas)), ("Aproveitamento", Pct(e.WinRate)), ("Melhor sequência", N(g.melhorSequenciaVitorias)), ("Tempo total", T(g.tempoTotalPartidas)) }),
            ("Combate", new[] { ("Monstros mortos", N(g.totalMonstrosMortos)), ("Goblins mortos", N(g.goblinsMortos)), ("Humanos mortos", N(g.humanosMortos)), ("Elfos mortos", N(g.elfosMortos)), ("Anões mortos", N(g.anoesMortos)), ("Ondas vencidas", N(g.wavesCompletadas)) }),
            ("Recursos", new[] { ("Ouro ganho", N(g.totalOuroAcumuladoLifetime)), ("Ouro gasto", N(g.totalOuroGasto)), ("Maior ouro de uma vez", N(g.maiorOuroSimultaneo)), ("Exp ganha", N(g.totalXPGanho)), ("Torres construídas", N(g.torresConstruidas)), ("Torres destruídas", N(g.torresDestruidas)) })
        };
        RectTransform j = Janela("Estatísticas", 1400, 760);
        float x = 400;
        for (int i = 0; i < abas.Length; i++) { int k = i; x = Aba(j, abas[i].aba, x, 0, i == _abaEstatisticas, () => { _abaEstatisticas = k; Estatisticas(); }); }
        for (int i = 0; i < 6; i++)
        {
            RectTransform c = Caixa(j, 4 + i % 3 * 433, 124 + i / 3 * 266, 414, 240);
            Escrever(c, abas[_abaEstatisticas].itens[i].valor, 207, 98, 84, Dourado, TextAnchor.MiddleCenter);
            Escrever(c, abas[_abaEstatisticas].itens[i].nome, 207, 174, 36, _suave, TextAnchor.MiddleCenter);
        }
        Focar(foco);
    }
}
