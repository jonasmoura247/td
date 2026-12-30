using System.Linq;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

/// <summary>Clicar numa torre mostra o alcance e o menu de melhorar, vender e escolher o alvo.</summary>
public partial class HudPartida
{
    private const int LarguraDoMenu = 324, AlturaDoMenu = 312;

    // Nome da arma por raça (ordem de TipoRaca) e por tipo.
    private static readonly string[][] Armas =
    {
        new[] { "Balestra de osso", "Canhão de presas", "Morteiro de veneno" },
        new[] { "Balestra de ferro", "Canhão de ferro", "Canhão de veneno" },
        new[] { "Balestra de cristal", "Canhão de marfim", "Canhão de seiva" },
        new[] { "Canhão duplo", "Morteiro de forja", "Caldeira de veneno" }
    };

    // Na ordem de PrioridadeAlvoTorre.
    private static readonly string[] AlvosDaTorre = { "Primeiro", "Último", "Mais forte", "Mais fraco", "Voadores", "De longe", "Chefes" };

    private RectTransform _menuTorre;
    private Text _alvoTorre, _nomeTorre, _precoMelhoria, _precoVenda, _noMaximo;
    private GameObject _opcaoMelhorar;
    private IndicadorAlcanceTorre2D _alcance;

    public TorreController TorreEscolhida { get; private set; }

    private void MontarMenuTorre()
    {
        _menuTorre = CaixaDeMenu("MenuTorre", AlturaDoMenu, out _nomeTorre);

        _opcaoMelhorar = OpcaoDaTorre("Melhorar", 100, () => { if (TorreEscolhida != null && TorreEscolhida.Melhorar()) Escolher(TorreEscolhida); }, out _precoMelhoria);
        _noMaximo = Escrever(_menuTorre, "Nível máximo", LarguraDoMenu / 2, 100, 30, _suave, TextAnchor.MiddleCenter);
        OpcaoDaTorre("Vender", 180, () => { if (TorreEscolhida != null) TorreEscolhida.Vender(); Escolher((TorreController)null); }, out _precoVenda);
        _alvoTorre = OpcaoDoMenu(_menuTorre, "Alvo", "AlvoTorre", 260, TrocarAlvoDaTorre);

        _alcance = new GameObject("AlcanceDaTorre").AddComponent<IndicadorAlcanceTorre2D>();
        Escolher((TorreController)null);
    }

    private RectTransform CaixaDeMenu(string nome, int altura, out Text titulo)
    {
        RectTransform menu = Canto(nome, 0.5f, 0.5f);
        (menu.sizeDelta, menu.pivot) = (new Vector2(LarguraDoMenu, altura), new Vector2(0.5f, 0f));
        Retangulo(menu, 0, 0, LarguraDoMenu, altura, _contorno).raycastTarget = true;
        Retangulo(menu, 4, 4, LarguraDoMenu - 8, altura - 8, _fundoBarra);
        titulo = Escrever(menu, "", LarguraDoMenu / 2, 34, 30, _texto, TextAnchor.MiddleCenter);
        return menu;
    }

    /// <summary>Botão do menu com o valor de agora à direita; devolve o texto desse valor.</summary>
    private Text OpcaoDoMenu(Transform menu, string nome, string botao, int y, UnityEngine.Events.UnityAction acao)
    {
        Image fundo = Figura(menu, "botao", LarguraDoMenu / 2, y, true);
        var area = Clicavel(menu, botao, LarguraDoMenu / 2, y, 300, fundo, acao).GetComponent<RectTransform>();
        (area.sizeDelta, area.anchoredPosition) = (new Vector2(300f, 72f), new Vector2(LarguraDoMenu / 2f - 150f, 36f - y));
        Escrever(menu, nome, 44, y, 30, _texto);
        return Escrever(menu, "", LarguraDoMenu - 44, y, 26, Dourado, TextAnchor.MiddleRight);
    }

    private void TrocarAlvoDaTorre()
    {
        if (TorreEscolhida == null) return;
        TorreEscolhida.DefinirPrioridadeAlvo((PrioridadeAlvoTorre)(((int)TorreEscolhida.Prioridade + 1) % AlvosDaTorre.Length));
        _alvoTorre.text = AlvosDaTorre[(int)TorreEscolhida.Prioridade];
    }

    private GameObject OpcaoDaTorre(string nome, int y, UnityEngine.Events.UnityAction acao, out Text preco) => OpcaoComPreco(_menuTorre, nome, nome + "Torre", y, acao, out preco);

