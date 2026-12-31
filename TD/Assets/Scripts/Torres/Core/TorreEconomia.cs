using UnityEngine;

/// <summary>Contas de melhorar e vender torre.</summary>
public static class TorreEconomia
{
    public const int NivelMaximo = 3, NivelObraPrima = 4;
    public const float ParteDaVenda = 0.7f;

    private static readonly float[] Preco = { 0.8f, 1.2f, 1.8f, 2.6f };
    private static readonly float[] ForcaPorNivel = { 1f, 1.6f, 2.4f, 3.5f, 5f };
    private static readonly float[] AlcancePorNivel = { 1f, 1.08f, 1.16f, 1.25f, 1.35f };

    /// <summary>Preço para sair do nível; 0 se já está no máximo.</summary>
    public static int CustoDaMelhoria(int custo, int nivel, int maximo = NivelMaximo) => nivel >= maximo ? 0 : Mathf.RoundToInt(custo * Preco[nivel] / 5f) * 5;

    public static int ValorDeVenda(int custo, int nivel, float parte = ParteDaVenda)
    {
        int gasto = custo;
        for (int i = 0; i < nivel; i++) gasto += CustoDaMelhoria(custo, i, NivelObraPrima);
        return Mathf.FloorToInt(gasto * parte);
    }

    public static float Forca(int nivel) => ForcaPorNivel[nivel];
    public static float Alcance(int nivel) => AlcancePorNivel[nivel];
}
