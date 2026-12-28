using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// HUD da batalha em pixel art, com a moldura da raça do jogador.
/// As molduras vêm prontas de Resources/Hud (1920x1080); aqui entram só símbolos, números, barras e cliques.
/// </summary>
public partial class HudPartida : MonoBehaviour
{
    public const int OrdemNaTela = -1; // abaixo do inventário e do fim de jogo
    private const int MaxInimigosNaTela = 4;
    private static readonly Vector2 Tela = new Vector2(1920f, 1080f);
    private static readonly Color Dourado = Cor("#ffd968"), SemOuro = Cor("#ff7a6a"), Verde = Cor("#5cc23c"), Roxo = Cor("#9a6ae0");
    private static readonly int[] XObra = { 614, 702, 790, 907, 995, 1083, 1171, 1288 };

    // Texto, texto suave, contorno, fundo das barras e plaquinha dos números. Ordem de TipoRaca.
    private static readonly string[][] Temas =
    {
        new[] { "#f6ead0", "#d8b48c", "#1c0f0c", "#33221e", "#4a3028" },
        new[] { "#f4f0e4", "#a8bce8", "#080c18", "#222a40", "#24304e" },
        new[] { "#f4f6e8", "#9cd0b8", "#04100e", "#1c3a34", "#1e463c" },
        new[] { "#f6ece0", "#d8a488", "#0c0a0a", "#383030", "#4a3830" }
    };

    // Trecho do nome do prefab -> símbolo. O primeiro que casar vale.
    private static readonly (string trecho, string simbolo)[] Simbolos =
    {
        ("BossGoblin", "ChefeGoblin"), ("ChefeGoblin", "ChefeGoblin"), ("Lanceiro", "GoblinLanceiro"), ("GoblinFeiticeir", "GoblinFeiticeiro"), ("GoblinGuerreir", "GoblinGuerreiro"), ("GoblinMineir", "GoblinMineiro"),
        ("HumanoArqueir", "HumanoArqueiro"), ("HumanoFeiticeir", "HumanoFeiticeiro"), ("HumanoGuerreir", "HumanoGuerreiro"), ("HumanoMineir", "HumanoMineiro"),
        ("ElfoAssassin", "ElfoAssassino"), ("ElfoMag", "ElfoMago"), ("ElfoMineir", "ElfoMineiro"), ("AnaoMineir", "AnaoMineiro"), ("AnaoMag", "AnaoMago"), ("AnaoBucaneir", "AnaoBucaneiro"), ("Anao", "AnaoGuerreiro"),
        ("Lanceira", "torre_besta"), ("TorreGoblinFogo", "torre_fogo"), ("TorreGoblinVeneno", "torre_veneno"),
        ("Pirata", "Pirata"), ("Orc", "Orc"), ("Lobo", "Lobo"), ("Rato", "Rato"), ("Tigre", "Tigre"), ("Minotauro", "Minotauro"), ("Esqueleto", "Esqueleto"), ("Aranha", "Aranha"), ("Formiga", "Formiga"),
        ("Zumbi", "Zumbi"), ("Golem", "Golem"), ("Harpia", "Harpia"), ("Ogr", "Ogro"), ("Amazon", "Amazona"), ("Espantalho", "Espantalho"), ("Fada", "Fada"), ("Goblin", "Goblin")
    };

    private class Slot
    {
        public int custo;
        public System.Action acao;
        public Text preco;
        public GameObject destaque;
    }

    [SerializeField] private ReliquiaDatabase reliquias;

    private readonly Slot[] _slots = new Slot[8];
    private readonly List<GameObject> _inimigos = new List<GameObject>();
    private int _raca;
    private Color _texto, _suave, _contorno, _fundoBarra, _placa;
    private Font _fonte;
    private RectTransform _barraVida, _barraNivel, _grupoOnda;
    private Text _vida, _nivel, _ouro, _onda, _aviso;
    private Button _botaoOnda;
    private GameObject _pausa;
    private WaveManager _ondas;
    private CasteloController _castelo;
    private int _ouroMostrado = -1, _vidaMostrada = -1;
    private bool _colocava;

    public static string SimboloDe(string prefab) => Simbolos.FirstOrDefault(s => prefab.Contains(s.trecho)).simbolo;

    private static Color Cor(string hex) => ColorUtility.TryParseHtmlString(hex, out Color c) ? c : Color.magenta;

    private static Color CorDoFundo(string simbolo)
    {
        if (simbolo == "Goblin" || simbolo == "ChefeGoblin") return Cor("#7a5038"); // verde sumiria no verde
        if (simbolo.StartsWith("torre_")) return Cor("#56607c");
        if (simbolo.StartsWith("Goblin")) return Cor("#4c6a3c");
        if (simbolo.StartsWith("Humano")) return Cor("#4a689c");
        if (simbolo.StartsWith("Elfo")) return Cor("#2f7468");
        if (simbolo.StartsWith("Anao")) return Cor("#4a5266");
        return Cor("#8a78a4");
    }