    private GameObject OpcaoComPreco(Transform menu, string nome, string botao, int y, UnityEngine.Events.UnityAction acao, out Text preco)
    {
        var grupo = new GameObject("Opcao" + nome, typeof(RectTransform)).GetComponent<RectTransform>();
        Esticar(grupo, menu);
        Image fundo = Figura(grupo, "botao", LarguraDoMenu / 2, y, true);
        var area = Clicavel(grupo, botao, LarguraDoMenu / 2, y, 300, fundo, acao).GetComponent<RectTransform>();
        (area.sizeDelta, area.anchoredPosition) = (new Vector2(300f, 72f), new Vector2(LarguraDoMenu / 2f - 150f, 36f - y));
        Escrever(grupo, nome, 44, y, 30, _texto);
        Figura(grupo, "moeda_p", 208, y);
        preco = Escrever(grupo, "", 224, y, 30, Dourado);
        return grupo.gameObject;
    }

    /// <summary>Abre o menu desta torre; null fecha.</summary>
    public void Escolher(TorreController torre)
    {
        if (torre != null)
        {
            Escolher((PatrulhaUnidade)null);
            Escolher((MineiroAliadoController)null);
        }
        TorreEscolhida = torre;
        _menuTorre.gameObject.SetActive(torre != null);
        _alcance.gameObject.SetActive(torre != null);
        if (torre == null) return;

        bool noMaximo = torre.Nivel >= TorreEconomia.NivelMaximo;
        _nomeTorre.text = $"{Armas[_raca][(int)torre.Dados.tipo]} {torre.Nivel + 1}";
        _opcaoMelhorar.SetActive(!noMaximo);
        _noMaximo.gameObject.SetActive(noMaximo);
        _precoMelhoria.text = torre.CustoDaMelhoria.ToString();
        _precoVenda.text = torre.ValorDeVenda.ToString();
        _alvoTorre.text = AlvosDaTorre[(int)torre.Prioridade];
        _alcance.transform.position = torre.transform.position;
        _alcance.DefinirRaio(torre.Alcance);
        PosicionarMenu(_menuTorre, torre.GetComponent<SpriteRenderer>().bounds);
    }

    private void AtualizarMenuTorre(bool colocando)
    {
        if (TorreEscolhida == null && _menuTorre.gameObject.activeSelf) Escolher((TorreController)null); // destruída enquanto o menu estava aberto
        if (TorreEscolhida != null)
        {
            if (colocando || Input.GetKeyDown(KeyCode.Escape)) Escolher((TorreController)null);
            else _precoMelhoria.color = _ouroMostrado >= TorreEscolhida.CustoDaMelhoria ? Dourado : SemOuro;
        }
        if (colocando || !Input.GetMouseButtonDown(0) || Time.timeScale == 0f || Camera.main == null) return;
        if (SobreAHud()) return;
        Escolher(TorreEm(Camera.main.ScreenToWorldPoint(Input.mousePosition)));
    }

    private static bool SobreAHud() => EventSystem.current != null && EventSystem.current.IsPointerOverGameObject();

    /// <summary>A torre desenhada neste ponto do mapa; se houver duas, a da frente.</summary>
    public static TorreController TorreEm(Vector2 ponto)
    {
        if (TorresManager.Instancia == null) return null;
        return TorresManager.Instancia.TorresRegistadas.Where(t => t != null && Dentro(t.GetComponent<SpriteRenderer>().bounds, ponto)).OrderBy(t => t.transform.position.y).FirstOrDefault();
    }

    private static bool Dentro(Bounds b, Vector2 p) => p.x >= b.min.x && p.x <= b.max.x && p.y >= b.min.y && p.y <= b.max.y;

    // Em cima de quem foi tocado; se não couber na tela, embaixo.
    private void PosicionarMenu(RectTransform menu, Bounds b)
    {
        float altura = menu.sizeDelta.y;
        var tela = (RectTransform)transform;
        Camera daTela = GetComponentInParent<Canvas>().rootCanvas.worldCamera;
        Vector2 Na(Vector3 mundo)
        {
            RectTransformUtility.ScreenPointToLocalPointInRectangle(tela, Camera.main.WorldToScreenPoint(mundo), daTela, out Vector2 p);
            return p;
        }
        Vector2 cima = Na(new Vector3(b.center.x, b.max.y)) + Vector2.up * 50f, baixo = Na(new Vector3(b.center.x, b.min.y));
        const float FaixaDeCima = 150f;
        float y = cima.y + altura < tela.rect.yMax - FaixaDeCima ? cima.y : baixo.y - altura - 10f;
        float limite = tela.rect.xMax - LarguraDoMenu / 2f - 10f;
        menu.anchoredPosition = new Vector2(Mathf.Round(Mathf.Clamp(cima.x, -limite, limite)), Mathf.Round(y));
    }
}
