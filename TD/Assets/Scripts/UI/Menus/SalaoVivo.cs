using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>O salão da raça com o chefe se mexendo, tochas, brasas e faíscas. Quadros e tempos em Resources/Menus/anim.txt; tudo em 960x540, mostrado em 2x.</summary>
public class SalaoVivo : MonoBehaviour
{
    private class Luzes { public Vector3[] focos; public Color cor; public Color[] po; public float comeco; }

    // Ordem de TipoRaca. Focos: x, y, raio. Começo: em que ponto da animação a tela abre, em ms.
    private static readonly Luzes[] PorRaca =
    {
        new Luzes { focos = new[] { F(305, 182, 74), F(655, 182, 74) }, cor = C(255, 120, 30), po = new[] { C(255, 138, 30), C(255, 208, 96) }, comeco = 600f },
        new Luzes { focos = new[] { F(57, 185, 56), F(310, 200, 56), F(670, 200, 56) }, cor = C(255, 170, 70), po = new[] { C(224, 191, 133), C(169, 138, 90) }, comeco = 2100f },
        new Luzes { focos = new[] { F(62, 182, 54), F(322, 202, 54), F(692, 202, 54), F(945, 182, 54), F(600, 62, 44), F(615, 335, 46), F(331, 450, 34) }, cor = C(50, 220, 150), po = new[] { C(125, 255, 192), C(178, 240, 112) }, comeco = 700f },
        new Luzes { focos = new[] { F(57, 182, 56), F(306, 204, 56), F(663, 204, 56), F(915, 182, 56), F(480, 366, 64) }, cor = C(255, 130, 40), po = new[] { C(255, 176, 64), C(255, 233, 154) }, comeco = -1f }
    };
    private static readonly (Color cor, int largura, int altura)[] Chama = { (C(168, 40, 10), 11, 46), (C(240, 100, 26), 9, 38), (C(255, 166, 48), 6, 27), (C(255, 240, 160), 3, 14) };

    private readonly Dictionary<string, float[]> _quadros = new Dictionary<string, float[]>();
    private readonly List<(string nome, float ms)> _ordem = new List<(string, float)>();
    private TipoRaca _raca;
    private RawImage _chefe;
    private float _t, _total, _bate;
    private string _agora;

    public string QuadroAtual => _agora;

    private static Vector3 F(float x, float y, float r) => new Vector3(x, y, r);
    private static Color C(int r, int g, int b) => new Color32((byte)r, (byte)g, (byte)b, 255);
    private static float Acaso(float n) { float v = Mathf.Sin(n * 127.1f + 3.7f) * 43758.5f; return v - Mathf.Floor(v); }

