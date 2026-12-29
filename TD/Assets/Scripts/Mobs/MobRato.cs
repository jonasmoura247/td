using UnityEngine;

/// <summary>Desvia do primeiro golpe.</summary>
public class MobRato : MobController
{
    private bool _desviou;

    protected override void Start()
    {
        vidaMaxima = 35;
        danoBase   = 6;
        movimento.velocidade = 14f;
        base.Start();
    }

    public override bool Defender()
    {
        if (_desviou) return false;
        _desviou = true;
        EfeitoVisual.Tocar("poeira", transform.position, 14f, 2);
        Combinacoes.Avisar(this, "Desviou!", new Color32(226, 232, 240, 255));
        return true;
    }
}
