using System.Linq;
using UnityEngine;

/// <summary>
/// Rio que corta o mapa e só se atravessa pelas pontes. As margens são colisores sólidos;
/// quem anda pergunta aqui por onde ir. Voadores passam por cima.
/// </summary>
public class Rio : MonoBehaviour
{
    public const float MeiaLargura = 1.7f;
    private const float MeiaPonte = 1.6f;

    [SerializeField] private Vector2[] linha;
    [Tooltip("Duas pontas por ponte, uma em cada margem.")]
    [SerializeField] private Vector2[] pontas;

    private static Rio _atual;

    private void OnEnable() => _atual = this;
    private void OnDisable() { if (_atual == this) _atual = null; }

    /// <summary>Próximo lugar para onde andar: o próprio destino, a ponte se ele está na outra margem, ou a beira do lago que está no caminho.</summary>
    public static Vector2 Caminho(Vector2 de, Vector2 ate) => Lago.Contornar(de, _atual != null ? _atual.Desviar(de, ate) : ate);

    /// <summary>Dentro da água, fora das pontes.</summary>
    public static bool Molhado(Vector2 p)
    {
        if (_atual == null || _atual.linha == null) return false;
        Vector2[] l = _atual.linha, b = _atual.pontas;
        for (int k = 0; k < b.Length; k += 2) if (Distancia(p, b[k], b[k + 1]) < 1f) return false;
        for (int i = 0; i < l.Length - 1; i++) if (Distancia(p, l[i], l[i + 1]) < MeiaLargura + 0.6f) return true;
        return false;
    }

    public void Configurar(Vector2[] linhaDoRio, params Vector2[] pontasDasPontes)
    {
        linha = linhaDoRio;
        pontas = pontasDasPontes;
        const float vao = MeiaLargura + MeiaPonte;
        // Cada ponte abre um vão na margem: (trecho do rio em que ela está, pontas).
        var vaos = Enumerable.Range(0, pontas.Length / 2).Select(k =>
        {
            Vector2 a = pontas[2 * k], b = pontas[2 * k + 1];
            int i = Enumerable.Range(0, linha.Length - 1).First(t => Cruza(a, b, linha[t], linha[t + 1]));
            return (trecho: i, a, b);
        }).OrderBy(v => v.trecho).ToArray();

        for (int k = 0; k <= vaos.Length; k++)
        {
            int de = k == 0 ? 0 : vaos[k - 1].trecho + 1, ate = k == vaos.Length ? linha.Length - 1 : vaos[k].trecho;
            var pontos = Enumerable.Range(de, ate - de + 1).Select(i => linha[i]).Where(p => vaos.All(v => Distancia(p, v.a, v.b) > vao));
            var margem = gameObject.AddComponent<EdgeCollider2D>();
            margem.points = pontos.ToArray();
            margem.edgeRadius = MeiaLargura;
        }
    }

    public Vector2 Desviar(Vector2 de, Vector2 ate)
    {
        for (int k = 0; k < pontas.Length; k += 2)
        {
            if (Distancia(de, pontas[k], pontas[k + 1]) >= MeiaPonte) continue;
            if (Distancia(ate, pontas[k], pontas[k + 1]) < MeiaPonte) return ate;
            Vector2 saida = MesmaMargem(ate, pontas[k]) ? pontas[k] : pontas[k + 1];
            // Sobre a água, termina de atravessar antes de virar: senão raspa na mureta.
            bool sobreAgua = linha.Zip(linha.Skip(1), (p, q) => Distancia(de, p, q)).Min() < MeiaLargura + 0.4f;
            return sobreAgua || !MesmaMargem(de, ate) ? saida : ate;
        }
        if (MesmaMargem(de, ate)) return ate;

        Vector2 melhor = ate;
        float menor = float.MaxValue;
        for (int k = 0; k < pontas.Length; k += 2)
        {
            bool primeira = MesmaMargem(de, pontas[k]);
            Vector2 entrada = pontas[primeira ? k : k + 1], saida = pontas[primeira ? k + 1 : k];
            float volta = Vector2.Distance(de, entrada) + Vector2.Distance(saida, ate);
            if (volta < menor) (menor, melhor) = (volta, entrada);
        }
        return melhor;
    }

    private bool MesmaMargem(Vector2 a, Vector2 b)
    {
        int cruzamentos = 0;
        for (int i = 0; i < linha.Length - 1; i++) if (Cruza(a, b, linha[i], linha[i + 1])) cruzamentos++;
        return cruzamentos % 2 == 0;
    }

    private static float Distancia(Vector2 p, Vector2 a, Vector2 b)
        => Vector2.Distance(p, Vector2.Lerp(a, b, Vector2.Dot(p - a, b - a) / (b - a).sqrMagnitude));

    private static float Lado(Vector2 a, Vector2 b, Vector2 p) => (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x);

    private static bool Cruza(Vector2 a, Vector2 b, Vector2 p, Vector2 q)
        => Lado(a, b, p) > 0f != Lado(a, b, q) > 0f && Lado(p, q, a) > 0f != Lado(p, q, b) > 0f;
}
