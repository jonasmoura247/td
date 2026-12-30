using UnityEngine;

/// <summary>
/// O elemento que vem da classe, dos dois lados: assassino faz sangrar, lanceiro envenena, arqueiro queima, bucaneiro suja de óleo
/// e o mago usa o da raça dele. O guerreiro não tem: a força dele dispara as combinações dos outros.
/// </summary>
public static class ElementoDaClasse
{
    /// <summary>Chance de o golpe passar o elemento da classe.</summary>
    public static float Chance = 0.2f;

    public static void NoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        UnidadeIdentidadeResolver.ObterOuInferir(autor, out TipoRaca raca, out UnidadeSubtipo classe);
        (Elemento? elemento, TipoEfeitoStatusDot? mal) = De(raca, classe);
        if (elemento == null && mal == null || Random.value >= Chance) return;
        if (elemento is Elemento e) ElementosDaUnidade.De(alvo).Aplicar(e);
        else ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(mal.Value));
    }

    public static (Elemento? elemento, TipoEfeitoStatusDot? mal) De(TipoRaca raca, UnidadeSubtipo classe) => classe switch
    {
        UnidadeSubtipo.Assassino => (Elemento.Sangramento, null),
        UnidadeSubtipo.Bucaneiro => (Elemento.Oleo, null),
        UnidadeSubtipo.Lanceiro => (null, TipoEfeitoStatusDot.Veneno),
        UnidadeSubtipo.Arqueiro => (null, TipoEfeitoStatusDot.Queimadura),
        UnidadeSubtipo.Mago or UnidadeSubtipo.Feiticeira => raca switch
        {
            TipoRaca.Goblin => (null, TipoEfeitoStatusDot.Veneno),
            TipoRaca.Humano => (Elemento.Choque, null),
            TipoRaca.Elfo => (Elemento.Frio, null),
            _ => (null, TipoEfeitoStatusDot.Queimadura)
        },
        _ => (null, null)
    };
}
