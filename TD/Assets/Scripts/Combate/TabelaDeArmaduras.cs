using System;
using System.Collections.Generic;

/// <summary>A armadura de cada raça e de cada monstro. Vale para os dois lados da batalha.</summary>
public static class TabelaDeArmaduras
{
    private const float Resiste = 0.5f, Fraco = -0.5f;

    // Físico, fogo, veneno, magia.
    private static readonly Dictionary<TipoRaca, (float fisico, float fogo, float veneno, float magia)> Racas = new()
    {
        [TipoRaca.Goblin] = (0f, Fraco, Resiste, 0f), // couro sujo
        [TipoRaca.Humano] = (Resiste, 0f, 0f, Fraco), // ferro
        [TipoRaca.Elfo] = (Fraco, 0f, 0f, Resiste),   // manto encantado
        [TipoRaca.Anao] = (0f, Resiste, Fraco, 0f)    // placa de forja
    };

    private static readonly Dictionary<Type, (float fisico, float fogo, float veneno, float magia)> Monstros = new()
    {
        [typeof(MobRato)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobFormiga)] = (0f, Fraco, 0f, 0f),
        [typeof(MobAranha)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobLobo)] = (0f, Fraco, 0f, 0f),
        [typeof(MobTigre)] = (0f, 0f, Fraco, 0f),
        [typeof(MobHarpia)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobEsqueleto)] = (Fraco, 0f, 1f, 0f),
        [typeof(MobAmazona)] = (0.25f, 0f, Fraco, 0f),
        [typeof(MobEspantalho)] = (0f, Fraco, 0.8f, 0f),
        [typeof(MobZumbie)] = (0f, Fraco, 1f, 0f),
        [typeof(MobFada)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobOrc)] = (0.25f, 0f, Fraco, 0f),
        [typeof(MobOgre)] = (0.2f, 0f, 0f, Fraco),
        [typeof(MobMinotauro)] = (0.25f, 0f, Fraco, 0f),
        [typeof(MobGolemPedra)] = (0.4f, Resiste, 0f, Fraco)
    };

    public static (float fisico, float fogo, float veneno, float magia) Da(TipoRaca raca) => Racas[raca];
    public static (float fisico, float fogo, float veneno, float magia) Do(Type monstro) => Monstros[monstro];

    public static TipoRaca? RacaDe(UnidadeController u) => u switch
    {
        GoblinController => TipoRaca.Goblin,
        HumanoController => TipoRaca.Humano,
        ElfoController or ElfoMago => TipoRaca.Elfo,
        AnoesController => TipoRaca.Anao,
        _ => null
    };

    public static void Vestir(UnidadeController u)
    {
        if (u.TryGetComponent(out ResistenciaDano _)) return;
        (float fisico, float fogo, float veneno, float magia) a;
        if (RacaDe(u) is TipoRaca raca) a = Racas[raca];
        else if (!Monstros.TryGetValue(u.GetType(), out a)) return;
        var r = u.gameObject.AddComponent<ResistenciaDano>();
        (r.resistenciaFisica, r.resistenciaFogo, r.resistenciaVeneno, r.resistenciaMagica) = a;
    }
}
