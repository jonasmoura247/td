using UnityEngine;

/// <summary>A cada golpe, tem chance de desviar.</summary>
public class MobRato : MobController
{
    protected override void Awake()
    {
        chance = 0.35f;
        base.Awake();
    }

    protected override void Start()
    {
        vidaMaxima = 35;
        danoBase   = 6;
        movimento.velocidade = 14f;
        base.Start();
    }

    public override bool Defender()
    {
        if (!Sorte()) return false;
        EfeitoVisual.Tocar("poeira", transform.position, 14f, 2);
        Combinacoes.Avisar(this, "Desviou!", new Color32(226, 232, 240, 255));
        return true;
    }
}
