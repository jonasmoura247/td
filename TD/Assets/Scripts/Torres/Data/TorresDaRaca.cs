using System.Linq;
using UnityEngine;

/// <summary>As três torres de cada raça, na ordem da barra, e o nome da arma de cada uma.</summary>
public static class TorresDaRaca
{
    // Ordem de TipoRaca.
    private static readonly (TipoTorre tipo, string nome)[][] Lista =
    {
        new[] { (TipoTorre.Besta, "Balestra de osso"), (TipoTorre.Fogo, "Canhão de presas"), (TipoTorre.Veneno, "Morteiro de veneno") },
        new[] { (TipoTorre.Besta, "Balestra de ferro"), (TipoTorre.Fogo, "Canhão de ferro"), (TipoTorre.Raio, "Bobina de raio") },
        new[] { (TipoTorre.Besta, "Balestra de cristal"), (TipoTorre.Gelo, "Canhão de gelo"), (TipoTorre.Vento, "Corneta de vento") },
        new[] { (TipoTorre.Besta, "Canhão duplo"), (TipoTorre.Fogo, "Morteiro de forja"), (TipoTorre.Oleo, "Caldeira de óleo") }
    };

    public static TipoTorre[] De(TipoRaca raca) => Lista[(int)raca].Select(t => t.tipo).ToArray();
    public static string Nome(TipoRaca raca, TipoTorre tipo) => Lista[(int)raca].FirstOrDefault(t => t.tipo == tipo).nome ?? tipo.ToString();

    /// <summary>A raça que desenha esta torre: a do jogador, se ela tiver a torre; senão a primeira que tem.</summary>
    public static TipoRaca Dona(TipoTorre tipo, TipoRaca jogador) =>
        De(jogador).Contains(tipo) ? jogador : (TipoRaca)System.Array.FindIndex(Lista, l => l.Any(t => t.tipo == tipo));

    /// <summary>O prefab das torres que só uma raça tem.</summary>
    public static GameObject Prefab(TipoTorre tipo) => Resources.Load<GameObject>("Torres/Prefabs/Torre" + tipo);
}
