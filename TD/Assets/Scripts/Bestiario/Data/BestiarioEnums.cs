/// <summary>Nível de dificuldade da criatura no bestiário (presets de marcos / pontos).</summary>
public enum NivelDificuldadeBestiario
{
    Facil = 0,
    Medio = 1,
    Dificil = 2,
    Expert = 3
}

public enum TipoEfeitoRuna
{
    Nenhum = 0,
    /// <summary>Ao receber dano, chance de sofrer dano extra = ceil(vidaMax * fração).</summary>
    DanoEcoAoReceberDano = 1,
    /// <summary>Ao receber dano, chance de o golpe ser crítico: soma (valor - 1) do dano dele.</summary>
    CriticoAoReceberDano = 2,
    /// <summary>Ao receber dano, chance de ficar com veneno.</summary>
    VenenoAoReceberDano = 3,
    Queimar = 4, Gelar = 5, Eletrocutar = 6, Sangrar = 7, Olear = 8, Atordoar = 9,
    /// <summary>O golpe passa para outra que está perto.</summary>
    Saltar = 10,
    /// <summary>Anda para trás por um instante.</summary>
    Assustar = 11,
    /// <summary>Sempre valem; o valor é a parte da armadura ignorada ou o dano a mais.</summary>
    FurarArmadura = 12, DanoAMais = 13, DanoComPoucaVida = 14,
    /// <summary>Ao morrer: explode (valor = parte da vida cheia) ou paga em dobro.</summary>
    ExplodirAoMorrer = 15, OuroEmDobro = 16,
    /// <summary>A habilidade dela falha.</summary>
    Calar = 17,
    /// <summary>Quem a mata se cura (valor = parte da vida cheia).</summary>
    CurarQuemMata = 18
}
