/// <summary>Salta e crava a lança: ataque corpo a corpo padrão.</summary>
public class MobAmazona : MobController
{
    protected override void Start()
    {
        vidaMaxima = 70;
        danoBase   = 16;
        movimento.velocidade = 7f;
        base.Start();
    }
}
