using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>
/// Base das telas em pixel art: cores e molduras da raça e as peças que montam a tela por código.
/// As imagens vêm prontas de Resources/Hud e Resources/Menus, em pixels de 1920x1080.
/// </summary>
public abstract class TelaPixel : MonoBehaviour
{
    protected static readonly Vector2 Tela = new Vector2(1920f, 1080f);
    protected static readonly Color Dourado = Cor("#ffd968"), SemOuro = Cor("#ff7a6a"), Verde = Cor("#5cc23c"), Roxo = Cor("#9a6ae0");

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
        ("ElfoLenhador", "ElfoLenhador"), ("Lenhador", "Lenhador"),
        ("BossGoblin", "ChefeGoblin"), ("ChefeGoblin", "ChefeGoblin"), ("Lanceiro", "GoblinLanceiro"), ("GoblinFeiticeir", "GoblinFeiticeiro"), ("GoblinGuerreir", "GoblinGuerreiro"), ("GoblinMineir", "GoblinMineiro"),
        ("HumanoArqueir", "HumanoArqueiro"), ("HumanoFeiticeir", "HumanoFeiticeiro"), ("HumanoGuerreir", "HumanoGuerreiro"), ("HumanoMineir", "HumanoMineiro"),
        ("ElfoAssassin", "ElfoAssassino"), ("ElfoMag", "ElfoMago"), ("ElfoMineir", "ElfoMineiro"), ("AnaoMineir", "AnaoMineiro"), ("AnaoMag", "AnaoMago"), ("AnaoBucaneir", "AnaoBucaneiro"), ("Anao", "AnaoGuerreiro"),
        ("Lanceira", "torre_besta"), ("TorreRaio", "torre_raio"), ("TorreGelo", "torre_gelo"), ("TorreVento", "torre_vento"), ("TorreOleo", "torre_oleo"), ("TorreGoblinFogo", "torre_fogo"), ("TorreGoblinVeneno", "torre_veneno"),
        ("Pirata", "Pirata"), ("Orc", "Orc"), ("Lobo", "Lobo"), ("Rato", "Rato"), ("Tigre", "Tigre"), ("Minotauro", "Minotauro"), ("Esqueleto", "Esqueleto"), ("Aranha", "Aranha"), ("Formiga", "Formiga"),
        ("Zumbi", "Zumbi"), ("Golem", "Golem"), ("Harpia", "Harpia"), ("Ogr", "Ogro"), ("Amazon", "Amazona"), ("Espantalho", "Espantalho"), ("Fada", "Fada"), ("Goblin", "Goblin")
    };

    protected int _raca;
    protected Color _texto, _suave, _contorno, _fundoBarra, _placa;
    private Font _fonte;

    protected void VestirRaca(TipoRaca raca)
    {
        _raca = (int)raca;
        string[] t = Temas[_raca];
        (_texto, _suave, _contorno, _fundoBarra, _placa) = (Cor(t[0]), Cor(t[1]), Cor(t[2]), Cor(t[3]), Cor(t[4]));
        _fonte = Resources.Load<Font>("Hud/Fonte/Jersey10");
    }

    protected static Sprite Desenho(string arquivo)
    {
        Sprite s = Resources.Load<Sprite>("Hud/" + arquivo);
        if (s == null) s = Resources.Load<Sprite>("Menus/" + arquivo);
        if (s != null) return s;
        Debug.LogError("[TelaPixel] Falta a imagem " + arquivo);
        return Resources.Load<Sprite>("Hud/cadeado");
    }

    /// <summary>Nome do desenho na HUD. As criaturas mais novas usam o próprio nome: "MobDragao" é "Dragao".</summary>
    public static string SimboloDe(string prefab)
    {
        string nome = prefab.StartsWith("Mob") ? prefab[3..].Replace("(Clone)", "").Trim() : null;
        if (ComposicaoDaOnda.ChefesDeRaca.Contains(nome) || ComposicaoDaOnda.Chefes.Values.Any(c => c.Contains(nome))) return nome; // "MobLoboAlfa" não é um Lobo
        return Simbolos.FirstOrDefault(s => prefab.Contains(s.trecho)).simbolo ?? nome;
    }

    protected static string SimboloDaReliquia(string id) => id == ReliquiaIds.OlhoQueNadaVe ? "reliq_olho" : id == ReliquiaIds.CarvaoEnxofreSalitre ? "reliq_carvao" : id == ReliquiaIds.BussolaVerme ? "reliq_bussola" : null;

    protected static Color Cor(string hex) => ColorUtility.TryParseHtmlString(hex, out Color c) ? c : Color.magenta;

    protected static Color CorDoFundo(string simbolo)
    {
        if (simbolo == "Goblin" || simbolo == "ChefeGoblin") return Cor("#7a5038"); // verde sumiria no verde
        if (simbolo.StartsWith("torre_")) return Cor("#56607c");
        if (simbolo.StartsWith("Goblin")) return Cor("#4c6a3c");
        if (simbolo.StartsWith("Humano")) return Cor("#4a689c");
        if (simbolo.StartsWith("Elfo")) return Cor("#2f7468");
        if (simbolo.StartsWith("Anao")) return Cor("#4a5266");
        return Cor("#8a78a4");
    }

    // ─── Peças. Coordenadas em pixels de 1920x1080, com o zero no canto de cima à esquerda. ───

    protected RectTransform Canto(string nome, float x, float y)
    {
        var r = new GameObject(nome, typeof(RectTransform)).GetComponent<RectTransform>();
        r.SetParent(transform, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(x, y);
        r.sizeDelta = Tela;
        return r;
    }

    protected static void Esticar(RectTransform r, Transform pai)
    {
        r.SetParent(pai, false);
        (r.anchorMin, r.anchorMax, r.offsetMin, r.offsetMax) = (Vector2.zero, Vector2.one, Vector2.zero, Vector2.zero);
    }

    protected static T Peca<T>(Transform pai, string nome, float x, float y, float w, float h) where T : Component
    {
        var go = new GameObject(nome, typeof(RectTransform));
        var r = (RectTransform)go.transform;
        r.SetParent(pai, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(0f, 1f);
        r.anchoredPosition = new Vector2(x, -y);
        r.sizeDelta = new Vector2(w, h);
        return go.AddComponent<T>();
    }

    protected void Moldura(Transform pai, string nome, int x, int y)
    {
        Image i = Figura(pai, nome, 0, 0, true);
        i.rectTransform.anchoredPosition = new Vector2(x, -y);
        i.raycastTarget = true; // não deixa colocar tropa embaixo da HUD
    }

    protected Image Figura(Transform pai, string nome, int cx, int cy, bool daRaca = false)
    {
        string arquivo = daRaca ? nome + "_" + ((TipoRaca)_raca).ToString().ToLowerInvariant() : nome;
        Sprite s = Desenho(arquivo);
        Vector2 t = s.rect.size;
        Image i = Peca<Image>(pai, nome, Mathf.Floor(cx - t.x / 2f), Mathf.Floor(cy - t.y / 2f), t.x, t.y);
        i.sprite = s;
        i.raycastTarget = false;
        return i;
    }

    protected static Image Retangulo(Transform pai, float x, float y, float w, float h, Color cor)
    {
        Image i = Peca<Image>(pai, "Retangulo", x, y, w, h);
        i.color = cor;
        i.raycastTarget = false;
        return i;
    }

    protected RectTransform Barra(Transform pai, int x, int y, int w, int h, Color cor)
    {
        Retangulo(pai, x - 2, y - 2, w + 4, h + 4, _contorno);
        Retangulo(pai, x, y, w, h, _fundoBarra);
        Image cheia = Retangulo(pai, x, y, w, h, cor);
        RectTransform luz = Retangulo(cheia.transform, 0, 0, 0, Mathf.Max(2, h / 3), Color.Lerp(cor, Color.white, 0.35f)).rectTransform;
        (luz.anchorMax, luz.sizeDelta) = (Vector2.one, new Vector2(0f, luz.sizeDelta.y));
        return cheia.rectTransform;
    }

    protected static void Encher(RectTransform barra, float largura, float parte) => barra.sizeDelta = new Vector2(Mathf.Round(largura * Mathf.Clamp01(parte)), barra.sizeDelta.y);

    protected Text Escrever(Transform pai, string texto, int x, int y, int tamanho, Color cor, TextAnchor lado = TextAnchor.MiddleLeft, bool contorno = true)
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

    protected static Button Clicavel(Transform pai, string nome, int cx, int cy, int lado, Image alvo, UnityEngine.Events.UnityAction acao)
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
