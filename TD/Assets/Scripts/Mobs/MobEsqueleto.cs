using UnityEngine;

/// <summary>O escudo segura os 3 primeiros golpes.</summary>
public class MobEsqueleto : MobController
{
    private int _escudo = 3;

    protected override void Start()
    {
        vidaMaxima = 80;
        danoBase   = 10;
        movimento.velocidade = 6f;

        base.Start();
    }

    public override bool Defender()
    {
        if (_escudo <= 0) return false;
        _escudo--;
        EfeitoVisual.Tocar("escudo", transform.position, 10f, 3, 0f, 0f, transform);
        Combinacoes.Avisar(this, _escudo > 0 ? "Bloqueou!" : "Escudo quebrado!", new Color32(176, 206, 236, 255));
        return true;
    }
}
