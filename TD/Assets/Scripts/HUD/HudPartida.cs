using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// HUD da batalha em pixel art, com a moldura da raça do jogador.
/// As molduras vêm prontas de Resources/Hud (1920x1080); aqui entram só símbolos, números, barras e cliques.
/// </summary>
public partial class HudPartida : TelaPixel
{
    public const int OrdemNaTela = -1; // abaixo do inventário e do fim de jogo
    private const int MaxInimigosNaTela = 4;
    private static readonly int[] XObra = { 614, 702, 790, 907, 995, 1083, 1171, 1288 };

    private class Slot
    {
        public int custo, madeira;
        public System.Action acao;
        public Text preco, precoMadeira;
        public GameObject destaque;
    }

    [SerializeField] private ReliquiaDatabase reliquias;

    private readonly Slot[] _slots = new Slot[8];
    private readonly List<GameObject> _inimigos = new List<GameObject>();
    private RectTransform _barraVida, _barraNivel, _grupoOnda;
    private Text _vida, _nivel, _ouro, _madeira, _onda, _aviso;
    private Button _botaoOnda;
    private GameObject _pausa;
    private WaveManager _ondas;
    private CasteloController _castelo;
    private int _ouroMostrado = -1, _vidaMostrada = -1;
    private bool _colocava;

    private void Start()
    {
        TipoRaca raca = PerfilJogadorAtivo.TemPerfilAtivo ? PerfilJogadorAtivo.Raca : TipoRaca.Goblin;
        VestirRaca(raca);
        _ondas = FindFirstObjectByType<WaveManager>();
        _castelo = FindFirstObjectByType<CasteloController>();

        MontarTopo();
        MontarObra(raca);
        MontarHerois();
        MontarReliquias();
        MontarMenuTorre();
        MontarMenuTropa();
        MontarMenuMineiro();
        MontarPoderes(raca);
        MontarPausa();
        MontarAvisos();

        RunExpPartida.OnExpTemporariaAlterada += MostrarNivel;
        WaveManager.OnProximaWaveDefinida += AoDefinirOnda;
        PauseManager.OnPauseAlterado += _pausa.SetActive;
        UnidadeController.OnUnidadeMorreu += AoCairChefe;
        MostrarNivel();
        MostrarInimigos();
    }

    private void OnDestroy()
    {
        UnidadeController.OnUnidadeMorreu -= AoCairChefe;
        RunExpPartida.OnExpTemporariaAlterada -= MostrarNivel;
        WaveManager.OnProximaWaveDefinida -= AoDefinirOnda;
        if (_pausa != null) PauseManager.OnPauseAlterado -= _pausa.SetActive;
    }

    private void AoCairChefe(UnidadeController u)
    {
        if (!u.Chefe || !PerfilJogadorAtivo.TemPerfilAtivo || SaveSlotManager.Instance == null) return;
        string chefe = u.TryGetComponent(out IdentificadorBestiarioInimigo id) && id.CriaturaId != "" ? id.CriaturaId : u.Prefab.name;
        BestiarioDatabase banco = BestiarioCatalogoUtil.CarregarOuNull(null);
        ReliquiaDef dele = reliquias != null ? reliquias.entradas.FirstOrDefault(r => r != null && r.chefe == chefe) : null;
        (string runa, string reliquia) = (null, null);
        SaveSlotManager.Instance.AtualizarSlotAtivo(d => (runa, reliquia) = RecompensaDoChefe.Vencer(d, chefe, banco.ObterRunasOrdenadas().Select(r => r.id).ToArray(), dele != null ? dele.idReliquia : null, Random.value, Random.value, Random.value));
        var itens = new List<ItemDeHeroi>();
        SaveSlotManager.Instance.AtualizarSlotAtivo(d => itens = RecompensaDoChefe.SoltarItens(d, SimboloDe(u.Prefab != null ? u.Prefab.name : u.name), () => Random.value));
        if (NotificacaoToastUI.Instance == null) return;
        foreach (ItemDeHeroi i in itens) NotificacaoToastUI.Instance.Mostrar($"O chefe deixou cair um item de mercenário: {i.nome}!");
        if (runa != null) NotificacaoToastUI.Instance.Mostrar($"O chefe deixou cair uma runa: {banco.ObterRuna(runa).nomeExibicao}!");
        if (reliquia != null) NotificacaoToastUI.Instance.Mostrar($"O chefe deixou cair uma relíquia: {dele.nomeExibicao}!");
    }

