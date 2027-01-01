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
        [typeof(MobGolemPedra)] = (0.4f, Resiste, 0f, Fraco),
        [typeof(MobJavali)] = (0f, Fraco, 0f, 0f),
        [typeof(MobVespa)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobSapo)] = (0f, 0f, Resiste, Fraco),
        [typeof(MobSaci)] = (0f, 0f, 0f, Fraco),
        [typeof(MobCentauro)] = (0.25f, 0f, Fraco, 0f),
        [typeof(MobCurupira)] = (0f, Resiste, 0f, Fraco),
        [typeof(MobEnt)] = (0.3f, Fraco, 0f, 0f),
        [typeof(MobDuende)] = (0f, Fraco, 0f, 0f),
        [typeof(MobMorsa)] = (0.25f, Fraco, 0f, 0f),
        [typeof(MobSerpente)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobEspirito)] = (Resiste, Fraco, Resiste, 0f),
        [typeof(MobIpupiara)] = (0f, Fraco, 0f, 0f),
        [typeof(MobCapelobo)] = (0f, 0.6f, 0.6f, 0.6f),
        [typeof(MobCavaleiro)] = (0.4f, Fraco, Resiste, 0f),
        [typeof(MobMamute)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobYeti)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobDragao)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobDiabrete)] = (0f, 1f, 0f, Fraco),
        [typeof(MobMorcego)] = (Fraco, Resiste, 0f, 0f),
        [typeof(MobCao)] = (0f, 1f, Fraco, 0f),
        [typeof(MobSalamandra)] = (0f, 1f, 0f, Fraco),
        [typeof(MobCultista)] = (Fraco, Resiste, 0f, 0f),
        [typeof(MobMula)] = (0f, 1f, Fraco, 0f),
        [typeof(MobElemental)] = (Resiste, 1f, 1f, Fraco),
        [typeof(MobTartaruga)] = (0.4f, Resiste, 0f, Fraco),
        [typeof(MobBoitata)] = (0f, 1f, 0f, 0f),
        [typeof(MobSenhor)] = (0.3f, 1f, 0f, 0f),
        [typeof(MobEscaravelho)] = (0.25f, Fraco, 0f, 0f),
        [typeof(MobAbutre)] = (Fraco, 0f, Resiste, 0f),
        [typeof(MobEscorpiao)] = (0.25f, 0f, 1f, Fraco),
        [typeof(MobMumia)] = (0f, Fraco, 1f, 0f),
        [typeof(MobNaga)] = (0f, 0f, 1f, Fraco),
        [typeof(MobCorpoSeco)] = (0f, Fraco, 1f, 0f),
        [typeof(MobGenio)] = (Resiste, 0f, 0f, Fraco),
        [typeof(MobMaeDoOuro)] = (0f, 1f, 0f, Fraco),
        [typeof(MobVerme)] = (0.3f, 0f, Fraco, 0f),
        [typeof(MobFarao)] = (0.2f, 0f, 1f, Fraco),
        [typeof(MobFantasma)] = (0.7f, 0.5f, 0.7f, Fraco),
        [typeof(MobMatinta)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobGargula)] = (0.4f, Resiste, 1f, Fraco),
        [typeof(MobBruxa)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobLobisomem)] = (0f, Fraco, 0f, 0f),
        [typeof(MobCuca)] = (0f, 0f, Resiste, Fraco),
        [typeof(MobSemCabeca)] = (0.35f, 0f, 1f, Fraco),
        [typeof(MobLich)] = (0.2f, 0f, 1f, 0f),
        [typeof(MobLoboAlfa)] = (0f, Fraco, 0f, 0f),
        [typeof(MobLadraoMor)] = (0f, Fraco, 0f, 0f),
        [typeof(MobRainhaHarpia)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobSerpenteAncia)] = (0.2f, Fraco, Resiste, 0f),
        [typeof(MobDamaNevasca)] = (Resiste, Fraco, Resiste, 0f),
        [typeof(MobMorsaAlmirante)] = (0.25f, Fraco, 0f, 0f),
        [typeof(MobIpupiaraRei)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobCapeloboAnciao)] = (0f, 0.6f, 0.6f, 0.6f),
        [typeof(MobGeneralCongelado)] = (0.4f, Fraco, Resiste, 0f),
        [typeof(MobMamuteCerco)] = (0.3f, Fraco, 0f, 0f),
        [typeof(MobReiRato)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobFormigaRainha)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobJavaliGuerra)] = (0.3f, 0f, Fraco, 0f),
        [typeof(MobRainhaVespa)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobSapoBoi)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobTigreFantasma)] = (0.2f, 0f, 0f, Fraco),
        [typeof(MobRainhaAmazona)] = (0.3f, 0f, Fraco, 0f),
        [typeof(MobSaciVelho)] = (0f, Resiste, 0f, Fraco),
        [typeof(MobCentauroCapitao)] = (0.35f, 0f, Fraco, 0f),
        [typeof(MobCurupiraAnciao)] = (0f, Resiste, Fraco, 0.2f),
        [typeof(MobDiabreteMor)] = (0f, 1f, 0f, Fraco),
        [typeof(MobMorcegoRei)] = (Fraco, Resiste, 0f, 0f),
        [typeof(MobOrcSenhor)] = (0.35f, 0f, Fraco, 0f),
        [typeof(MobCerbero)] = (0.2f, 1f, Fraco, 0f),
        [typeof(MobSalamandraRainha)] = (0.2f, 1f, 0f, Fraco),
        [typeof(MobSumoCultista)] = (Fraco, Resiste, 0f, 0.2f),
        [typeof(MobMulaInfernal)] = (0.25f, 1f, Fraco, 0f),
        [typeof(MobElementalAzul)] = (Resiste, 1f, 1f, Fraco),
        [typeof(MobTartarugaVulcao)] = (0.4f, Resiste, 0f, Fraco),
        [typeof(MobBoitataAncestral)] = (0.2f, 1f, Fraco, 0f),
        [typeof(MobEsqueletoRei)] = (Fraco, 0f, 1f, 0f),
        [typeof(MobEscaravelhoDourado)] = (0f, Resiste, 0f, Fraco),
        [typeof(MobAbutreRei)] = (Fraco, 0f, Resiste, 0f),
        [typeof(MobEscorpiaoImperador)] = (0.3f, 0f, 1f, Fraco),
        [typeof(MobMumiaSacerdotisa)] = (0f, Fraco, 1f, 0.2f),
        [typeof(MobNagaRainha)] = (0.2f, 0f, 1f, Fraco),
        [typeof(MobCorpoSecoAnciao)] = (0.2f, Fraco, 1f, 0f),
        [typeof(MobGenioMaior)] = (Resiste, 0f, 0f, Fraco),
        [typeof(MobMaeDoOuroReal)] = (0f, 1f, 0f, Fraco),
        [typeof(MobVermeColossal)] = (0.35f, 0f, Fraco, 0f),
        [typeof(MobViuvaNegra)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobRainhaFada)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobZumbiGigante)] = (0.2f, Fraco, 1f, 0f),
        [typeof(MobReiEspantalho)] = (0f, Fraco, 0.8f, 0f),
        [typeof(MobBanshee)] = (Resiste, 0f, 1f, Fraco),
        [typeof(MobMatintaAncia)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobBruxaMestra)] = (0f, Fraco, Resiste, 0f),
        [typeof(MobGargulaGuardia)] = (0.4f, Resiste, 1f, Fraco),
        [typeof(MobLobisomemAlfa)] = (0.2f, Fraco, 0f, 0f),
        [typeof(MobCucaRainha)] = (0f, 0f, Resiste, Fraco),
        [typeof(MobChefeDosGoblins)] = (0.2f, Fraco, Resiste, 0f),
        [typeof(MobChefeDosHumanos)] = (Resiste, 0f, 0f, Fraco),
        [typeof(MobChefeDosElfos)] = (Fraco, 0f, 0f, Resiste),
        [typeof(MobChefeDosAnoes)] = (0.2f, Resiste, Fraco, 0f)
    };

    public static (float fisico, float fogo, float veneno, float magia) Da(TipoRaca raca) => Racas[raca];
    public static (float fisico, float fogo, float veneno, float magia) Do(Type monstro) => Monstros[monstro];

    public static IEnumerable<Type> TodosOsMonstros => Monstros.Keys;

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
