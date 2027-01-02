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
        Caminhos(arvore, nos);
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
                Paragrafo(j, n.nomeExibicao.Length > 11 ? n.nomeExibicao.Replace("-", "-\n") : n.nomeExibicao, x + 142, y + 14, 176, tem || pode ? _texto : fraca, 30);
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

    // ─── Mercenários ───

    private string _itemDoHeroi;
    private int _paginaDaMochila, _viradoPara = DeFrente;
    private const int DeFrente = 7, PorPagina = 8;

    private static Sprite IconeDoItem(string id) => Resources.LoadAll<Sprite>("Herois/itens").FirstOrDefault(s => s.name == id);

    private void Mercenarios()
    {
        string foco = EmFoco;
        RectTransform j = Janela("Mercenários", 1560, 880);
        IReadOnlyList<ContratoHeroi> contratos = HeroisManager.Instance != null ? HeroisManager.Instance.GetContratosAtivos() : new List<ContratoHeroi>();
        HeroiDef h = herois.entradas.First(e => e != null); // ponytail: só existe o Pirata; com mais mercenários, entra uma aba para cada um
        ContratoHeroi contrato = contratos.FirstOrDefault(c => c.idHeroi == h.idHeroi);
        FichaDoMercenario ficha = ItensDeHeroi.Fichas[h.idHeroi];
        List<ItemGuardado> meus = Dados.itensDeHeroi ??= new List<ItemGuardado>();
        string[] set = ItensDeHeroi.Set(Dados, h.idHeroi);
        Ficha(j, "Contratados: " + Colorir($"{contratos.Count} de 3", Dourado), 1330, 4, 36, true);

        // ── Ele, com tudo o que está usando ──
        const float W = 400f, H = 540f, Meio = 218f; // um pouco à direita: a arma vai para a esquerda
        RectTransform palco = Caixa(j, 4, 90, W, H);
        palco.gameObject.AddComponent<RectMask2D>();
        DadosAnimacaoCriatura visual = VisualDoHeroi.Montar(h.nomeExibicao, set);
        Animar(palco, "cria", (g, _) =>
        {
            g.Ret(0, 0, W, H, Cor("#5a4668"));
            for (int i = 0; i < 7; i++) g.Ret(50 - i * 10, 420 + i * 14, W - 100 + i * 20, 14, Cor("#6c5680"));
            g.Sombra(Meio, 466, 120);
        }, W, H);
        Image boneco = Icone(palco, visual.quadros[0], 0, 0, 10, 10);
        boneco.StartCoroutine(Mexer(boneco, visual, Meio, 466f, _viradoPara));
        Escrever(j, h.nomeExibicao, 4, 662, 48, _texto);
        Botao(j, "Girar", 244, 640, 160, () => { _viradoPara = (_viradoPara + 1) % DirecaoIsometrica.Total; Mercenarios(); }, h: 60f, tamanho: 30);
        Escrever(j, "Veste " + string.Join(" e ", ficha.veste.Select(v => v.ToString().ToLowerInvariant())) + ".", 6, 716, 28, _suave);
        Escrever(j, contrato == null ? "Contrate nas tendas do mapa." : contrato.fasesRestantes == 1 ? "Falta 1 fase de contrato." : $"Faltam {contrato.fasesRestantes} fases de contrato.", 6, 750, 28, contrato == null || contrato.NaPenultimaFase ? Ruim : _suave);

        // ── Os seis lugares ──
        Vector2[] onde = { new(572, 90), new(572, 244), new(572, 398), new(572, 552), new(422, 244), new(722, 244) };
        for (int i = 0; i < set.Length; i++)
        {
            string id = set[i], lugar = ItensDeHeroi.Nome((LugarDoItem)i);
            if (id != null) Casa(j, onde[i].x, onde[i].y, 146, IconeDoItem(id), 104, FundoReliquia, () => { _itemDoHeroi = id; Mercenarios(); }, "Leva_" + lugar, id == _itemDoHeroi);
            else
            {
                Casa(j, onde[i].x, onde[i].y, 146, null, 104, FundoReliquia);
                Escrever(j, i == (int)LugarDoItem.Escudo && ItensDeHeroi.ArmaDeDuasMaos(set) ? "Duas mãos" : lugar, (int)onde[i].x + 73, (int)onde[i].y + 71, 26, _suave, TextAnchor.MiddleCenter);
            }
        }

        // ── Status: de um lado o que ele faz, do outro o que ele aguenta ──
        ItemDeHeroi prova = _itemDoHeroi != null && meus.Any(i => i.id == _itemDoHeroi) && !set.Contains(_itemDoHeroi) && ItensDeHeroi.PodeUsar(h.idHeroi, _itemDoHeroi) ? ItensDeHeroi.Do(_itemDoHeroi) : null;
        string[] novo = prova != null ? ItensDeHeroi.Com(set, prova.id) : set;
        var basico = h.prefab.GetComponent<UnidadeController>();
        var antes = StatusDoMercenario.De(basico, h.idHeroi, prova != null ? set : new string[0]);
        var depois = StatusDoMercenario.De(basico, h.idHeroi, novo);
        for (int i = 0; i < depois.Length; i++)
        {
            int x = i < 5 ? 495 : 795, y = 410 + i % 5 * 61;
            bool igual = Mathf.Approximately(antes[i].valor, depois[i].valor);
            Escrever(j, depois[i].nome, x, y, 25, _suave, TextAnchor.MiddleCenter);
            Escrever(j, igual ? depois[i].texto : Colorir(antes[i].texto + " > ", _suave) + Colorir(depois[i].texto, depois[i].valor > antes[i].valor ? Bom : Ruim), x, y + 27, 32, _texto, TextAnchor.MiddleCenter).name = "Status_" + depois[i].nome;
        }
        if (prova != null || set.Any(id => id != null)) Escrever(j, prova != null ? "Agora > com " + prova.nome : "Sem nada > com o set", 645, 722, 26, _suave, TextAnchor.MiddleCenter);

        // ── Maestrias ──
        Escrever(j, "Maestrias", 900, 96, 34, _suave);
        int m = 0;
        foreach (KeyValuePair<Maestria, int> par in ficha.maestrias)
        {
            int x = 900 + m % 2 * 290, y = 136 + m++ / 2 * 40;
            Escrever(j, ItensDeHeroi.Nome(par.Key), x, y, 26, _texto);
            for (int k = 0; k < 10; k++) Retangulo(j, x + 132 + k * 12, y - 8, 9, 18, k < par.Value ? Dourado : _fundoBarra);
            Escrever(j, par.Value.ToString(), x + 272, y, 26, par.Value > 0 ? Dourado : Ruim, TextAnchor.MiddleRight);
        }

        // ── Mochila: o que ninguém está usando ──
        Escrever(j, "Mochila", 900, 268, 34, _suave);
        string[] mochila = meus.Where(i => i.heroi == "").Select(i => i.id).ToArray();
        int paginas = Mathf.Max(1, (mochila.Length + PorPagina - 1) / PorPagina);
        _paginaDaMochila %= paginas;
        if (paginas > 1) Botao(j, $"Página {_paginaDaMochila + 1} de {paginas}", 1230, 244, 226, () => { _paginaDaMochila++; Mercenarios(); }, h: 50f, tamanho: 26);
        for (int i = 0; i < PorPagina; i++)
        {
            float x = 896 + i % 4 * 142, y = 300 + i / 4 * 142;
            string id = _paginaDaMochila * PorPagina + i < mochila.Length ? mochila[_paginaDaMochila * PorPagina + i] : null;
            if (id == null) Casa(j, x, y, 140, null, 104, FundoReliquia);
            else Casa(j, x, y, 140, IconeDoItem(id), 104, ItensDeHeroi.PodeUsar(h.idHeroi, id) ? FundoReliquia : Cor("#782c2c"), () => { _itemDoHeroi = id; Mercenarios(); }, "Item_" + id, id == _itemDoHeroi);
        }

        // ── O item escolhido ──
        if (meus.All(i => i.id != _itemDoHeroi)) Paragrafo(j, meus.Count == 0 ? "Os itens caem dos chefes: cada um tem a sua peça, com 20% de chance. Se o contrato acabar, eles voltam para a mochila." : "Escolha um item para ver o que ele faz.", 900, 606, 560, _suave, 28);
        else
        {
            ItemDeHeroi item = ItensDeHeroi.Do(_itemDoHeroi);
            bool usando = set[(int)item.lugar] == item.id, pode = ItensDeHeroi.PodeUsar(h.idHeroi, item.id);
            Escrever(j, item.nome, 900, 612, 38, _texto);
            float y = 634 + Paragrafo(j, item.Texto, 900, 634, 560, _texto, 27) + 4;
            Paragrafo(j, ItensDeHeroi.Exigencia(item), 900, y, 560, pode ? _suave : Ruim, 25);
            if (usando) Botao(j, "Tirar", 900, 714, 560, () => { Salvar(s => ItensDeHeroi.Guardar(s, h.idHeroi, item.lugar)); Mercenarios(); }, h: 64f);
            else if (!pode) Escrever(j, $"O {h.nomeExibicao} não consegue usar isto.", 900, 746, 32, Ruim);
            else Botao(j, contrato == null ? "Contrate para usar" : "Usar", 900, 714, 560, () => { Salvar(s => ItensDeHeroi.Equipar(s, item.id, h.idHeroi)); Mercenarios(); }, h: 64f, ligado: contrato != null);
        }
        Focar(foco);
    }

    // ─── Relíquias ───

    private string _reliquia, _estante = "";

    private Image CasaDeReliquia(Transform p, ReliquiaDef def, float x, float y, float lado, UnityEngine.Events.UnityAction acao, string nome, bool tem = true) =>
        Casa(p, x, y, lado, DesenhoDaReliquia(def, tem), lado >= 140 ? 104 : 80, FundoReliquia, acao, nome);

    private static Sprite DesenhoDaReliquia(ReliquiaDef def, bool tem) => !tem ? def.iconeApagado : SimboloDaReliquia(def.idReliquia) is string s ? Desenho(s + "_46") : def.icone;

    /// <summary>Parado a maior parte do tempo; de vez em quando, um golpe. Para sozinho quando a janela se refaz.</summary>
    private static System.Collections.IEnumerator Mexer(Image boneco, DadosAnimacaoCriatura visual, float x, float chao, int direcao)
    {
        for (; ; )
        {
            float u = Time.unscaledTime % 4f, golpe = visual.Obter(AcaoCriatura.Atacar).Duracao;
            Sprite q = u > 4f - golpe ? visual.Quadro(AcaoCriatura.Atacar, direcao, u - 4f + golpe) : visual.Quadro(AcaoCriatura.Parado, direcao, Time.unscaledTime);
            boneco.sprite = q;
            boneco.rectTransform.sizeDelta = q.rect.size * 3f;
            boneco.rectTransform.anchoredPosition = new Vector2(x - q.pivot.x * 3f, -chao + (q.rect.height - q.pivot.y) * 3f);
            yield return null;
        }
    }

    /// <summary>De onde esta relíquia vem, para quem ainda não a tem.</summary>
    private static string Origem(ReliquiaDef def)
    {
        if (def.chefe == "") return def.guardada ? "Vai ser vendida nas tendas quando os mercenários chegarem." : "Vendida nas tendas do caminho.";
        bool existe = BestiarioCatalogoUtil.CarregarOuNull(null).ObterCriatura(def.chefe) != null;
        return $"Cai de um chefe do mundo {def.mundo}: {def.nomeDoChefe}." + (existe ? "" : " Ele ainda não chegou ao jogo.");
    }

    private void Reliquias()
    {
        string foco = EmFoco;
        ReliquiasManager m = ReliquiasManager.Instance;
        RectTransform j = Janela("Relíquias", 1560, 880);
        string[] postas = Enumerable.Range(0, 5).Select(m.GetReliquiaNoSlot).ToArray();
        int livre = System.Array.IndexOf(postas, null);
        ReliquiaDef[] todas = reliquias.entradas.Where(e => e != null).ToArray();

        float ax = 330;
        foreach (string mundo in todas.Select(r => r.mundo).Distinct())
            ax = Aba(j, mundo == "" ? "Tendas" : mundo, ax, 0, _estante == mundo, () => { (_estante, _reliquia) = (mundo, null); Reliquias(); });

        // A parede do fundo da sala, de perto: cada relíquia em um nicho.
        Caixa(j, 4, 90, 900, 540);
        Foto(j, "Menus/reliquias", 4, 90, 900, 540, new Rect(300f / 900f, 1f - 350f / 540f, 300f / 900f, 180f / 540f));
        ReliquiaDef[] daqui = todas.Where(r => r.mundo == _estante).ToArray();
        ReliquiaDef atual = daqui.FirstOrDefault(r => r.idReliquia == _reliquia) ?? daqui.FirstOrDefault(r => m.PossuiReliquia(r.idReliquia)) ?? daqui[0];
        for (int i = 0; i < daqui.Length; i++)
        {
            ReliquiaDef def = daqui[i];
            Sprite s = DesenhoDaReliquia(def, m.PossuiReliquia(def.idReliquia));
            Vector2 t = s.rect.size * 2f;
            Image nicho = Icone(j, s, 134 + i % 6 * 129 - t.x / 2f, (i < 6 ? 232 : 368) - t.y / 2f, t.x, t.y);
            if (def == atual) Icone(nicho.transform, Desenho("selecionado_" + Raca), t.x / 2f - 62, t.y / 2f - 62, 124, 124);
            if (postas.Contains(def.idReliquia)) Escrever(nicho.transform, "levando", (int)t.x / 2, (int)t.y / 2 + 66, 26, Dourado, TextAnchor.MiddleCenter); // na tábua, embaixo do item
            Ligar(nicho, "Reliquia_" + def.idReliquia, () => { _reliquia = def.idReliquia; Reliquias(); }, true);
        }

        bool tem = m.PossuiReliquia(atual.idReliquia), levando = postas.Contains(atual.idReliquia);
        RectTransform c = Caixa(j, 928, 90, 516, 540);
        CasaDeReliquia(c, atual, 188, 24, 140, null, "Casa", tem);
        Escrever(c, tem ? atual.nomeExibicao : "???", 258, 196, 40, tem ? _texto : _suave, TextAnchor.MiddleCenter);
        string texto = !tem ? "Você ainda não encontrou esta relíquia." : Dados.DescricaoDesbloqueada(atual.idReliquia) ? atual.descricao : "Vença uma fase com ela para descobrir o que faz.";
        float alto = 232 + Paragrafo(c, texto, 28, 232, 460, _texto) + 16;
        Paragrafo(c, Origem(atual), 28, alto, 460, _suave, 28);
        if (levando) Botao(c, "Guardar", 28, 440, 460, () => { m.DesequiparSlot(System.Array.IndexOf(postas, atual.idReliquia)); Reliquias(); });
        else if (tem) Botao(c, livre >= 0 ? "Levar para a partida" : "Já leva cinco", 28, 440, 460, () => { m.EquiparNoSlot(livre, atual.idReliquia); Reliquias(); }, ligado: livre >= 0);

        Paragrafo(j, "Vão com você na partida", 0, 666, 200, _texto, 36);
        for (int i = 0; i < 5; i++)
        {
            ReliquiaDef def = postas[i] == null ? null : reliquias.ObterPorId(postas[i]);
            if (def == null) Casa(j, 220 + i * 140, 640, 128, null, 0, null);
            else CasaDeReliquia(j, def, 220 + i * 140, 640, 128, () => { (_estante, _reliquia) = (def.mundo, def.idReliquia); Reliquias(); }, "Posta_" + def.idReliquia);
        }
        Paragrafo(j, "As apagadas você ainda não achou. Clique para ver de onde vêm.", 940, 640, 500, _suave, 28);
        Ficha(j, "Encontradas: " + Colorir($"{todas.Count(r => m.PossuiReliquia(r.idReliquia))} de {todas.Length}", Dourado), 940, 712, 36);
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
        int custo = BestiarioRegras.CalcularCustoOuroRemocaoRuna(Dados), n = 0;
        string aviso = null;
        BestiarioRunaDef[] runas = db.ObterRunasOrdenadas();
        foreach (BestiarioRunaDef r in runas)
        {
            bool aqui = postas.Contains(r.id);
            bool pode = aqui ? BestiarioRegras.PodeRemoverRunaComOuro(atual.id, r.id, db, Dados, out string motivo) : BestiarioRegras.PodeEquiparRuna(atual.id, r.id, db, Dados, out motivo);
            if (pode && _confirma == r.id) aviso = aqui ? $"Clique de novo para tirar {r.nomeExibicao} por {custo} de ouro." : $"{r.nomeExibicao}: {r.descricaoCatalogo} Clique de novo para colocar.";
            Image casa = Casa(d, 28 + n % 9 * 59, 492 + n / 9 * 59, 57, r.icone, 52, null, () =>
            {
                if (_confirma != r.id) _confirma = r.id; // o primeiro clique só explica
                else
                {
                    Salvar(s => _ = aqui ? BestiarioRegras.TentarRemoverRunaComOuro(atual.id, r.id, db, s) : BestiarioRegras.TentarEquiparRuna(atual.id, r.id, db, s));
                    _confirma = null;
                }
                Bestiario();
            }, "Runa_" + r.id, aqui, pode);
            int guardadas = Dados.bestiario.runasGuardadas.Count(g => g == r.id);
            if (guardadas > 0) Escrever(casa.transform, "x" + guardadas, 56, 46, 24, _texto, TextAnchor.MiddleRight);
            if (!pode && !aqui) Apagar(casa);
            n++;
        }
        int espacos = BestiarioRegras.Espacos(atual, Dados);
        aviso ??= espacos == 0 ? $"O primeiro espaço para runa abre com {atual.marcosMortes[0]} derrotas."
            : postas.Count < espacos ? $"Runas: {postas.Count} de {espacos}. " + (runas.Any(r => BestiarioRegras.PodeEquiparRuna(atual.id, r.id, db, Dados, out _)) ? "Escolha uma." : "Derrote chefes para achar outra.")
            : $"Runas: {postas.Count} de {espacos}. Tirar uma custa {custo} de ouro.";
        Paragrafo(d, aviso, 28, 612, 528, _suave, 26);
    }

    /// <summary>A maior escala em que a criatura cabe inteira no quadro do bestiário, que tem 268 acima do chão.</summary>
    public static float EscalaNoQuadro(float altura) => new[] { 3f, 2f, 1.5f }.FirstOrDefault(e => altura * e <= 268f) is float f && f > 0f ? f : 1f;

    private string _runa;

    private void Runas(RectTransform j, BestiarioDatabase db)
    {
        BestiarioRunaDef[] todas = db.ObterRunasOrdenadas();
        int Guardadas(BestiarioRunaDef r) => Dados.bestiario.runasGuardadas.Count(g => g == r.id);
        string[] Onde(BestiarioRunaDef r) => Dados.bestiario.runasEquipadas.Where(e => e.runaId == r.id).Select(e => db.ObterCriatura(e.criaturaId)?.nomeExibicao).ToArray();
        BestiarioRunaDef atual = todas.FirstOrDefault(r => r.id == _runa) ?? todas.FirstOrDefault(r => Guardadas(r) > 0) ?? todas[0];
        for (int i = 0; i < todas.Length; i++)
        {
            BestiarioRunaDef r = todas[i];
            Image casa = Casa(j, 4 + i % 6 * 148, 112 + i / 6 * 160, 140, r.icone, 104, null, () => { _runa = r.id; Bestiario(); }, "VerRuna_" + r.id, r == atual);
            if (Guardadas(r) > 0) Escrever(casa.transform, "x" + Guardadas(r), 126, 118, 28, _texto, TextAnchor.MiddleRight);
            else if (Onde(r).Length == 0) Apagar(casa);
        }
        Paragrafo(j, $"Runas caem dos chefes: {RecompensaDoChefe.RunaNaPrimeira * 100:0}% de chance na primeira vitória sobre cada um e {RecompensaDoChefe.RunaDepois * 100:0}% nas seguintes.", 6, 610, 870, _texto, 28);

        RectTransform c = Caixa(j, 916, 112, 528, 600);
        Icone(c, atual.icone, 212, 34, 104, 104);
        Escrever(c, atual.nomeExibicao, 264, 178, 44, _texto, TextAnchor.MiddleCenter);
        float y = 214 + Paragrafo(c, atual.descricaoCatalogo, 28, 214, 472, _texto) + 24;
        int guardadas = Guardadas(atual);
        string[] onde = Onde(atual);
        Escrever(c, "Guardadas: " + guardadas, 28, Mathf.RoundToInt(y) + 16, 34, guardadas > 0 ? Bom : _suave);
        Paragrafo(c, onde.Length > 0 ? "Em uso: " + string.Join(", ", onde) : guardadas > 0 ? "Coloque numa criatura na aba Criaturas." : "Ainda não caiu de nenhum chefe.", 28, y + 44, 472, _suave, 28);
    }

    private static void Apagar(Image casa) => casa.GetComponentsInChildren<Image>().First(im => im.name == "Icone").color = new Color(.38f, .36f, .4f);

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