    /// <summary>Com desvio negativo, a beirada que sobra à direita repete a parede espelhada.</summary>
    public static SalaoVivo Montar(RectTransform pai, TipoRaca raca, int desvio)
    {
        string nome = raca.ToString().ToLowerInvariant();
        var r = new GameObject("Salao", typeof(RectTransform)).GetComponent<RectTransform>();
        r.SetParent(pai, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(0f, 1f);
        (r.anchoredPosition, r.sizeDelta, r.localScale) = (new Vector2(desvio, 0f), new Vector2(960f, 540f), new Vector3(2f, 2f, 1f));
        var s = r.gameObject.AddComponent<SalaoVivo>();
        s._raca = raca;
        var parede = Resources.Load<Texture2D>($"Menus/{nome}_salao");
        Imagem(r, parede, 0f);
        if (desvio < 0) Imagem(r, parede, 960f).uvRect = new Rect(1f, 0f, -1f, 1f);
        s._chefe = Imagem(r, Resources.Load<Texture2D>($"Menus/{nome}_anim"), 0f);
        foreach (string[] c in Folha.Linhas("anim").Where(c => c[0] == nome))
            if (c[1] == "q") s._quadros[c[2]] = c.Skip(3).Select(Folha.N).ToArray();
            else s._ordem.Add((c[2], Folha.N(c[3])));
        s._total = s._ordem.Sum(o => o.ms);
        s._t = PorRaca[(int)raca].comeco < 0f ? s._total * .6f : PorRaca[(int)raca].comeco;
        var luz = new GameObject("Luzes", typeof(RectTransform)).AddComponent<Pincel>();
        Encaixar(luz.rectTransform, r, 0f);
        luz.raycastTarget = false;
        luz.Desenho = s.Desenhar;
        s.Update();
        return s;
    }

    private static RawImage Imagem(Transform pai, Texture t, float x)
    {
        var i = new GameObject("Imagem", typeof(RectTransform)).AddComponent<RawImage>();
        Encaixar(i.rectTransform, pai, x);
        (i.texture, i.raycastTarget) = (t, false);
        return i;
    }

    private static void Encaixar(RectTransform r, Transform pai, float x)
    {
        r.SetParent(pai, false);
        r.anchorMin = r.anchorMax = r.pivot = new Vector2(0f, 1f);
        (r.anchoredPosition, r.sizeDelta) = (new Vector2(x, 0f), new Vector2(960f, 540f));
    }

    private void Update()
    {
        _t += Time.deltaTime * 1000f;
        _bate += Time.deltaTime;
        float u = _t % _total;
        string agora = _ordem[0].nome;
        foreach (var o in _ordem) { agora = o.nome; if (u < o.ms) break; u -= o.ms; }
        if (agora == _agora) return;
        _agora = agora;
        if ((_raca == TipoRaca.Anao && agora == "d") || (_raca == TipoRaca.Humano && agora == "b")) _bate = 0f;
        _chefe.enabled = _quadros.TryGetValue(agora, out float[] q);
        if (!_chefe.enabled) return; // "a" é o próprio salão
        float w = _chefe.texture.width, h = _chefe.texture.height;
        _chefe.uvRect = new Rect(0f, 1f - (q[0] + q[2]) / h, q[1] / w, q[2] / h);
        (_chefe.rectTransform.anchoredPosition, _chefe.rectTransform.sizeDelta) = (new Vector2(q[3], -q[4]), new Vector2(q[1], q[2]));
    }

    private void Desenhar(Pincel g, float t)
    {
        Luzes q = PorRaca[(int)_raca];
        bool goblin = _raca == TipoRaca.Goblin, anao = _raca == TipoRaca.Anao;
        float alto = !anao ? 0f : _agora == "l1" ? 4f : _agora == "l2" ? 14f : _agora == "l3" ? 24f : _agora == "l4" ? 30f : _agora == "l5" ? 27f : 0f;
        if (goblin) for (int n = 0; n < 2; n++) Fogueira(g, q.focos[n], (int)(t * 10f) + n * 5);
        for (int n = 0; n < q.focos.Length; n++)
        {
            float x = q.focos[n].x, y = q.focos[n].y, v = .72f + .28f * Acaso(Mathf.Floor(t * (_raca == TipoRaca.Elfo ? 2.5f : 8f)) + n * 31);
            bool forja = anao && n == 4;
            if (forja) { v += Mathf.Max(0f, 1.6f - _bate * 6f); x -= alto * .4f; y -= alto; }
            Color cor = q.cor;
            cor.a = .02f * v; // o projeto mistura cores em espaço linear: mais que isto vira um disco
            foreach (float e in new[] { 1f, .84f, .68f, .52f, .36f })
            {
                int raio = Mathf.RoundToInt(q.focos[n].z * e * (.94f + .06f * v));
                for (int j = -raio; j <= raio; j += 2) { float w = Mathf.Round(Mathf.Sqrt(raio * raio - j * j) / 2f) * 2f; g.Ret(x - w, y + j, w * 2f, 2f, cor); }
            }
        }
        if (anao) Forja(g, t, alto);
        for (int n = 0; n < 44; n++)
        {
            float v = .05f + Acaso(n) * .07f, x, y;
            int foco = goblin ? n % 2 : anao && n % 2 == 1 ? 4 : -1;
            float s = t * v * (foco >= 0 ? 5f : 1f) + Acaso(n + 90), u = s % 1f, c = Mathf.Floor(s);
            if (foco < 0) { x = Acaso(n * 3 + c) * 960f + Mathf.Sin(t * .7f + n) * 14f; y = 540f - u * 520f; }
            else if (anao) { x = q.focos[4].x + (Acaso(n * 7 + c) - .5f) * 150f * u; y = q.focos[4].y - 70f * u * (1f + Acaso(n + c)) + 130f * u * u; }
            else { x = q.focos[foco].x + Mathf.Sin(u * 7f + n) * 12f + (Acaso(n + c) - .5f) * 20f; y = q.focos[foco].y - 10f - u * 110f; }
            if (u > .86f && (int)(t * 12f + n) % 2 == 1) continue;
            float z = _raca == TipoRaca.Elfo && n % 3 == 0 ? 2f : 1f;
            g.Ret(Mathf.Round(x), Mathf.Round(y), z, z, q.po[n % 2]);
        }
    }

    private static void Fogueira(Pincel g, Vector3 foco, int f)
    {
        for (int m = 0; m < Chama.Length; m++)
        {
            int h = Chama[m].altura + Mathf.RoundToInt(Acaso(f + m) * 7f);
            for (int j = 0; j < h; j++)
            {
                float u = j / (float)h, l = Mathf.Round(Chama[m].largura * Mathf.Sqrt(1f - u) * (.62f + .6f * Mathf.Sin(Mathf.Min(1f, u * 2.2f + .3f) * 1.57f) - .2f));
                g.Ret(foco.x - l + Mathf.Round(Mathf.Sin(j * .32f - f * .9f) * u * 3.4f), foco.y + 20f - j, l * 2f, 1f, Chama[m].cor);
            }
        }
    }

    private void Forja(Pincel g, float t, float alto)
    {
        void Faisca(float x, float y, float z, Color c) => g.Ret(Mathf.Round(x), Mathf.Round(y), z, z, c);
        if (_bate < .6f)
            for (int n = 0; n < 18; n++)
            {
                float vida = .25f + Acaso(n * 3) * .35f, l = n % 2 == 1 ? 1f : -1f;
                if (_bate <= vida) Faisca(478f + l * 18f + l * (20f + Acaso(n) * 110f) * _bate, 364f - (40f + Acaso(n * 5) * 90f) * _bate + 300f * _bate * _bate, n % 3 != 0 ? 1f : 2f, _bate < vida * .5f ? Chama[3].cor : C(255, 176, 48));
            }
        if (alto <= 0f) return;
        for (int n = 0; n < 9; n++) // brasas que caem da barra quente
        {
            float s = t * (.9f + Acaso(n) * .5f) + Acaso(n + 40), u = s % 1f, r = Acaso(n * 7 + Mathf.Floor(s) * 3f), y = 338f + 96f * u * u;
            if (u <= .62f && r <= .7f && y < 374f) Faisca(432f + r * 75f + Mathf.Sin(u * 5f + n) * 2f, y, n % 3 != 0 ? 1f : 2f, u < .25f ? Chama[3].cor : u < .45f ? C(255, 176, 48) : C(232, 88, 26));
        }
    }
}
