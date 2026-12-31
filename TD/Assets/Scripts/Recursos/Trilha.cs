using System.Collections.Generic;
using UnityEngine;

/// <summary>
/// Por onde o trabalhador anda: dá a volta em pedra, cerca, casa, castelo, mina, lago e penhasco, e cruza o rio pela ponte.
/// O mapa é medido uma vez, em quadrados de 1 unidade. Enfeite é caro, não proibido: num lugar todo cercado ele ainda acha saída.
/// </summary>
public class Trilha : MonoBehaviour
{
    private const int Livre = 1, Enfeite = 15, Fechado = 1000;
    private const float Corpo = 0.45f;
    private static readonly Vector2 TamanhoPadrao = new Vector2(60f, 33.75f), MeioCastelo = new Vector2(10.6f, 5.3f); // o castelo é um losango fechado, com a folga do corpo de quem passa

    private static Trilha _atual;

    private int[] _peso;
    private int _largura, _altura;
    private Vector2 _canto;

    /// <summary>Pontos até o destino, com ele no fim e sem o lugar de onde sai.</summary>
    public static List<Vector2> Achar(Vector2 de, Vector2 ate)
    {
        if (_atual == null)
        {
            _atual = new GameObject("Trilha").AddComponent<Trilha>();
            _atual.Medir();
        }
        return _atual.Buscar(de, ate);
    }

    /// <summary>O caminho reto entre os dois pontos não esbarra em nada.</summary>
    public static bool Limpo(Vector2 a, Vector2 b) => _atual == null || _atual.Reto(a, b);

    private void Medir()
    {
        var mapa = FindFirstObjectByType<MapaDaFase>();
        Vector2 tamanho = mapa != null ? mapa.tamanho : TamanhoPadrao;
        (_largura, _altura, _canto) = (Mathf.CeilToInt(tamanho.x), Mathf.CeilToInt(tamanho.y), -tamanho / 2f);
        _peso = new int[_largura * _altura];

        GameObject castelo = GameObject.FindWithTag("Castelo");
        MinaDeOuro[] minas = FindObjectsByType<MinaDeOuro>(FindObjectsSortMode.None);
        var proibido = GameObject.Find("SemConstrucao");
        PolygonCollider2D[] formas = proibido != null ? proibido.GetComponents<PolygonCollider2D>() : new PolygonCollider2D[0];
        for (int i = 0; i < _peso.Length; i++)
        {
            Vector2 p = Centro(i), c = castelo != null ? p - (Vector2)castelo.transform.position : Vector2.positiveInfinity;
            bool fechado = Mathf.Abs(c.x) / MeioCastelo.x + Mathf.Abs(c.y) / MeioCastelo.y < 1f || Rio.Molhado(p) || Lago.Molhado(p)
                || System.Array.Exists(minas, m => new Rect(m.Pedra.position - Vector2.one * Corpo, m.Pedra.size + 2f * Corpo * Vector2.one).Contains(p)) || System.Array.Exists(formas, f => f.OverlapPoint(p));
            _peso[i] = fechado ? Fechado : Livre;
        }

        foreach (CenarioAnimado cenario in FindObjectsByType<CenarioAnimado>(FindObjectsSortMode.None))
            foreach (SpriteRenderer peca in cenario.GetComponentsInChildren<SpriteRenderer>())
                if (peca.transform != cenario.transform && peca.GetComponent<FogoAnimado>() == null) Encarecer(peca.transform.position, peca.bounds.extents.x);
        foreach (ArvoreDeCorte a in FindObjectsByType<ArvoreDeCorte>(FindObjectsSortMode.None)) Encarecer(a.transform.position, 0.4f);
    }

    // O pé da peça: a largura do desenho e meio passo de fundo.
    private void Encarecer(Vector2 pe, float meiaLargura)
    {
        for (float x = -meiaLargura; ; x = Mathf.Min(x + 0.5f, meiaLargura))
        {
            int i = Casa(pe + Vector2.right * x);
            _peso[i] = Mathf.Max(_peso[i], Enfeite);
            if (x >= meiaLargura) return;
        }
    }

    private Vector2 Centro(int i) => _canto + new Vector2(i % _largura + 0.5f, i / _largura + 0.5f);

    private int Casa(Vector2 p)
    {
        Vector2 q = p - _canto;
        return Mathf.Clamp((int)q.y, 0, _altura - 1) * _largura + Mathf.Clamp((int)q.x, 0, _largura - 1);
    }

    private List<Vector2> Buscar(Vector2 de, Vector2 ate)
    {
        int inicio = Casa(de), fim = Casa(ate);
        var custo = new float[_peso.Length];
        var veio = new int[_peso.Length];
        for (int i = 0; i < custo.Length; i++) (custo[i], veio[i]) = (float.MaxValue, -1);
        custo[inicio] = 0f;
        var fila = new SortedSet<(float total, int casa)> { (0f, inicio) };
        while (fila.Count > 0)
        {
            var menor = fila.Min;
            fila.Remove(menor);
            int casa = menor.casa, cx = casa % _largura, cy = casa / _largura;
            if (casa == fim) break;
            for (int dy = -1; dy <= 1; dy++)
                for (int dx = -1; dx <= 1; dx++)
                {
                    int x = cx + dx, y = cy + dy, viz = y * _largura + x;
                    if (dx == 0 && dy == 0 || x < 0 || y < 0 || x >= _largura || y >= _altura) continue;
                    int peso = viz == fim ? Livre : _peso[viz];
                    if (dx != 0 && dy != 0) peso = Mathf.Max(peso, _peso[cy * _largura + x], _peso[y * _largura + cx]); // não raspa na quina
                    float novo = custo[casa] + peso * (dx != 0 && dy != 0 ? 1.4142f : 1f);
                    if (novo >= custo[viz]) continue;
                    fila.Remove((custo[viz] + Falta(viz, fim), viz));
                    (custo[viz], veio[viz]) = (novo, casa);
                    fila.Add((novo + Falta(viz, fim), viz));
                }
        }

        var casas = new List<Vector2>();
        for (int i = veio[fim]; i != -1 && i != inicio; i = veio[i]) casas.Add(Centro(i));
        casas.Reverse();
        casas.Add(ate);

        // Estica a linha: só fica o ponto em que é preciso virar.
        var caminho = new List<Vector2>();
        Vector2 aqui = de;
        for (int i = 0; i < casas.Count; i++)
            if (i == casas.Count - 1 || !Reto(aqui, casas[i + 1])) caminho.Add(aqui = casas[i]);
        return caminho;
    }

    private float Falta(int a, int b) => Vector2.Distance(Centro(a), Centro(b));

    private bool Reto(Vector2 a, Vector2 b)
    {
        int passos = Mathf.CeilToInt(Vector2.Distance(a, b) / 0.3f), saida = Casa(a), chegada = Casa(b);
        for (int i = 1; i < passos; i++)
        {
            int casa = Casa(Vector2.Lerp(a, b, (float)i / passos));
            if (_peso[casa] > Livre && casa != saida && casa != chegada) return false;
        }
        return true;
    }
}
