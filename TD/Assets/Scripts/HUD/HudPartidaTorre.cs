using System.Linq;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

/// <summary>Clicar numa torre mostra o alcance e o menu de melhorar e vender.</summary>
public partial class HudPartida
{
    private const int LarguraDoMenu = 324, AlturaDoMenu = 232;

    // Nome da arma por raça (ordem de TipoRaca) e por tipo.
    private static readonly string[][] Armas =
    {
        new[] { "Balestra de osso", "Canhão de presas", "Morteiro de veneno" },
        new[] { "Balestra de ferro", "Canhão de ferro", "Canhão de veneno" },
        new[] { "Balestra de cristal", "Canhão de marfim", "Canhão de seiva" },
        new[] { "Canhão duplo", "Morteiro de forja", "Caldeira de veneno" }
    };

    private RectTransform _menuTorre;
    private Text _nomeTorre, _precoMelhoria, _precoVenda, _noMaximo;
    private GameObject _opcaoMelhorar;
    private IndicadorAlcanceTorre2D _alcance;

    public TorreController TorreEscolhida { get; private set; }

    private void MontarMenuTorre()
    {
        _menuTorre = Canto("MenuTorre", 0.5f, 0.5f);
        _menuTorre.sizeDelta = new Vector2(LarguraDoMenu, AlturaDoMenu);
        _menuTorre.pivot = new Vector2(0.5f, 0f);
        Retangulo(_menuTorre, 0, 0, LarguraDoMenu, AlturaDoMenu, _contorno).raycastTarget = true;
        Retangulo(_menuTorre, 4, 4, LarguraDoMenu - 8, AlturaDoMenu - 8, _fundoBarra);
        _nomeTorre = Escrever(_menuTorre, "", LarguraDoMenu / 2, 34, 30, _texto, TextAnchor.MiddleCenter);

        _opcaoMelhorar = OpcaoDaTorre("Melhorar", 100, () => { if (TorreEscolhida != null && TorreEscolhida.Melhorar()) Escolher(TorreEscolhida); }, out _precoMelhoria);
        _noMaximo = Escrever(_menuTorre, "Nível máximo", LarguraDoMenu / 2, 100, 30, _suave, TextAnchor.MiddleCenter);
        OpcaoDaTorre("Vender", 180, () => { if (TorreEscolhida != null) TorreEscolhida.Vender(); Escolher(null); }, out _precoVenda);

        _alcance = new GameObject("AlcanceDaTorre").AddComponent<IndicadorAlcanceTorre2D>();
        Escolher(null);
    }

    private GameObject OpcaoDaTorre(string nome, int y, UnityEngine.Events.UnityAction acao, out Text preco)
    {
        var grupo = new GameObject("Opcao" + nome, typeof(RectTransform)).GetComponent<RectTransform>();
        Esticar(grupo, _menuTorre);
        Image fundo = Figura(grupo, "botao", LarguraDoMenu / 2, y, true);
        var area = Clicavel(grupo, nome + "Torre", LarguraDoMenu / 2, y, 300, fundo, acao).GetComponent<RectTransform>();
        (area.sizeDelta, area.anchoredPosition) = (new Vector2(300f, 72f), new Vector2(LarguraDoMenu / 2f - 150f, 36f - y));
        Escrever(grupo, nome, 44, y, 30, _texto);
        Figura(grupo, "moeda_p", 208, y);
        preco = Escrever(grupo, "", 224, y, 30, Dourado);
        return grupo.gameObject;
    }

    /// <summary>Abre o menu desta torre; null fecha.</summary>
    public void Escolher(TorreController torre)
    {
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
        _alcance.transform.position = torre.transform.position;
        _alcance.DefinirRaio(torre.Alcance);
        PosicionarMenu();
    }

    private void AtualizarMenuTorre(bool colocando)
    {
        if (TorreEscolhida == null && _menuTorre.gameObject.activeSelf) Escolher(null); // destruída enquanto o menu estava aberto
        if (TorreEscolhida != null)
        {
            if (colocando || Input.GetKeyDown(KeyCode.Escape)) Escolher(null);
            else _precoMelhoria.color = _ouroMostrado >= TorreEscolhida.CustoDaMelhoria ? Dourado : SemOuro;
        }
        if (colocando || !Input.GetMouseButtonDown(0) || Time.timeScale == 0f || Camera.main == null) return;
        if (EventSystem.current != null && EventSystem.current.IsPointerOverGameObject()) return;
        Escolher(TorreEm(Camera.main.ScreenToWorldPoint(Input.mousePosition)));
    }

    /// <summary>A torre desenhada neste ponto do mapa; se houver duas, a da frente.</summary>
    public static TorreController TorreEm(Vector2 ponto)
    {
        if (TorresManager.Instancia == null) return null;
        return TorresManager.Instancia.TorresRegistadas.Where(t => t != null && Dentro(t.GetComponent<SpriteRenderer>().bounds, ponto)).OrderBy(t => t.transform.position.y).FirstOrDefault();
    }

    private static bool Dentro(Bounds b, Vector2 p) => p.x >= b.min.x && p.x <= b.max.x && p.y >= b.min.y && p.y <= b.max.y;

    // Em cima da torre; se não couber na tela, embaixo.
    private void PosicionarMenu()
    {
        Bounds b = TorreEscolhida.GetComponent<SpriteRenderer>().bounds;
        var tela = (RectTransform)transform;
        Camera daTela = GetComponentInParent<Canvas>().rootCanvas.worldCamera;
        Vector2 Na(Vector3 mundo)
        {
            RectTransformUtility.ScreenPointToLocalPointInRectangle(tela, Camera.main.WorldToScreenPoint(mundo), daTela, out Vector2 p);
            return p;
        }
        Vector2 cima = Na(new Vector3(b.center.x, b.max.y)) + Vector2.up * 50f, baixo = Na(new Vector3(b.center.x, b.min.y));
        const float Topo = 150f; // faixa da HUD de cima
        float y = cima.y + AlturaDoMenu < tela.rect.yMax - Topo ? cima.y : baixo.y - AlturaDoMenu - 10f;
        float limite = tela.rect.xMax - LarguraDoMenu / 2f - 10f;
        _menuTorre.anchoredPosition = new Vector2(Mathf.Round(Mathf.Clamp(cima.x, -limite, limite)), Mathf.Round(y));
    }
}
