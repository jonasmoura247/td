using UnityEngine;

/// <summary>Tem chance de segurar o golpe no escudo.</summary>
public class MobMorsa : MobController
{
    protected override void Awake()
    {
        chance = 0.45f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(190, 15, 5f);
        base.Start();
    }

    public override bool Defender()
    {
        if (!Sorte()) return base.Defender();
        EfeitoVisual.Tocar("escudo", transform.position, 12f, 40);
        Combinacoes.Avisar(this, "Bloqueou!", Gelo);
        return true;
    }
}
