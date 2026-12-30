using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Avisos na borda da tela: inimigos que estão no mapa mas fora da vista, e castelo apanhando longe da câmera. Clicar leva a câmera até lá.</summary>
public partial class HudPartida
{
    private const int MaxAvisos = 4;
    private const float Juntar = 190f, TempoDoAlarme = 3f;
    // Até onde o aviso chega em cada lado, para não ficar em cima da HUD.
    private const float Lado = 74f, Topo = 200f, Base = 270f;

    private class Aviso
    {
        public RectTransform raiz, seta;
        public Image miolo, icone;
        public Text quantos, castelo;
        public Vector2 onde, mapa;
        public int n;
    }

    private readonly List<Aviso> _avisos = new List<Aviso>();
    private CameraResponsiva _olho;
    private float _apanhou = -99f;

    public int AvisosNaBorda => _avisos.Count(a => a.raiz.gameObject.activeSelf);

    private void MontarAvisos()
    {
        _olho = FindFirstObjectByType<CameraResponsiva>();
        for (int i = 0; i <= MaxAvisos; i++) // o último é o do castelo
        {
            var a = new Aviso { raiz = Canto("AvisoBorda" + i, 0.5f, 0.5f) };
            a.raiz.SetAsFirstSibling(); // embaixo do resto da HUD
            a.raiz.sizeDelta = new Vector2(76f, 76f);
            a.seta = new GameObject("Seta", typeof(RectTransform)).GetComponent<RectTransform>();
            a.seta.SetParent(a.raiz, false);
            a.seta.sizeDelta = Vector2.zero;
            for (int k = 0; k < 7; k++) Retangulo(a.seta, 40 + k * 4, -28 + k * 4, 4, 56 - k * 8, _contorno);
            for (int k = 0; k < 6; k++) Retangulo(a.seta, 40 + k * 4, -24 + k * 4, 4, 48 - k * 8, Dourado);
            if (i < MaxAvisos)
            {
                Figura(a.raiz, "casa76", 38, 38, true);
                a.miolo = Figura(a.raiz, "miolo76", 38, 38, true);
                a.icone = Figura(a.raiz, "Orc_41", 38, 38);
                a.quantos = Escrever(a.raiz, "", 74, 70, 28, _texto, TextAnchor.MiddleRight);
            }
            else
            {
                Retangulo(a.raiz, -34, 10, 144, 56, _contorno);
                a.miolo = Retangulo(a.raiz, -30, 14, 136, 48, SemOuro);
                a.castelo = Escrever(a.raiz, "Castelo!", 38, 38, 34, Color.white, TextAnchor.MiddleCenter);
            }
            Aviso este = a;
            Clicavel(a.raiz, "IrAteAviso" + i, 38, 38, 76, a.miolo, () => { if (_olho != null) _olho.Olhar(este.mapa); });
            a.raiz.gameObject.SetActive(false);
            _avisos.Add(a);
        }
    }

    private void LateUpdate()
    {
        // A câmera anda com o menu aberto, e a tropa também.
        if (TorreEscolhida != null) PosicionarMenu(_menuTorre, TorreEscolhida.GetComponent<SpriteRenderer>().bounds);
        if (TropaEscolhida != null) PosicionarMenu(_menuTropa, new Bounds(TropaEscolhida.transform.position + Vector3.up * AlturaDoPeito, new Vector3(1f, 2.4f)));
        AtualizarAvisos();
    }

