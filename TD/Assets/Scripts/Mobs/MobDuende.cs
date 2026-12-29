using UnityEngine;

/// <summary>Tem chance de roubar ouro a cada golpe. Devolve tudo quando cai.</summary>
public class MobDuende : MobController
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(45, 6, 12f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Roubar(5);
    }

    public override int DanoNoCastelo()
    {
        if (Sorte()) Roubar(5);
        return base.DanoNoCastelo();
    }
}
