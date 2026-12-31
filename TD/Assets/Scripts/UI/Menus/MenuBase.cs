using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.Events;
using UnityEngine.EventSystems;
using UnityEngine.UI;

/// <summary>
/// Base dos menus: uma tela de 1920x1080 e, por cima, no máximo uma janela.
/// Toda mudança refaz a tela ou a janela; o foco do teclado volta para o botão de mesmo nome.
/// </summary>
public abstract class MenuBase : TelaPixel
{
    protected static readonly Color Bom = Cor("#a8ec6a"), Ruim = Cor("#ff9a86"), FundoReliquia = Cor("#66587c");

    [SerializeField] protected ReliquiaDatabase reliquias;
    [SerializeField] protected HeroiDatabase herois;

    protected RectTransform _tela, _janela;
    private RectTransform _painelJanela;
    private float _abriu;

    protected string Raca => ((TipoRaca)_raca).ToString().ToLowerInvariant();
    public bool JanelaAberta => _janela != null;

    protected abstract void Voltar();

    protected virtual void Awake()
    {
        SaveSlotManager.GarantirExistencia();
        Image preto = new GameObject("Preto", typeof(RectTransform)).AddComponent<Image>(); // sobra em telas que não são 16:9
        Esticar(preto.rectTransform, transform);
        preto.color = Cor("#0b0910");
    }

    protected virtual void Update()
    {
        if (_painelJanela != null)
        {
            float u = (Time.time - _abriu) / .2f;
            _painelJanela.localScale = Vector3.one * (u >= .75f ? 1f : u >= .5f ? 1.04f : u >= .25f ? .86f : .6f);
        }
        if (Transicao.Ativa) return;
        if (Input.GetKeyDown(KeyCode.Escape)) { if (JanelaAberta) Fechar(); else Voltar(); }
        else if (Input.anyKeyDown && EventSystem.current != null && EventSystem.current.currentSelectedGameObject == null && (Input.GetAxisRaw("Horizontal") != 0f || Input.GetAxisRaw("Vertical") != 0f)) Focar(null);
    }

    // ─── Telas e janelas ───

    protected RectTransform NovaTela(TipoRaca raca)
    {
        Apagar(ref _janela);
        Apagar(ref _tela);
        VestirRaca(raca);
        _tela = Canto("Tela", .5f, .5f);
        _tela.gameObject.AddComponent<RectMask2D>();
        return _tela;
    }

    /// <summary>Abre (ou refaz, sem animar de novo) a janela. Devolve a área de dentro, com o zero no canto de cima à esquerda.</summary>
    protected RectTransform Janela(string titulo, int w, int h)
    {
        if (!JanelaAberta) _abriu = Time.time;
        Apagar(ref _janela);
        Navegavel(false);
        _janela = Canto("Janela", .5f, .5f);
        Image veu = Retangulo(_janela, -2000, -2000, 5920, 5080, new Color(0f, 0f, 0f, .6f));
        veu.raycastTarget = true;
        var fora = veu.gameObject.AddComponent<Button>();
        (fora.transition, fora.navigation) = (Selectable.Transition.None, new Navigation { mode = Navigation.Mode.None });
        fora.onClick.AddListener(Fechar);
        _painelJanela = Painel(_janela, 960 - w / 2, 548 - h / 2, w, h).rectTransform;
        (_painelJanela.pivot, _painelJanela.anchoredPosition) = (new Vector2(.5f, .5f), new Vector2(960f, -548f));
        RectTransform dentro = Area(_painelJanela, 56, 56, w - 112, h - 112);
        Escrever(dentro, titulo, 0, 24, 64, _texto);
        Casa(dentro, w - 112 - 72, -10, 76, null, 0, null, Fechar, "Fechar");
        Escrever(dentro, "x", w - 112 - 34, 24, 44, _texto, TextAnchor.MiddleCenter);
        return dentro;
    }

    protected virtual void Fechar()
    {
        Apagar(ref _janela);
        Navegavel(true);
        Focar(null);
    }

    private void Navegavel(bool sim)
    {
        if (_tela == null) return;
        foreach (Selectable s in _tela.GetComponentsInChildren<Selectable>()) s.navigation = new Navigation { mode = sim ? Navigation.Mode.Automatic : Navigation.Mode.None };
    }

    protected static void Apagar(ref RectTransform r)
    {
        if (r != null) { r.gameObject.SetActive(false); Destroy(r.gameObject); }
        r = null;
    }

    protected static string EmFoco => EventSystem.current != null && EventSystem.current.currentSelectedGameObject != null ? EventSystem.current.currentSelectedGameObject.name : null;

