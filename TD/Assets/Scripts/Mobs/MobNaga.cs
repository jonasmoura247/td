using UnityEngine;

/// <summary>Cospe veneno de longe.</summary>
public class MobNaga : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(130, 14, 7f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