    private void AoDefinirOnda(LadoSpawn _) => MostrarInimigos();

    private void Update()
    {
        MostrarVidaEOuro();
        MostrarOnda();

        ServicoColocacaoUnidade servico = ServicoColocacaoUnidade.Instancia;
        ServicoColocacaoTorre torres = ServicoColocacaoTorre.Instancia;
        int escolhido = servico != null && servico.ModoColocacaoAtivo ? servico.IndiceSlotSelecionado : torres != null && torres.ModoColocacaoAtivo ? torres.IndiceSlotSelecionado : -1;
        for (int i = 0; i < _slots.Length; i++)
        {
            if (_slots[i] == null) continue;
            _slots[i].destaque.SetActive(escolhido == i);
            if (Input.GetKeyDown(KeyCode.Alpha1 + i)) Usar(i);
        }

        // Esc primeiro cancela a colocação ou fecha o menu aberto; só pausa se não havia nenhum.
        bool ocupado = _colocava || TorreEscolhida != null || TropaEscolhida != null || MineiroEscolhido != null || _mirando != null;
        if (!AtualizarPoderes(escolhido >= 0) && !AtualizarMenuMineiro(_colocava || escolhido >= 0) && !AtualizarMenuTropa(_colocava || escolhido >= 0)) AtualizarMenuTorre(_colocava || escolhido >= 0);
        if (Input.GetKeyDown(KeyCode.Escape) && !ocupado && PauseManager.Instance != null) PauseManager.Instance.AlternarPause();
        _colocava = escolhido >= 0;
    }

    /// <summary>Mesmo efeito do clique ou da tecla do quadrinho (0 a 7).</summary>
    public void Usar(int slot)
    {
        if (_slots[slot] == null || Time.timeScale == 0f) return;
        _slots[slot].acao();
    }

    public bool Bloqueado(int slot) => _slots[slot] == null;

    private void MontarTopo()
    {
        RectTransform esquerda = Canto("TopoEsquerda", 0f, 1f), direita = Canto("TopoDireita", 1f, 1f);
        _grupoOnda = Canto("TopoCentro", 0.5f, 1f);

        Moldura(esquerda, "castelo", 0, 0);
        Escrever(esquerda, "Castelo", 150, 62, 26, _suave);
        _vida = Escrever(esquerda, "", 420, 61, 30, _texto, TextAnchor.MiddleRight);
        _barraVida = Barra(esquerda, 152, 78, 266, 14, Verde);
        _nivel = Escrever(esquerda, "", 150, 109, 22, _suave);
        _barraNivel = Barra(esquerda, 212, 106, 206, 6, Roxo);

        Moldura(esquerda, "ouro", 470, 0);
        Figura(esquerda, "moeda", 536, 62);
        _ouro = Escrever(esquerda, "", 568, 63, 36, Dourado);
        Figura(esquerda, "madeira", 536, 104);
        _madeira = Escrever(esquerda, "", 568, 105, 32, CorDaMadeira);

        Moldura(_grupoOnda, "onda", 690, 0);
        _onda = Escrever(_grupoOnda, "", 740, 63, 36, _texto);
        Figura(_grupoOnda, "ampulheta", 752, 100);
        _aviso = Escrever(_grupoOnda, "", 772, 101, 24, _suave);

        Moldura(direita, "comandos", 1612, 0);
        _botaoOnda = Clicavel(direita, "BotaoOnda", 1690, 81, 72, Figura(direita, "rapido", 1690, 81, true), () => { if (_ondas != null) _ondas.ForcarInicioWave(); });
        Clicavel(direita, "BotaoInventario", 1766, 81, 72, Figura(direita, "livro", 1766, 81), () => { if (UIInventario.Instance != null) UIInventario.Instance.AlternarInventario(); });
        Clicavel(direita, "BotaoPausa", 1842, 81, 72, Figura(direita, "pausa", 1842, 81, true), () => { if (PauseManager.Instance != null) PauseManager.Instance.AlternarPause(); });
    }

