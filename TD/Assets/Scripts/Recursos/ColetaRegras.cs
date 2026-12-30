using UnityEngine;

/// <summary>Quanto o trabalhador traz por viagem e o que custa madeira.</summary>
public static class ColetaRegras
{
    public const int NivelMaximo = 2, CustoDaMelhoria = 60, MadeiraInicial = 20, MadeiraDaTropa = 5;

    /// <summary>Do pior ao melhor sorteio de uma viagem, em ouro ou madeira.</summary>
    public static (int min, int max) Faixa(int nivel) => nivel <= 1 ? (1, 10) : (5, 15);

    public static int Sortear(int nivel)
    {
        (int min, int max) = Faixa(nivel);
        return Random.Range(min, max + 1);
    }

    /// <summary>Quem usa lança ou arco também custa madeira.</summary>
    public static int MadeiraPara(GameObject tropa)
    {
        if (tropa == null || !tropa.TryGetComponent(out UnidadeController u)) return 0;
        UnidadeIdentidadeResolver.ObterOuInferir(u, out _, out UnidadeSubtipo classe);
        return classe is UnidadeSubtipo.Lanceiro or UnidadeSubtipo.Arqueiro ? MadeiraDaTropa : 0;
    }
}
