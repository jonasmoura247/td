using UnityEngine;

/// <summary>
/// Converte um vetor na tela em uma das 8 direções da folha de sprites.
/// 0 = baixo-direita, 1 = direita, 2 = cima-direita, 3 = cima,
/// 4 = cima-esquerda, 5 = esquerda, 6 = baixo-esquerda, 7 = baixo.
/// </summary>
public static class DirecaoIsometrica
{
    public const int Total = 8;

    // Além da metade da fatia (22,5°), para a criatura não tremer entre duas direções vizinhas.
    private const float FolgaGraus = 6f;

    public static int De(Vector2 naTela, int atual)
    {
        if (naTela.sqrMagnitude < 0.0001f) return atual;

        // A câmera isométrica achata a altura pela metade; x2 desfaz isso.
        float graus = Mathf.Atan2(naTela.x + 2f * naTela.y, naTela.x - 2f * naTela.y) * Mathf.Rad2Deg;

        if (Mathf.Abs(Mathf.DeltaAngle(graus, atual * 45f)) <= 22.5f + FolgaGraus) return atual;
        return (Mathf.RoundToInt(graus / 45f) + Total) % Total;
    }

    /// <summary>Quem está virado para <paramref name="direcao"/> tem isto na frente? Cosseno do ângulo no chão: 1 = bem na frente, 0 = ao lado, -1 = às costas.</summary>
    public static float NaFrente(int direcao, Vector2 naTela)
    {
        float g = direcao * 45f * Mathf.Deg2Rad;
        return Vector2.Dot(new Vector2(Mathf.Sin(g) + Mathf.Cos(g), Mathf.Sin(g) - Mathf.Cos(g)).normalized, new Vector2(naTela.x, 2f * naTela.y).normalized);
    }
}
