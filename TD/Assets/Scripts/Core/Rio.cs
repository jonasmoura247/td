using System.Linq;
using UnityEngine;

/// <summary>
/// Rio que corta o mapa e só se atravessa pela ponte. As margens são colisores sólidos;
/// quem anda pergunta aqui por onde ir. Voadores passam por cima.
/// </summary>
// ponytail: um rio com uma ponte por mapa; o Magma, com duas pontes, vai precisar de uma lista de travessias.
public class Rio : MonoBehaviour
{
    public const float MeiaLargura = 1.7f;
    private const float MeiaPonte = 1.6f;

    [SerializeField] private Vector2[] linha;
    [SerializeField] private Vector2 pontaA, pontaB;

    private static Rio _atual;

    private void OnEnable() => _atual = this;
    private void OnDisable() { if (_atual == this) _atual = null; }

    /// <summary>Próximo lugar para onde andar: o próprio destino ou, se ele está na outra margem, a ponte.</summary>
    public static Vector2 Caminho(Vector2 de, Vector2 ate) => _atual != null ? _atual.Desviar(de, ate) : ate;

    public void Configurar(Vector2[] linhaDoRio, Vector2 a, Vector2 b)
    {
        linha = linhaDoRio;
        pontaA = a;
        pontaB = b;
        Vector2 centro = Enumerable.Range(0, linha.Length - 1).Where(i => Cruza(a, b, linha[i], linha[i + 1]))
            .Select(i => Encontro(a, b, linha[i], linha[i + 1])).First();
        float vao = MeiaLargura + MeiaPonte;
        int corte = System.Array.FindIndex(linha, p => Vector2.Dot(p - centro, linha[^1] - linha[0]) > 0f);
        Margem(linha.Take(corte).Where(p => Vector2.Distance(p, centro) > vao).Append(centro + (linha[corte - 1] - centro).normalized * vao));
        Margem(linha.Skip(corte).Where(p => Vector2.Distance(p, centro) > vao).Prepend(centro + (linha[corte] - centro).normalized * vao));
    }

    private void Margem(System.Collections.Generic.IEnumerable<Vector2> pontos)
    {
        var margem = gameObject.AddComponent<EdgeCollider2D>();
        margem.points = pontos.ToArray();
        margem.edgeRadius = MeiaLargura;
    }

    public Vector2 Desviar(Vector2 de, Vector2 ate)
    {
        bool naPonte = DistanciaDaPonte(de) < MeiaPonte;
        if (naPonte && DistanciaDaPonte(ate) < MeiaPonte) return ate;

        Vector2 saida = MesmaMargem(ate, pontaA) ? pontaA : pontaB;
        // Sobre a água, termina de atravessar antes de virar: senão raspa na mureta.
        bool sobreAgua = naPonte && linha.Zip(linha.Skip(1), (p, q) => Distancia(de, p, q)).Min() < MeiaLargura + 0.4f;
        if (sobreAgua) return saida;
        if (MesmaMargem(de, ate)) return ate;
        return naPonte ? saida : saida == pontaA ? pontaB : pontaA;
    }

    private bool MesmaMargem(Vector2 a, Vector2 b)
    {
        int cruzamentos = 0;
        for (int i = 0; i < linha.Length - 1; i++) if (Cruza(a, b, linha[i], linha[i + 1])) cruzamentos++;
        return cruzamentos % 2 == 0;
    }

    private float DistanciaDaPonte(Vector2 p) => Distancia(p, pontaA, pontaB);

    private static float Distancia(Vector2 p, Vector2 a, Vector2 b)
        => Vector2.Distance(p, Vector2.Lerp(a, b, Vector2.Dot(p - a, b - a) / (b - a).sqrMagnitude));

    private static float Lado(Vector2 a, Vector2 b, Vector2 p) => (b.x - a.x) * (p.y - a.y) - (b.y - a.y) * (p.x - a.x);

    private static bool Cruza(Vector2 a, Vector2 b, Vector2 p, Vector2 q)
        => Lado(a, b, p) > 0f != Lado(a, b, q) > 0f && Lado(p, q, a) > 0f != Lado(p, q, b) > 0f;

    private static Vector2 Encontro(Vector2 a, Vector2 b, Vector2 p, Vector2 q)
        => Vector2.Lerp(a, b, Lado(p, q, a) / (Lado(p, q, a) - Lado(p, q, b)));
}