    private void AtualizarAvisos()
    {
        Camera cam = Camera.main;
        if (cam == null || _olho == null || _avisos.Count == 0) return;

        int usados = 0;
        if (_ondas != null && _castelo != null)
        {
            Vector2 castelo = _castelo.transform.position;
            // Quem está mais perto do castelo dá o desenho e o lugar do aviso; os vizinhos só somam.
            foreach (GameObject g in _ondas.InimigosVivos.Where(g => g != null && ForaDaVista(cam, g.transform.position)).OrderBy(g => ((Vector2)g.transform.position - castelo).sqrMagnitude))
            {
                Vector2 p = g.transform.position, borda = NaBorda(cam, p);
                Aviso perto = _avisos.Take(usados).OrderBy(a => (a.onde - borda).sqrMagnitude).FirstOrDefault();
                if (perto != null && (usados == MaxAvisos || (perto.onde - borda).magnitude < Juntar)) { perto.n++; continue; }
                Aviso novo = _avisos[usados++];
                (novo.onde, novo.mapa, novo.n) = (borda, p, 1);
                string simbolo = SimboloDe(g.name) ?? "Orc";
                if (novo.icone.sprite.name != simbolo + "_41")
                {
                    novo.icone.sprite = Desenho(simbolo + "_41");
                    novo.icone.SetNativeSize();
                }
                novo.miolo.color = CorDoFundo(simbolo);
            }
        }
        for (int i = 0; i < MaxAvisos; i++)
        {
            Aviso a = _avisos[i];
            a.raiz.gameObject.SetActive(i < usados);
            if (i >= usados) continue;
            Trocar(a.quantos, "x" + a.n);
            Por(cam, a);
        }

        Aviso alarme = _avisos[MaxAvisos];
        bool soa = _castelo != null && Time.time - _apanhou < TempoDoAlarme && ForaDaVista(cam, _castelo.transform.position);
        alarme.raiz.gameObject.SetActive(soa);
        if (!soa) return;
        alarme.mapa = _castelo.transform.position;
        alarme.onde = NaBorda(cam, alarme.mapa);
        alarme.miolo.color = Time.time % 0.5f < 0.25f ? Cor("#c8322c") : Cor("#7a2420");
        Por(cam, alarme);
    }

    // Só conta quem já entrou no mapa.
    private bool ForaDaVista(Camera cam, Vector2 p)
    {
        Vector3 v = cam.WorldToViewportPoint(p);
        return _olho.Limites.Contains(p) && (v.x < 0f || v.x > 1f || v.y < 0f || v.y > 1f);
    }

    private Vector2 NaBorda(Camera cam, Vector2 p) => NaBorda(cam.WorldToViewportPoint(p), ((RectTransform)transform).rect.size);

    /// <summary>Ponto da borda útil na direção de quem está fora; vista de 0 a 1, resposta em pixels da HUD a partir do centro.</summary>
    public static Vector2 NaBorda(Vector2 vista, Vector2 tela)
        => new Vector2(Mathf.Clamp((vista.x - 0.5f) * tela.x, Lado - tela.x / 2f, tela.x / 2f - Lado), Mathf.Clamp((vista.y - 0.5f) * tela.y, Base - tela.y / 2f, tela.y / 2f - Topo));

    private static void Por(Camera cam, Aviso a)
    {
        if (a.castelo != null) // a placa é mais larga que o quadrinho
        {
            float limite = ((RectTransform)a.raiz.parent).rect.width / 2f - Lado - 34f;
            a.onde.x = Mathf.Clamp(a.onde.x, -limite, limite);
        }
        a.raiz.anchoredPosition = new Vector2(Mathf.Round(a.onde.x), Mathf.Round(a.onde.y));
        Vector3 v = cam.WorldToViewportPoint(a.mapa);
        // A seta aponta reto para o lado mais distante, sem girar o pixel.
        float x = v.x < 0f ? v.x : Mathf.Max(0f, v.x - 1f), y = v.y < 0f ? v.y : Mathf.Max(0f, v.y - 1f);
        float giro = Mathf.Abs(x) >= Mathf.Abs(y) ? (x < 0f ? 180f : 0f) : (y < 0f ? 270f : 90f);
        a.seta.localEulerAngles = new Vector3(0f, 0f, giro);
        a.seta.localPosition = a.castelo != null && (giro == 0f || giro == 180f) ? new Vector3(giro == 0f ? 34f : -34f, 0f) : Vector3.zero;
    }
}
