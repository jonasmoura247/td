using System.Collections;
using TMPro;
using UnityEngine;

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

    private readonly System.Collections.Generic.Queue<string> fila = new();
    private Coroutine rotina;
    private RectTransform _rt;

    private void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            _rt = GetComponent<RectTransform>();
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
        _rt.anchoredPosition = new Vector2(0f, offsetVerticalTopo);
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
