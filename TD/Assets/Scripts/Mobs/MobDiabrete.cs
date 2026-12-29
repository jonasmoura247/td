using UnityEngine;

/// <summary>Joga fogo de longe e tem chance de sumir na fumaça quando é atingido.</summary>
public class MobDiabrete : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.25f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(50, 9, 11f);
        base.Start();
    }

    public override bool Defender()
    {
        if (!Sorte()) return base.Defender();
        EfeitoVisual.Tocar("poeira", transform.position, 14f, 2)?.Pintar(Fogo);
        Combinacoes.Avisar(this, "Sumiu!", Fogo);
        return true;
    }
}