    /// <summary>Põe o teclado no botão com este nome ou, se ele não existe, no primeiro que não seja o de fechar.</summary>
    protected void Focar(string nome)
    {
        if (EventSystem.current == null) return;
        RectTransform onde = JanelaAberta ? _janela : _tela;
        var botoes = onde.GetComponentsInChildren<Button>().Where(b => b.interactable && b.navigation.mode != Navigation.Mode.None).ToList();
        Button alvo = botoes.FirstOrDefault(b => b.name == nome) ?? botoes.FirstOrDefault(b => b.name != "Fechar") ?? botoes.FirstOrDefault();
        EventSystem.current.SetSelectedGameObject(alvo != null ? alvo.gameObject : null);
    }

    // ─── Peças ───

    protected static RectTransform Area(Transform pai, float x, float y, float w, float h) => Peca<CanvasRenderer>(pai, "Area", x, y, w, h).GetComponent<RectTransform>();

    protected Image Painel(Transform pai, float x, float y, float w, float h, string peca = "pausa_painel")
    {
        Image i = Peca<Image>(pai, "Painel", x, y, w, h);
        (i.sprite, i.type) = (Desenho(peca + "_" + Raca), Image.Type.Sliced);
        return i;
    }

    /// <summary>Caixa lisa com contorno, para textos dentro das janelas.</summary>
    protected RectTransform Caixa(Transform pai, float x, float y, float w, float h)
    {
        Retangulo(pai, x - 4, y - 4, w + 8, h + 8, _contorno);
        return Retangulo(pai, x, y, w, h, _fundoBarra).rectTransform;
    }

    protected static Button Ligar(Image alvo, string nome, UnityAction acao, bool ligado)
    {
        alvo.name = nome;
        alvo.raycastTarget = true;
        Button b = alvo.gameObject.AddComponent<Button>();
        Color normal = Color.white / 1.3f, apagado = new Color(.42f, .42f, .42f, 1f / 1.3f), apertado = new Color(.55f, .55f, .55f, 1f / 1.3f), aceso = new Color(1f, 1f, 1f, 1f / 1.3f);
        ColorBlock c = b.colors;
        (c.colorMultiplier, c.fadeDuration, c.normalColor, c.highlightedColor, c.selectedColor, c.pressedColor, c.disabledColor) = (1.3f, .05f, normal, aceso, aceso, apertado, apagado);
        (b.colors, b.interactable) = (c, ligado);
        b.onClick.AddListener(() => { if (!Transicao.Ativa) acao(); });
        return b;
    }

    /// <summary>Botão com a moldura da raça. O nome do objeto é o próprio texto.</summary>
    protected Button Botao(Transform pai, string texto, float x, float y, float w, UnityAction acao, string icone = null, float h = 76f, int tamanho = 36, bool ligado = true, bool aEsquerda = false)
    {
        Image fundo = Painel(pai, x, y, w, h, "botao");
        Button b = Ligar(fundo, texto, acao, ligado);
        Text t = Escrever(fundo.transform, texto, 0, Mathf.RoundToInt(h / 2f) - 2, tamanho, ligado ? _texto : _suave * .8f, aEsquerda ? TextAnchor.MiddleLeft : TextAnchor.MiddleCenter);
        float inicio = aEsquerda ? 28f : (w - t.preferredWidth - (icone != null ? 60f : 0f)) / 2f;
        if (icone != null) Icone(fundo.transform, Desenho(icone), inicio, h / 2f - 23f, 46f, 46f);
        t.rectTransform.anchoredPosition += new Vector2(aEsquerda ? inicio + 60f : inicio + (icone != null ? 60f : 0f) + t.preferredWidth / 2f, 0f);
        return b;
    }

    /// <summary>Aba de texto. Devolve onde a próxima começa.</summary>
    protected float Aba(Transform pai, string texto, float x, float y, bool escolhida, UnityAction acao, bool trancada = false)
    {
        Image borda = Retangulo(pai, x - 3, y - 3, 10, 64, escolhida ? Dourado : _contorno), fundo = Retangulo(pai, x, y, 10, 58, escolhida ? _placa : _fundoBarra);
        Text t = Escrever(fundo.transform, texto, trancada ? 58 : 26, 27, 33, trancada ? _suave * .75f : escolhida ? _texto : _suave);
        float w = t.preferredWidth + (trancada ? 84f : 52f);
        if (trancada) Icone(fundo.transform, Desenho("cadeado"), 24, 13, 24, 30);
        borda.rectTransform.sizeDelta = new Vector2(w + 6, 64);
        fundo.rectTransform.sizeDelta = new Vector2(w, 58);
        if (!trancada) Ligar(fundo, texto, acao, true);
        return x + w + 18f;
    }

