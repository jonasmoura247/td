using UnityEngine;

/// <summary>Tem chance de congelar a tropa que acerta.</summary>
public class MobCavaleiro : MobController
{
    protected override void Awake()
    {
        chance = 0.3f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(220, 18, 5f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte() && EstadoDaUnidade.De(alvo).Atordoar(1.4f, "gelo")) Combinacoes.Avisar(alvo, "Congelada!", Gelo);
    }
}
