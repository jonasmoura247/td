using UnityEngine;

public class MobOgre : MobController
{
    protected override void Start()
    {
        vidaMaxima = 350;
        danoBase   = 22;
        movimento.velocidade = 4f;

        base.Start();
    }
}
