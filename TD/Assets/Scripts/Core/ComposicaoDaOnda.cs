using System.Collections.Generic;
using UnityEngine;

/// <summary>Regras de quem vem em cada onda: metade tropa da raça inimiga, metade monstros, que ficam mais fortes a cada onda.</summary>
public static class ComposicaoDaOnda
{
    private const int JanelaDeMonstros = 4;

    /// <summary>Que criaturas vivem em cada mundo, pelo símbolo, da mais fraca à mais forte. Nenhuma se repete em outro mundo.</summary>
    public static readonly Dictionary<string, (string[] monstros, string[] chefes)> Mundos = new()
    {
        ["natural"] = (new[] { "Rato", "Formiga", "Tigre", "Amazona" }, new[] { "Ogro" }),
        ["gelo"] = (new[] { "Lobo", "Harpia" }, new[] { "Lobo" }), // até o Yeti chegar, o chefe é um lobo gigante
        ["magma"] = (new[] { "Orc" }, new[] { "Golem" }),
        ["deserto"] = (new[] { "Esqueleto" }, new[] { "Minotauro" }),
        ["sombria"] = (new[] { "Aranha", "Fada", "Espantalho", "Zumbi" }, new[] { "Zumbi" }) // até o Lich chegar, um zumbi gigante
    };

    /// <summary>"gelo_3" é do mundo "gelo"; sem fase, vale o primeiro mundo.</summary>
    public static (string[] monstros, string[] chefes) DoMundo(string fase) =>
        Mundos.TryGetValue((fase ?? "").Split('_')[0], out var m) ? m : Mundos["natural"];

    /// <summary>Uma criatura comum no lugar do chefe vem maior e mais forte.</summary>
    public const float ForcaDoGigante = 2.5f, TamanhoDoGigante = 1.5f;

    // Os prefabs das raças servem também ao jogador; como inimigos, valem estes números (onda 1).
    private static readonly (int vida, int dano, float velocidade)[] Tropa = { (60, 7, 10f), (90, 9, 7f), (70, 10, 8f), (110, 11, 6f) };
    private static readonly (int vida, int dano, float velocidade) Chefe = (400, 25, 5f);

    public static (int vida, int dano, float velocidade) Numeros(TipoRaca raca, bool chefe) => chefe ? Chefe : Tropa[(int)raca];

    /// <summary>10% mais vida e dano por onda.</summary>
    public static float Forca(int onda) => 1f + 0.1f * (Mathf.Max(1, onda) - 1);

    /// <summary>Primeiro e último monstro (da lista do mais fraco ao mais forte) que podem vir nesta onda.</summary>
    public static (int primeiro, int ultimo) Janela(int onda, int monstros)
    {
        int janela = Mathf.Min(JanelaDeMonstros, monstros / 2 + 1); // mundo com poucas criaturas também começa pelas fracas
        int sobra = Mathf.Max(0, monstros - janela);
        int primeiro = Mathf.RoundToInt(sobra * (Mathf.Clamp(onda, 1, WaveManager.TotalOndas) - 1f) / (WaveManager.TotalOndas - 1f));
        return (primeiro, Mathf.Min(monstros, primeiro + janela) - 1);
    }

    /// <summary>Chefes de monstro na ordem em que aparecem: ondas 3, 6 e 8.</summary>
    public static int IndiceDoChefe(int onda) => onda <= 3 ? 0 : onda <= 6 ? 1 : 2;

    /// <summary>Índices de quem vem, intercalados: da raça são 0, 1, 2...; de monstro são -1, -2, -3...</summary>
    public static List<int> Sortear(int onda, int quantidade, int tropas, int monstros, bool comChefe)
    {
        var fila = new List<int>();
        if (tropas + monstros == 0) return fila;
        List<int> daRaca = Escolher(0, tropas - 1, 2);
        (int primeiro, int ultimo) = Janela(onda, monstros);
        List<int> feras = Escolher(primeiro, ultimo, comChefe ? 1 : 2); // no máximo 4 tipos, o que cabe na HUD
        for (int i = 0; i < quantidade; i++)
        {
            bool raca = feras.Count == 0 || (daRaca.Count > 0 && i % 2 == 0);
            fila.Add(raca ? daRaca[i / 2 % daRaca.Count] : -1 - feras[i / 2 % feras.Count]);
        }
        return fila;
    }

    private static List<int> Escolher(int primeiro, int ultimo, int quantos)
    {
        var opcoes = new List<int>();
        for (int i = primeiro; i <= ultimo; i++) opcoes.Add(i);
        while (opcoes.Count > quantos) opcoes.RemoveAt(Random.Range(0, opcoes.Count));
        return opcoes;
    }
}
