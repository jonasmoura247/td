using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>O que um chefe pode deixar cair: uma runa e a relíquia dele. Os sorteios (0 a 1) vêm de fora.</summary>
public static class RecompensaDoChefe
{
    public const float RunaNaPrimeira = .6f, RunaDepois = .25f, Reliquia = .1f, ReliquiaAMais = .05f, Item = .2f;

    public static float ChanceDaRuna(int vitorias) => vitorias == 0 ? RunaNaPrimeira : RunaDepois;

    /// <summary>Sobe a cada vez que o chefe caiu sem deixar a relíquia.</summary>
    public static float ChanceDaReliquia(int semCair) => Mathf.Min(1f, Reliquia + ReliquiaAMais * semCair);

    /// <summary>As peças deste chefe que o jogador ainda não tem: cada uma tem a própria chance. As que caíram já estão na mochila.</summary>
    /// <param name="simbolo">Quem é o chefe, pelo símbolo (ver <see cref="ComposicaoDaOnda.Chefes"/>).</param>
    public static List<ItemDeHeroi> SoltarItens(DadosSlotSave dados, string simbolo, System.Func<float> sorte)
    {
        dados.itensDeHeroi ??= new List<ItemGuardado>();
        List<ItemDeHeroi> cairam = ItensDeHeroi.Todos.Where(t => t.chefe == simbolo && dados.itensDeHeroi.All(i => i.id != t.id) && sorte() < Item).ToList();
        dados.itensDeHeroi.AddRange(cairam.Select(t => new ItemGuardado { id = t.id }));
        return cairam;
    }

    /// <param name="reliquia">A relíquia deste chefe; nula se ele não tem.</param>
    /// <returns>O que caiu e já está guardado no save; nulo no que não caiu.</returns>
    public static (string runa, string reliquia) Vencer(DadosSlotSave dados, string chefe, IReadOnlyList<string> runas, string reliquia, float sorteRuna, float qualRuna, float sorteReliquia)
    {
        if (dados == null || string.IsNullOrEmpty(chefe)) return (null, null);
        dados.NormalizarBestiario();
        ChefeVencido c = dados.bestiario.chefes.FirstOrDefault(x => x.chefeId == chefe);
        if (c == null) dados.bestiario.chefes.Add(c = new ChefeVencido { chefeId = chefe });

        string caiu = null, achou = null;
        if (runas.Count > 0 && sorteRuna < ChanceDaRuna(c.vitorias))
            dados.bestiario.runasGuardadas.Add(caiu = runas[Mathf.Min(runas.Count - 1, (int)(qualRuna * runas.Count))]);
        c.vitorias++;

        dados.reliquiasPossuidas ??= new List<string>();
        if (!string.IsNullOrEmpty(reliquia) && !dados.reliquiasPossuidas.Contains(reliquia))
        {
            if (sorteReliquia < ChanceDaReliquia(c.semReliquia)) dados.reliquiasPossuidas.Add(achou = reliquia);
            else c.semReliquia++;
        }
        return (caiu, achou);
    }
}