    private void MontarObra(TipoRaca raca)
    {
        RectTransform p = Canto("Obra", 0.5f, 0f);
        Moldura(p, "obra", 440, 876);

        var torres = FindFirstObjectByType<ControladorHUDConstrucaoTorres>(FindObjectsInactive.Include);
        // Balestra, fogo e veneno vêm da cena e mudam de desenho com a raça; as outras são de uma raça só.
        DadosSlotConstrucaoTorre[] tipos = torres == null ? new DadosSlotConstrucaoTorre[0] : TorresDaRaca.De(raca).Select(t =>
        {
            DadosSlotConstrucaoTorre daCena = torres.Definicoes.FirstOrDefault(d => d.prefabTorre != null && d.dados != null && d.dados.tipo == t);
            if (daCena != null) return daCena;
            GameObject prefab = TorresDaRaca.Prefab(t);
            return new DadosSlotConstrucaoTorre { prefabTorre = prefab, dados = prefab.GetComponent<TorreController>().Dados };
        }).ToArray();
        for (int i = 0; i < tipos.Length; i++)
        {
            DadosSlotConstrucaoTorre d = tipos[i];
            int slot = i;
            Tropa(p, slot, d.prefabTorre.name, HabilidadeDoJogador.CustoDaTorre(d.dados.custoConstrucao), () =>
            {
                if (ServicoColocacaoUnidade.Instancia != null) ServicoColocacaoUnidade.Instancia.CancelarColocacao();
                if (ServicoColocacaoTorre.Instancia != null) ServicoColocacaoTorre.Instancia.IniciarColocacao(d, slot);
            });
        }

        ControladorHUDColocacaoUnidades tropas = DaRaca<ControladorHUDColocacaoUnidades>(raca);
        if (tropas != null)
        {
            // Definição repetida vira cadeado, não um segundo botão igual.
            DadosSlotConstrucaoUnidade[] unicas = tropas.Definicoes.Where(d => d.prefabUnidade != null).GroupBy(d => d.prefabUnidade).Select(g => g.First()).Take(3).ToArray();
            for (int i = 0; i < unicas.Length; i++)
            {
                DadosSlotConstrucaoUnidade d = unicas[i];
                int slot = 3 + i;
                Tropa(p, slot, d.prefabUnidade.name, HabilidadeDoJogador.CustoDaTropa(d.custoOuro), () => { if (ServicoColocacaoUnidade.Instancia != null) ServicoColocacaoUnidade.Instancia.IniciarColocacao(d, slot); }, ColetaRegras.MadeiraPara(d.prefabUnidade));
            }
        }

        BotaoUnidadesMineiroHumanoController mineiro = DaRaca<BotaoUnidadesMineiroHumanoController>(raca);
        if (mineiro != null)
        {
            mineiro.Preparar();
            Tropa(p, 6, raca + "Mineiro", mineiro.Custo, mineiro.TentarSpawnarMineiro);
            Tropa(p, 7, raca + "Lenhador", mineiro.Custo, mineiro.TentarSpawnarLenhador);
        }

        for (int i = 0; i < _slots.Length; i++)
        {
            if (_slots[i] == null) Figura(p, "cadeado", XObra[i], 970);
            Retangulo(p, XObra[i] - 9, 918, 18, 20, _contorno);
            Retangulo(p, XObra[i] - 7, 920, 14, 16, _placa);
            Escrever(p, (i + 1).ToString(), XObra[i], 928, 20, _texto, TextAnchor.MiddleCenter, false);
        }
    }

    private static T DaRaca<T>(TipoRaca raca) where T : Component =>
        FindObjectsByType<T>(FindObjectsInactive.Include, FindObjectsSortMode.None).FirstOrDefault(c => c.name.EndsWith(raca.ToString()));

