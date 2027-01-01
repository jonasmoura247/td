using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Regras de quem vem em cada onda: metade tropa da raça inimiga, metade monstros, que ficam mais fortes a cada onda.</summary>
public static class ComposicaoDaOnda
{
    private const int JanelaDeMonstros = 4;

    private const int NoComeco = 3, FaseDoSubchefe = 5, FaseDoChefe = 10;

    /// <summary>Que criaturas vivem em cada mundo, pelo símbolo, na ordem em que aparecem. Nenhuma se repete em outro mundo.</summary>
    public static readonly Dictionary<string, (string[] monstros, string subchefe, string chefe)> Mundos = new()
    {
        ["natural"] = (new[] { "Rato", "Formiga", "Vespa", "Javali", "Sapo", "Tigre", "Amazona", "Saci", "Centauro", "Curupira" }, "Ogro", "Ent"),
        ["gelo"] = (new[] { "Lobo", "Duende", "Harpia", "Serpente", "Espirito", "Morsa", "Ipupiara", "Capelobo", "Cavaleiro", "Mamute" }, "Yeti", "Dragao"),
        ["magma"] = (new[] { "Diabrete", "Morcego", "Orc", "Cao", "Salamandra", "Cultista", "Mula", "Elemental", "Tartaruga", "Boitata" }, "Golem", "Senhor"),
        ["deserto"] = (new[] { "Esqueleto", "Escaravelho", "Abutre", "Escorpiao", "Mumia", "Naga", "CorpoSeco", "Genio", "MaeDoOuro", "Verme" }, "Minotauro", "Farao"),
        ["sombria"] = (new[] { "Aranha", "Fada", "Zumbi", "Espantalho", "Fantasma", "Matinta", "Bruxa", "Gargula", "Lobisomem", "Cuca" }, "SemCabeca", "Lich")
    };

    /// <summary>
    /// Os 12 chefes de cada mundo, na ordem em que estreiam. Mundo que ainda não está aqui usa o subchefe e o chefe.
    /// </summary>
    public static readonly Dictionary<string, string[]> Chefes = new()
    {
        ["natural"] = new[] { "ReiRato", "FormigaRainha", "JavaliGuerra", "RainhaVespa", "SapoBoi", "TigreFantasma", "Ogro", "RainhaAmazona", "SaciVelho", "CentauroCapitao", "CurupiraAnciao", "Ent" },
        ["gelo"] = new[] { "LoboAlfa", "LadraoMor", "RainhaHarpia", "SerpenteAncia", "DamaNevasca", "MorsaAlmirante", "Yeti", "IpupiaraRei", "CapeloboAnciao", "GeneralCongelado", "MamuteCerco", "Dragao" },
        ["magma"] = new[] { "DiabreteMor", "MorcegoRei", "OrcSenhor", "Cerbero", "SalamandraRainha", "SumoCultista", "Golem", "MulaInfernal", "ElementalAzul", "TartarugaVulcao", "BoitataAncestral", "Senhor" },
        ["deserto"] = new[] { "EsqueletoRei", "EscaravelhoDourado", "AbutreRei", "EscorpiaoImperador", "MumiaSacerdotisa", "NagaRainha", "Minotauro", "CorpoSecoAnciao", "GenioMaior", "MaeDoOuroReal", "VermeColossal", "Farao" }
    };

    /// <summary>Todas as criaturas que moram neste mundo, chefes no fim.</summary>
    public static string[] Moradores(string mundo)
    {
        (string[] monstros, string subchefe, string chefe) = Mundos[mundo];
        return monstros.Union(Chefes.TryGetValue(mundo, out string[] c) ? c : new[] { subchefe, chefe }).ToArray();
    }

    /// <summary>É criatura comum de algum mundo? Como chefe, vem gigante.</summary>
    public static bool Comum(string simbolo) => Mundos.Values.Any(m => m.monstros.Contains(simbolo));

    /// <summary>
    /// Quem vem em "gelo_3": começa com 3 criaturas e cada fase traz uma nova. O subchefe estreia na fase 5 e o chefe na 10;
    /// antes deles o chefe é a criatura mais nova, gigante. Sem fase, vale a primeira.
    /// Mundo com 12 chefes: três por fase e um estreia em cada uma (fase 1 = 1, 2 e 3; fase 10 = 10, 11 e 12).
    /// </summary>
    public static (string[] monstros, string[] chefes) DaFase(string fase)
    {
        string[] partes = (fase ?? "").Split('_');
        if (!Mundos.TryGetValue(partes[0], out var m)) m = Mundos["natural"];
        int n = partes.Length > 1 && int.TryParse(partes[1], out int lido) ? Mathf.Clamp(lido, 1, FaseDoChefe) : 1;
        int quantas = NoComeco + n - 1 - (n >= FaseDoSubchefe ? 1 : 0) - (n >= FaseDoChefe ? 1 : 0); // nessas duas a novidade é o chefe
        string[] monstros = m.monstros.Take(quantas).ToArray();
        if (Chefes.TryGetValue(partes[0], out string[] doze)) return (monstros, doze.Skip(n - 1).Take(3).ToArray());
        return (monstros, n >= FaseDoChefe ? new[] { m.subchefe, m.subchefe, m.chefe } : new[] { n >= FaseDoSubchefe ? m.subchefe : monstros[^1] });
    }

    /// <summary>Uma criatura comum no lugar do chefe vem maior e mais forte.</summary>
    public const float ForcaDoGigante = 2.5f, TamanhoDoGigante = 1.5f;

    // Os prefabs das raças servem também ao jogador; como inimigos, valem estes números (onda 1).
    private static readonly (int vida, int dano, float velocidade)[] Tropa = { (60, 7, 10f), (90, 9, 7f), (70, 10, 8f), (110, 11, 6f) };
    private static readonly (int vida, int dano, float velocidade) Chefe = (400, 25, 5f);

    public static (int vida, int dano, float velocidade) Numeros(TipoRaca raca, bool chefe) => chefe ? Chefe : Tropa[(int)raca];

    /// <summary>10% mais vida e dano por onda.</summary>
    public static float Forca(int onda) => 1f + 0.1f * (Mathf.Max(1, onda) - 1);

    // Quanto o jogador já avançou: mundo (0 a 4), fase (0 a 9) e onda (0 a 7).
    private static (int mundo, int fase) Avanco(string fase)
    {
        string[] partes = (fase ?? "").Split('_');
        int mundo = Mathf.Max(0, System.Array.IndexOf(Mundos.Keys.ToArray(), partes[0]));
        return (mundo, partes.Length > 1 && int.TryParse(partes[1], out int n) ? Mathf.Clamp(n, 1, FaseDoChefe) - 1 : 0);
    }

    /// <summary>Vida e dano a mais por fase (5%) e por mundo (25%).</summary>
    public static float ForcaDaFase(string fase)
    {
        (int mundo, int n) = Avanco(fase);
        return (1f + 0.05f * n) * (1f + 0.25f * mundo);
    }

    /// <summary>
    /// O passo de quem vem na onda. No começo todos andam devagar e a diferença entre o lento e o rápido é menor (3 vira 2,4 e 14 vira 6,5);
    /// depois cresce 2% por fase, 6% por mundo e 1,5% por onda.
    /// </summary>
    public static float Passo(float velocidade, string fase, int onda)
    {
        (int mundo, int n) = Avanco(fase);
        return Mathf.Min(velocidade, 1.3f + 0.37f * velocidade) * (1f + 0.02f * n) * (1f + 0.06f * mundo) * (1f + 0.015f * (Mathf.Max(1, onda) - 1));
    }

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
