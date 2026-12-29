using UnityEngine;

/// <summary>A mordida tem chance de pôr fogo na tropa.</summary>
public class MobCao : MobController
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(95, 13, 12f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
