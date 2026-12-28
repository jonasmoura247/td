using UnityEngine;

public class MobEspantalho : MobController
{
    protected override void Start()
    {
        vidaMaxima = 120;
        danoBase   = 9;
        movimento.velocidade = 5f;

        base.Start();
    }
}