    private void Tropa(Transform p, int i, string prefab, int custo, System.Action acao, int madeira = 0)
    {
        string simbolo = SimboloDe(prefab);
        if (simbolo == "torre_besta" && _raca == (int)TipoRaca.Anao) simbolo = "torre_canhao"; // o anão usa canhão duplo
        Figura(p, "miolo84", XObra[i], 970, true).color = CorDoFundo(simbolo);
        Image icone = Figura(p, simbolo + "_46", XObra[i], 970);
        Image destaque = Figura(p, "selecionado", XObra[i], 970, true);
        destaque.gameObject.SetActive(false);
        Clicavel(p, "Slot" + (i + 1), XObra[i], 970, 84, icone, () => Usar(i));

        Text preco = Escrever(p, custo > 0 ? custo.ToString() : "Grátis", 0, 1029, 26, Dourado);
        float moeda = custo > 0 ? 25f : 0f;
        int x = Mathf.RoundToInt(XObra[i] - (moeda + preco.preferredWidth) / 2f);
        if (custo > 0) Figura(p, "moeda_p", x + 10, 1029);
        preco.rectTransform.anchoredPosition += new Vector2(x + moeda, 0f);
        Text precoMadeira = null;
        if (madeira > 0) // no canto do quadrinho, em cima do símbolo
        {
            Figura(p, "madeira_p", XObra[i] + 16, 1000);
            precoMadeira = Escrever(p, madeira.ToString(), XObra[i] + 28, 1000, 22, CorDaMadeira);
        }
        _slots[i] = new Slot { custo = custo, madeira = madeira, acao = acao, preco = preco, precoMadeira = precoMadeira, destaque = destaque.gameObject };
    }

    private void MontarHerois()
    {
        RectTransform p = Canto("Herois", 0f, 0f);
        Moldura(p, "herois", 0, 880);
        List<string> contratados = (PerfilJogadorAtivo.TemPerfilAtivo ? PerfilJogadorAtivo.Dados?.heroisContratados : null) ?? new List<string>();
        for (int i = 0; i < 3; i++)
        {
            int x = 86 + 87 * i;
            // ponytail: só existe o Pirata; com mais heróis, o símbolo passa a vir do HeroiDef.
            if (i < contratados.Count && contratados[i] == HeroiIds.Pirata)
            {
                Figura(p, "miolo84", x, 970, true).color = Cor("#5a4668");
                Figura(p, "Pirata_46", x, 970);
            }
            else Escrever(p, "+", x, 969, 44, _suave, TextAnchor.MiddleCenter);
        }
    }

    private void MontarReliquias()
    {
        RectTransform p = Canto("Reliquias", 1f, 0f);
        Moldura(p, "reliquias", 1446, 912);
        if (ReliquiasManager.Instance == null || !PerfilJogadorAtivo.TemPerfilAtivo) return;
        for (int i = 0; i < 5; i++)
        {
            string id = ReliquiasManager.Instance.GetReliquiaNoSlot(i);
            if (string.IsNullOrEmpty(id)) continue;
            Figura(p, "miolo76", 1533 + 76 * i, 999, true).color = Cor("#66587c");
            string simbolo = SimboloDaReliquia(id);
            if (simbolo != null) { Figura(p, simbolo + "_41", 1533 + 76 * i, 999); continue; }
            ReliquiaDef def = reliquias != null ? reliquias.ObterPorId(id) : null;
            if (def == null || def.icone == null) continue;
            Image icone = Retangulo(p, 1507 + 76 * i, 973, 52, 52, Color.white); // o desenho tem 52: nenhum pixel se perde
            (icone.sprite, icone.preserveAspect) = (def.icone, true);
        }
    }

    private void MontarPausa()
    {
        RectTransform p = Canto("Pausa", 0.5f, 0.5f);
        _pausa = p.gameObject;
        var frente = _pausa.AddComponent<Canvas>();
        (frente.overrideSorting, frente.sortingOrder) = (true, 100); // cobre também a bússola e os avisos
        _pausa.AddComponent<GraphicRaycaster>();
        Image fundo = Retangulo(p, -2000, -2000, 5920, 5080, new Color(0f, 0f, 0f, 0.6f));
        fundo.raycastTarget = true;
        Figura(p, "pausa_painel", 960, 540, true);
        Escrever(p, "Pausado", 960, 395, 56, _texto, TextAnchor.MiddleCenter);
        Opcao(p, "Continuar", 490, () => PauseManager.Instance.Retomar());
        Opcao(p, "Reiniciar", 580, () => PauseManager.Instance.Reiniciar());
        Opcao(p, "Sair para o lobby", 670, () => PauseManager.Instance.VoltarParaLobby());
        _pausa.SetActive(false);
    }

