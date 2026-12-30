using System.Collections;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

public class NotificacaoToastUI : MonoBehaviour
{
    public static NotificacaoToastUI Instance { get; private set; }

    [SerializeField] private CanvasGroup canvasGroup;
    [SerializeField] private TextMeshProUGUI texto;
    [SerializeField] private float duracaoVisivel = 3.5f;
    [SerializeField] private float duracaoFade = 0.35f;

    [Header("Posicionamento responsivo")]
    [Tooltip("Offset vertical em relacao ao topo da tela (valor negativo = abaixo do topo).")]
    [SerializeField] private float offsetVerticalTopo = -60f;

    // Em relação à altura da tela: logo abaixo da barra de cima da HUD.
    private const float Topo = 0.15f, Letra = 0.034f;

    private readonly System.Collections.Generic.Queue<string> fila = new();
    private Coroutine rotina;
    private RectTransform _rt;

    private void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            _rt = GetComponent<RectTransform>();
            Vestir();
            GarantirAnchorTopo();
            if (canvasGroup != null)
                canvasGroup.alpha = 0f;
            if (texto != null)
                texto.gameObject.SetActive(false);
        }
        else if (Instance != this)
        {
            Destroy(gameObject);
        }
    }

    private void OnDestroy()
    {
        if (Instance == this)
            Instance = null;
        UIResponsividadeManager.OnLayoutAtualizado -= GarantirAnchorTopo;
    }

    private void Start()
    {
        UIResponsividadeManager.OnLayoutAtualizado += GarantirAnchorTopo;
    }

    /// <summary>Mesma letra e mesma placa escura do resto da HUD.</summary>
    private void Vestir()
    {
        if (texto == null) return;
        texto.font = TMP_FontAsset.CreateFontAsset(Resources.Load<Font>("Hud/Fonte/Jersey10"));
        (texto.color, texto.alignment, texto.textWrappingMode) = (new Color32(255, 236, 200, 255), TextAlignmentOptions.Center, TextWrappingModes.NoWrap);
        Image placa = gameObject.AddComponent<Image>();
        (placa.color, placa.raycastTarget) = (new Color32(28, 20, 24, 235), false);
        Outline borda = gameObject.AddComponent<Outline>();
        (borda.effectColor, borda.effectDistance) = (new Color32(214, 160, 84, 255), new Vector2(2f, 2f));
    }

    /// <summary>
    /// Garante que o toast esteja sempre ancorado ao topo central da tela,
    /// independente de como o RectTransform foi configurado no editor.
    /// </summary>
    private void GarantirAnchorTopo()
    {
        if (_rt == null) return;
        _rt.anchorMin        = new Vector2(0.5f, 1f);
        _rt.anchorMax        = new Vector2(0.5f, 1f);
        _rt.pivot            = new Vector2(0.5f, 1f);
        float altura = GetComponentInParent<Canvas>() is Canvas c && c != null ? ((RectTransform)c.rootCanvas.transform).rect.height : 0f;
        _rt.anchoredPosition = new Vector2(0f, Mathf.Min(offsetVerticalTopo, -altura * Topo));
        if (texto == null || altura <= 0f) return;
        texto.fontSize = altura * Letra;
        _rt.sizeDelta = texto.GetPreferredValues(texto.text) + new Vector2(altura * 0.04f, altura * 0.015f);
    }

    public void Mostrar(string mensagem)
    {
        if (texto == null || canvasGroup == null)
            return;
        fila.Enqueue(mensagem); // um aviso espera o outro: a runa não some atrás da criatura descoberta
        rotina ??= StartCoroutine(AnimarFila());
    }

    private void OnDisable() => rotina = null;

    private IEnumerator AnimarFila()
    {
        while (fila.TryDequeue(out string mensagem))
        {
            texto.text = mensagem;
            GarantirAnchorTopo();
            yield return AnimarToast();
        }
        rotina = null;
    }

    private IEnumerator AnimarToast()
    {
        texto.gameObject.SetActive(true);
        float t = 0f;
        while (t < duracaoFade)
        {
            t += Time.unscaledDeltaTime;
            canvasGroup.alpha = Mathf.Clamp01(t / duracaoFade);
            yield return null;
        }
        canvasGroup.alpha = 1f;
        yield return new WaitForSecondsRealtime(duracaoVisivel);
        t = 0f;
        while (t < duracaoFade)
        {
            t += Time.unscaledDeltaTime;
            canvasGroup.alpha = 1f - Mathf.Clamp01(t / duracaoFade);
            yield return null;
        }
        canvasGroup.alpha = 0f;
        texto.gameObject.SetActive(false);
    }
}