    private void Start()
    {
        TipoRaca raca = PerfilJogadorAtivo.TemPerfilAtivo ? PerfilJogadorAtivo.Raca : TipoRaca.Goblin;
        _raca = (int)raca;
        string[] t = Temas[_raca];
        (_texto, _suave, _contorno, _fundoBarra, _placa) = (Cor(t[0]), Cor(t[1]), Cor(t[2]), Cor(t[3]), Cor(t[4]));
        _fonte = Resources.Load<Font>("Hud/Fonte/Jersey10");
        _ondas = FindFirstObjectByType<WaveManager>();
        _castelo = FindFirstObjectByType<CasteloController>();

        MontarTopo();
        MontarObra(raca);
        MontarHerois();
        MontarReliquias();
        MontarMenuTorre();
        MontarPausa();

        RunExpPartida.OnExpTemporariaAlterada += MostrarNivel;
        WaveManager.OnProximaWaveDefinida += AoDefinirOnda;
        PauseManager.OnPauseAlterado += _pausa.SetActive;
        MostrarNivel();
        MostrarInimigos();
    }

    private void OnDestroy()
    {
        RunExpPartida.OnExpTemporariaAlterada -= MostrarNivel;
        WaveManager.OnProximaWaveDefinida -= AoDefinirOnda;
        if (_pausa != null) PauseManager.OnPauseAlterado -= _pausa.SetActive;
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

        // Esc primeiro cancela a colocação ou fecha o menu da torre; só pausa se não havia nenhum.
        bool ocupado = _colocava || TorreEscolhida != null;
        AtualizarMenuTorre(_colocava || escolhido >= 0);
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
        Figura(esquerda, "moeda", 540, 81);
        _ouro = Escrever(esquerda, "", 572, 82, 42, Dourado);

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

        // Os 3 prefabs valem para as 4 raças: o desenho muda com a raça do jogador.
        var torres = FindFirstObjectByType<ControladorHUDConstrucaoTorres>(FindObjectsInactive.Include);
        DadosSlotConstrucaoTorre[] tipos = torres == null ? new DadosSlotConstrucaoTorre[0] : torres.Definicoes.Where(d => d.prefabTorre != null && d.dados != null).GroupBy(d => d.prefabTorre).Select(g => g.First()).Take(3).ToArray();
        for (int i = 0; i < tipos.Length; i++)
        {
            DadosSlotConstrucaoTorre d = tipos[i];
            int slot = i;
            Tropa(p, slot, d.prefabTorre.name, d.dados.custoConstrucao, () =>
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
                Tropa(p, slot, d.prefabUnidade.name, d.custoOuro, () => { if (ServicoColocacaoUnidade.Instancia != null) ServicoColocacaoUnidade.Instancia.IniciarColocacao(d, slot); });
            }
        }

        BotaoUnidadesMineiroHumanoController mineiro = DaRaca<BotaoUnidadesMineiroHumanoController>(raca);
        if (mineiro != null) Tropa(p, 6, raca + "Mineiro", mineiro.Custo, mineiro.TentarSpawnarMineiro);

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

    private void Tropa(Transform p, int i, string prefab, int custo, System.Action acao)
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
        _slots[i] = new Slot { custo = custo, acao = acao, preco = preco, destaque = destaque.gameObject };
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
            string simbolo = id == ReliquiaIds.OlhoQueNadaVe ? "reliq_olho_41" : id == ReliquiaIds.CarvaoEnxofreSalitre ? "reliq_carvao_41" : id == ReliquiaIds.BussolaVerme ? "reliq_bussola_41" : null;
            if (simbolo != null) { Figura(p, simbolo, 1533 + 76 * i, 999); continue; }
            ReliquiaDef def = reliquias != null ? reliquias.ObterPorId(id) : null;
            if (def == null || def.icone == null) continue;
            Image icone = Retangulo(p, 1513 + 76 * i, 979, 40, 40, Color.white);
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
            _vidaMostrada = vida;
            int maxima = _castelo != null ? Mathf.Max(1, _castelo.vidaMaxima) : 1;
            _vida.text = _castelo != null ? vida + "/" + maxima : "0";
            Encher(_barraVida, 266f, (float)vida / maxima);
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

    // ─── Peças. Coordenadas em pixels de 1920x1080, com o zero no canto de cima à esquerda. ───

    private RectTransform Canto(string nome, float x, float y)
    {
        var r = new GameObject(nome, typeof(RectTransform)).GetComponent<RectTransform>();
        r.SetParent(transform, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(x, y);
        r.sizeDelta = Tela;
        return r;
    }

    private static void Esticar(RectTransform r, Transform pai)
    {
        r.SetParent(pai, false);
        (r.anchorMin, r.anchorMax, r.offsetMin, r.offsetMax) = (Vector2.zero, Vector2.one, Vector2.zero, Vector2.zero);
    }

    private static T Peca<T>(Transform pai, string nome, float x, float y, float w, float h) where T : Component
    {
        var go = new GameObject(nome, typeof(RectTransform));
        var r = (RectTransform)go.transform;
        r.SetParent(pai, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(0f, 1f);
        r.anchoredPosition = new Vector2(x, -y);
        r.sizeDelta = new Vector2(w, h);
        return go.AddComponent<T>();
    }

    private void Moldura(Transform pai, string nome, int x, int y)
    {
        Image i = Figura(pai, nome, 0, 0, true);
        i.rectTransform.anchoredPosition = new Vector2(x, -y);
        i.raycastTarget = true; // não deixa colocar tropa embaixo da HUD
    }

    private Image Figura(Transform pai, string nome, int cx, int cy, bool daRaca = false)
    {
        string arquivo = daRaca ? nome + "_" + ((TipoRaca)_raca).ToString().ToLowerInvariant() : nome;
        Sprite s = Resources.Load<Sprite>("Hud/" + arquivo);
        if (s == null) { Debug.LogError("[HudPartida] Falta a imagem Hud/" + arquivo); s = Resources.Load<Sprite>("Hud/cadeado"); }
        Vector2 t = s.rect.size;
        Image i = Peca<Image>(pai, nome, Mathf.Floor(cx - t.x / 2f), Mathf.Floor(cy - t.y / 2f), t.x, t.y);
        i.sprite = s;
        i.raycastTarget = false;
        return i;
    }

    private static Image Retangulo(Transform pai, float x, float y, float w, float h, Color cor)
    {
        Image i = Peca<Image>(pai, "Retangulo", x, y, w, h);
        i.color = cor;
        i.raycastTarget = false;
        return i;
    }

    private RectTransform Barra(Transform pai, int x, int y, int w, int h, Color cor)
    {
        Retangulo(pai, x - 2, y - 2, w + 4, h + 4, _contorno);
        Retangulo(pai, x, y, w, h, _fundoBarra);
        Image cheia = Retangulo(pai, x, y, w, h, cor);
        RectTransform luz = Retangulo(cheia.transform, 0, 0, 0, Mathf.Max(2, h / 3), Color.Lerp(cor, Color.white, 0.35f)).rectTransform;
        (luz.anchorMax, luz.sizeDelta) = (Vector2.one, new Vector2(0f, luz.sizeDelta.y));
        return cheia.rectTransform;
    }

    private static void Encher(RectTransform barra, float largura, float parte) => barra.sizeDelta = new Vector2(Mathf.Round(largura * Mathf.Clamp01(parte)), barra.sizeDelta.y);

    private Text Escrever(Transform pai, string texto, int x, int y, int tamanho, Color cor, TextAnchor lado = TextAnchor.MiddleLeft, bool contorno = true)
    {
        float recuo = lado == TextAnchor.MiddleLeft ? 0f : lado == TextAnchor.MiddleCenter ? 200f : 400f;
        Text t = Peca<Text>(pai, "Texto", x - recuo, y - 30, 400, 60);
        (t.font, t.fontSize, t.color, t.alignment, t.text, t.raycastTarget) = (_fonte, tamanho, cor, lado, texto, false);
        t.horizontalOverflow = HorizontalWrapMode.Overflow;
        t.verticalOverflow = VerticalWrapMode.Overflow;
        if (contorno)
        {
            var o = t.gameObject.AddComponent<Outline>();
            (o.effectColor, o.effectDistance) = (_contorno, new Vector2(2f, 2f));
        }
        return t;
    }

    private static Button Clicavel(Transform pai, string nome, int cx, int cy, int lado, Image alvo, UnityEngine.Events.UnityAction acao)
    {
        Image area = Peca<Image>(pai, nome, cx - lado / 2, cy - lado / 2, lado, lado);
        area.color = Color.clear;
        Button b = area.gameObject.AddComponent<Button>();
        b.targetGraphic = alvo;
        ColorBlock c = b.colors;
        (c.highlightedColor, c.pressedColor, c.selectedColor, c.disabledColor) = (new Color(1f, 0.93f, 0.75f), new Color(0.65f, 0.65f, 0.65f), Color.white, new Color(1f, 1f, 1f, 0.35f));
        b.colors = c;
        b.navigation = new Navigation { mode = Navigation.Mode.None };
        b.onClick.AddListener(acao);
        return b;
    }
}