    private void Opcao(Transform p, string nome, int y, UnityEngine.Events.UnityAction acao)
    {
        Clicavel(p, nome, 960, y, 300, Figura(p, "botao", 960, y, true), acao).GetComponent<RectTransform>().sizeDelta = new Vector2(300f, 72f);
        ((RectTransform)p.Find(nome)).anchoredPosition = new Vector2(810f, 36f - y);
        Escrever(p, nome, 960, y, 32, _texto, TextAnchor.MiddleCenter);
    }

    private void MostrarVidaEOuro()
    {
        int vida = _castelo != null ? Mathf.Max(0, _castelo.GetVidaAtual()) : 0;
        if (vida != _vidaMostrada)
        {
            if (vida < _vidaMostrada) _apanhou = Time.time;
            _vidaMostrada = vida;
            int maxima = _castelo != null ? Mathf.Max(1, _castelo.vidaMaxima) : 1;
            _vida.text = _castelo != null ? vida + "/" + maxima : "0";
            Encher(_barraVida, 266f, (float)vida / maxima);
        }

        int madeira = OuroManager.Instance != null ? OuroManager.Instance.Madeira.GetOuro() : 0;
        if (madeira != _madeiraMostrada)
        {
            _madeiraMostrada = madeira;
            _madeira.text = madeira.ToString();
            foreach (Slot s in _slots) if (s?.precoMadeira != null) s.precoMadeira.color = madeira >= s.madeira ? CorDaMadeira : SemOuro;
        }

        int ouro = OuroManager.Instance != null ? OuroManager.Instance.GetOuro() : 0;
        if (ouro == _ouroMostrado) return;
        _ouroMostrado = ouro;
        _ouro.text = ouro.ToString();
        foreach (Slot s in _slots) if (s != null) s.preco.color = ouro >= s.custo ? Dourado : SemOuro;
    }

    private void MostrarNivel()
    {
        ProgressaoRacaSnapshot s = ProgressaoRacaAtivaLeitura.ObterSnapshotRacaAtiva();
        _nivel.text = "Nv " + (s.TemDadosValidos ? s.Nivel : 1);
        Encher(_barraNivel, 206f, s.TemDadosValidos ? s.ProgressoDentroDoNivel01 : 0f);
    }

    private void MostrarOnda()
    {
        if (_ondas == null) return;
        Trocar(_onda, _ondas.Venceu ? "Vitória!" : $"Onda {_ondas.NumeroDaOnda}/{WaveManager.TotalOndas}");
        int restam = _ondas.InimigosRestantes;
        Trocar(_aviso, _ondas.Venceu ? "Castelo salvo" : !_ondas.OndaAtiva ? $"Começa em {Mathf.CeilToInt(_ondas.TempoAteOnda)} s" : restam == 1 ? "Falta 1 inimigo" : $"Faltam {restam} inimigos");
        _botaoOnda.interactable = !_ondas.OndaAtiva && !_ondas.Venceu;
    }

    private static void Trocar(Text t, string novo) { if (t.text != novo) t.text = novo; }

    private void MostrarInimigos()
    {
        foreach (GameObject g in _inimigos) Destroy(g);
        _inimigos.Clear();
        if (_ondas == null) return;

        List<(string nome, int quantidade)> tipos = _ondas.ResumoDaOnda().Where(t => SimboloDe(t.nome) != null).ToList();
        int n = Mathf.Min(tipos.Count, MaxInimigosNaTela);
        for (int i = 0; i < n; i++)
        {
            string simbolo = SimboloDe(tipos[i].nome);
            var grupo = new GameObject("Inimigo_" + simbolo, typeof(RectTransform)).GetComponent<RectTransform>();
            Esticar(grupo, _grupoOnda);
            int x = 1310 - 88 * (n - i) + 44;
            Figura(grupo, "casa76", x, 77, true);
            Figura(grupo, "miolo76", x, 77, true).color = CorDoFundo(simbolo);
            Figura(grupo, simbolo + "_41", x, 77);
            // O último diz quantos tipos ficaram de fora.
            string texto = i == n - 1 && tipos.Count > n ? $"+{tipos.Skip(i).Sum(t => t.quantidade)}" : "x" + tipos[i].quantidade;
            Escrever(grupo, texto, x + 36, 110, 28, _texto, TextAnchor.MiddleRight);
            _inimigos.Add(grupo.gameObject);
        }
    }
}
