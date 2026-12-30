using UnityEngine;

/// <summary>O elemento que vem da classe, de qualquer raça e dos dois lados: o golpe de todo assassino pode fazer sangrar.</summary>
public static class ElementoDaClasse
{
    /// <summary>Chance de o golpe de um assassino fazer sangrar.</summary>
    public static float ChanceDoAssassino = 0.2f;

    public static void NoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        UnidadeIdentidadeResolver.ObterOuInferir(autor, out _, out UnidadeSubtipo classe);
        if (classe == UnidadeSubtipo.Assassino && Random.value < ChanceDoAssassino) ElementosDaUnidade.De(alvo).Aplicar(Elemento.Sangramento);
    }
}
