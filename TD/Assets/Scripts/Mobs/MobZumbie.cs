using UnityEngine;

public class MobZumbie : MobController
{
    protected override void Start()
    {
        vidaMaxima = 150;
        danoBase   = 12;
        movimento.velocidade = 4f;

        var regen = gameObject.AddComponent<RegeneracaoVida>();
        regen.vidaPorSegundo = 5f;

        base.Start();
    }
}
