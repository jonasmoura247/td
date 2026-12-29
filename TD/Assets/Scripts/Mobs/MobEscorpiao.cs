using UnityEngine;

/// <summary>A ferroada tem chance de envenenar.</summary>
public class MobEscorpiao : MobController
{
    protected override void Awake()
    {
        chance = 0.45f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(110, 13, 8f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
