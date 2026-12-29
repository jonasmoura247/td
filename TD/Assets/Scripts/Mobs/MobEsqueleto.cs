using UnityEngine;

/// <summary>A cada golpe, tem chance de bloquear com o escudo.</summary>
public class MobEsqueleto : MobController
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        vidaMaxima = 80;
        danoBase   = 10;
        movimento.velocidade = 6f;

        base.Start();
    }

    public override bool Defender()
    {
        if (!Sorte()) return false;
        EfeitoVisual.Tocar("escudo", transform.position, 10f, 3, 0f, 0f, transform);
        Combinacoes.Avisar(this, "Bloqueou!", new Color32(176, 206, 236, 255));
        return true;
    }
}
