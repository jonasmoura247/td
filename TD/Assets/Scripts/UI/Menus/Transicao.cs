using UnityEngine;
using UnityEngine.UI;

/// <summary>Quadradinhos escuros cobrem a tela, a troca acontece por baixo e eles saem. Atravessa a troca de cena.</summary>
public class Transicao : MonoBehaviour
{
    private const float Cobrir = .42f;

    private static Transicao _atual;
    public static bool Ativa => _atual != null;

    private System.Action _troca;
    private float _t;

    public static void Para(System.Action troca)
    {
        if (Ativa) return;
        var go = new GameObject("Transicao", typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster));
        DontDestroyOnLoad(go);
        var c = go.GetComponent<Canvas>();
        (c.renderMode, c.sortingOrder) = (RenderMode.ScreenSpaceOverlay, 30000);
        var escala = go.GetComponent<CanvasScaler>();
        (escala.uiScaleMode, escala.referenceResolution, escala.screenMatchMode) = (CanvasScaler.ScaleMode.ScaleWithScreenSize, new Vector2(1920f, 1080f), CanvasScaler.ScreenMatchMode.Expand);
        _atual = go.AddComponent<Transicao>();
        _atual._troca = troca;
        var p = new GameObject("Quadradinhos", typeof(RectTransform)).AddComponent<Pincel>(); // segura os cliques enquanto cobre
        p.transform.SetParent(go.transform, false);
        var r = p.rectTransform;
        (r.anchorMin, r.anchorMax, r.pivot, r.sizeDelta) = (new Vector2(.5f, .5f), new Vector2(.5f, .5f), new Vector2(0f, 1f), new Vector2(3200f, 2000f));
        r.anchoredPosition = new Vector2(-1600f, 1000f);
        p.Desenho = _atual.Desenhar;
    }

    private void Desenhar(Pincel g, float _)
    {
        float u = _t / Cobrir, f = u < 1f ? u : 2.15f - u;
        for (int y = 0; y < 34; y++)
            for (int x = 0; x < 54; x++)
                if (f * 1.5f > (x * 7 + y * 13) % 16 / 16f * .5f + (Mathf.Clamp01((x - 11) / 32f) + Mathf.Clamp01((y - 8) / 18f)) / 2f * .95f)
                    g.Ret(x * 60f - 20f, y * 60f - 20f, 60f, 60f, new Color(.043f, .024f, .063f));
    }

    private void Update()
    {
        _t += Mathf.Min(.05f, Time.timeScale > 0f ? Time.deltaTime : Time.unscaledDeltaTime);
        if (_t >= Cobrir && _troca != null)
        {
            System.Action a = _troca;
            _troca = null;
            a();
        }
        if (_t >= Cobrir * 2.15f) { _atual = null; Destroy(gameObject); }
    }

    private void OnDestroy() { if (_atual == this) _atual = null; }
}
