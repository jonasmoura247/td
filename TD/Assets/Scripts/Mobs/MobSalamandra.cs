using UnityEngine;

/// <summary>Atravessa a lava em linha reta e cospe fogo de longe.</summary>
public class MobSalamandra : MobAtirador
{
    public override bool Voa => false; // vai reto, mas nada: a espada alcança

    protected override void Awake()
    {
        chance = 0.3f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(110, 13, 7f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
