using System;
using System.Collections.Generic;
using UnityEngine;

/// <summary>O peso do golpe: quem leva trava um instante, dá um tranco para trás e solta o que tem dentro (sangue, osso, pedra...).</summary>
public static class ImpactoDoGolpe
{
    public const float Trava = 0.06f, TravaForte = 0.1f;
    private const float ParteForte = 0.25f; // tirou isso da vida cheia de uma vez = golpe forte
    private const int NaFrente = 50;

    private const string Sangue = "sangue", Gosma = "gosma", Osso = "osso", Pedra = "pedra", Madeira = "madeira", Gelo = "gelo", Brasa = "brasa", Sombra = "sombra";

    // Quem não está aqui sangra.
    private static readonly Dictionary<Type, string> Corpos = new()
    {
        [typeof(MobFormiga)] = Gosma, [typeof(MobAranha)] = Gosma, [typeof(MobVespa)] = Gosma, [typeof(MobEscaravelho)] = Gosma, [typeof(MobEscorpiao)] = Gosma, [typeof(MobVerme)] = Gosma, [typeof(MobZumbie)] = Gosma,
        [typeof(MobEsqueleto)] = Osso, [typeof(MobLich)] = Osso, [typeof(MobMumia)] = Osso, [typeof(MobFarao)] = Osso, [typeof(MobCorpoSeco)] = Osso,
        [typeof(MobGolemPedra)] = Pedra, [typeof(MobGargula)] = Pedra, [typeof(MobTartaruga)] = Pedra,
        [typeof(MobEnt)] = Madeira, [typeof(MobEspantalho)] = Madeira,
        [typeof(MobEspirito)] = Gelo, [typeof(MobDamaNevasca)] = Gelo, [typeof(MobCavaleiro)] = Gelo, [typeof(MobGeneralCongelado)] = Gelo,
        [typeof(MobElemental)] = Brasa, [typeof(MobSalamandra)] = Brasa, [typeof(MobBoitata)] = Brasa, [typeof(MobMula)] = Brasa, [typeof(MobSenhor)] = Brasa, [typeof(MobMaeDoOuro)] = Brasa,
        [typeof(MobFantasma)] = Sombra, [typeof(MobMatinta)] = Sombra, [typeof(MobFada)] = Sombra, [typeof(MobGenio)] = Sombra, [typeof(MobSemCabeca)] = Sombra,
        [typeof(MobElementalAzul)] = Brasa, [typeof(MobSalamandraRainha)] = Brasa, [typeof(MobBoitataAncestral)] = Brasa, [typeof(MobMulaInfernal)] = Brasa, [typeof(MobTartarugaVulcao)] = Pedra,
        [typeof(MobEsqueletoRei)] = Osso, [typeof(MobMumiaSacerdotisa)] = Osso, [typeof(MobCorpoSecoAnciao)] = Osso, [typeof(MobEscaravelhoDourado)] = Gosma, [typeof(MobEscorpiaoImperador)] = Gosma, [typeof(MobVermeColossal)] = Gosma,
        [typeof(MobMaeDoOuroReal)] = Brasa, [typeof(MobGenioMaior)] = Sombra,
        [typeof(MobViuvaNegra)] = Gosma, [typeof(MobZumbiGigante)] = Gosma, [typeof(MobReiEspantalho)] = Madeira, [typeof(MobGargulaGuardia)] = Pedra,
        [typeof(MobBanshee)] = Sombra, [typeof(MobRainhaFada)] = Sombra, [typeof(MobMatintaAncia)] = Sombra,
        [typeof(MobCanhaoAnao)] = Madeira
    };

    public static string CorpoDe(UnidadeController u) => Corpos.TryGetValue(u.GetType(), out string corpo) ? corpo : Sangue;

    /// <summary>Chamado depois que a vida já saiu: quem morreu solta o jorro grande.</summary>
    public static void No(UnidadeController u, int dano, bool critico)
    {
        if (!Application.isPlaying || !u.TryGetComponent(out SpriteRenderer desenho)) return;

        bool forte = critico || !u.EstaVivo || dano >= u.vidaMaxima * ParteForte;
        int lado = LadoDoJorro(u);
        string corpo = CorpoDe(u);
        EfeitoVisual jorro = EfeitoVisual.Tocar((forte ? "jorra_" : "bate_") + corpo, new Vector3(u.transform.position.x, desenho.bounds.center.y), forte ? 18f : 20f, NaFrente);
        if (jorro != null) jorro.transform.localScale = new Vector3(lado, 1f, 1f);
        if (forte) EfeitoVisual.Tocar("mancha_" + corpo, u.transform.position + new Vector3(lado * 0.4f, 0f), 3.5f, -1);
        if (!u.EstaVivo) return;

        ClaraoDeDano.Piscar(u, lado);
        if (!EstadoDaUnidade.De(u).Travar(forte ? TravaForte : Trava)) return;
        if (u.TryGetComponent(out AnimadorCriatura a)) a.Travar(forte ? TravaForte : Trava);
    }

    // Quem bate está na frente: o jorro sai pelas costas. De frente ou de costas para a câmera, tanto faz o lado.
    private static int LadoDoJorro(UnidadeController u)
    {
        int d = u.TryGetComponent(out AnimadorCriatura a) ? a.Direcao : 7;
        return d <= 2 ? -1 : d is >= 4 and <= 6 ? 1 : UnityEngine.Random.value < 0.5f ? -1 : 1;
    }
}