    /// <summary>Plaquinha com texto (aceita cores no meio). Devolve onde a próxima começa.</summary>
    protected float Ficha(Transform pai, string texto, float x, float y, int tamanho = 28, bool pelaDireita = false)
    {
        Image borda = Retangulo(pai, x, y - 3, 10, tamanho + 21, _contorno), fundo = Retangulo(pai, x, y, 10, tamanho + 15, _placa);
        Text t = Escrever(fundo.transform, texto, 14, Mathf.RoundToInt((tamanho + 15) / 2f) - 2, tamanho, _texto);
        float w = t.preferredWidth + 28f, x0 = pelaDireita ? x - w : x;
        (borda.rectTransform.sizeDelta, borda.rectTransform.anchoredPosition) = (new Vector2(w + 6f, tamanho + 21), new Vector2(x0 - 3f, 3f - y));
        (fundo.rectTransform.sizeDelta, fundo.rectTransform.anchoredPosition) = (new Vector2(w, tamanho + 15), new Vector2(x0, -y));
        return x0 + w + 16f;
    }

    /// <summary>Quadrinho de item, com cor no miolo. Sem ação é só enfeite.</summary>
    protected Image Casa(Transform pai, float x, float y, float lado, Sprite icone, float ladoDoIcone, Color? cor, UnityAction acao = null, string nome = "Casa", bool escolhida = false, bool ligado = true)
    {
        Image i = Peca<Image>(pai, nome, x, y, lado, lado);
        i.sprite = Desenho("casa76_" + Raca);
        i.raycastTarget = false;
        float m = Mathf.Round(lado * .16f);
        if (cor != null) Retangulo(i.transform, m, m, lado - 2 * m, lado - 2 * m, cor.Value);
        if (icone != null)
        {
            Vector2 t = icone.rect.size * (ladoDoIcone / Mathf.Max(icone.rect.width, icone.rect.height)); // no meio, mesmo se não for quadrado
            Icone(i.transform, icone, (lado - t.x) / 2f, (lado - t.y) / 2f, t.x, t.y);
        }
        if (escolhida) Icone(i.transform, Desenho("selecionado_" + Raca), -4, -4, lado + 8, lado + 8);
        if (acao != null) Ligar(i, nome, acao, ligado);
        return i;
    }

    protected static Image Icone(Transform pai, Sprite s, float x, float y, float w, float h)
    {
        Image i = Peca<Image>(pai, "Icone", x, y, w, h);
        (i.sprite, i.preserveAspect, i.raycastTarget) = (s, true, false);
        return i;
    }

    protected static RawImage Foto(Transform pai, string textura, float x, float y, float w, float h, Rect? parte = null)
    {
        RawImage i = Peca<RawImage>(pai, "Foto", x, y, w, h);
        (i.texture, i.uvRect, i.raycastTarget) = (Resources.Load<Texture2D>(textura), parte ?? new Rect(0f, 0f, 1f, 1f), false);
        return i;
    }

    /// <summary>Só o brasão, sem a barra, tirado da placa do castelo.</summary>
    protected static void Brasao(Transform pai, string raca, float x, float y, float w) => Foto(pai, "Hud/castelo_" + raca, x, y, w, w * 1.16f, new Rect(0f, 1f - 155.4f / 162f, 134.3f / 470f, 155.4f / 162f));

    protected static Pincel Animar(Transform pai, string folha, System.Action<Pincel, float> desenho, float w = 1920f, float h = 1080f)
    {
        Pincel p = Peca<Pincel>(pai, "Pincel", 0, 0, w, h);
        (p.Folha, p.Desenho, p.raycastTarget) = (folha == null ? null : Folha.Abrir(folha), desenho, false);
        return p;
    }

    /// <summary>Texto que quebra linha. Devolve a altura usada.</summary>
    protected float Paragrafo(Transform pai, string texto, float x, float y, float w, Color cor, int tamanho = 31, TextAnchor lado = TextAnchor.UpperLeft)
    {
        Text t = Escrever(pai, texto, 0, 0, tamanho, cor, lado);
        t.horizontalOverflow = HorizontalWrapMode.Wrap;
        (t.rectTransform.anchoredPosition, t.rectTransform.sizeDelta) = (new Vector2(x, -y), new Vector2(w, 60f));
        return t.preferredHeight;
    }

    protected Text Contorno(Transform pai, string texto, int x, int y, int tamanho, Color cor) => Escrever(pai, texto, x, y, tamanho, cor, TextAnchor.MiddleRight);

    protected static string Colorir(string texto, Color cor) => $"<color=#{ColorUtility.ToHtmlStringRGB(cor)}>{texto}</color>";
}
