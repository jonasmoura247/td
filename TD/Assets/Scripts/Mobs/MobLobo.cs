using UnityEngine;

/// <summary>Corre mais com outros lobos por perto.</summary>
public class MobLobo : MobController
{
    private const float Raio = 5f, PassoPorLobo = 0.12f;
    private const int Maximo = 5;

    protected override float Recarga => 0.5f;

    protected override void Start()
    {
        vidaMaxima = 60;
        danoBase   = 10;
        movimento.velocidade = 12f;
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        EstadoDaUnidade.De(this).Passo = 1f + PassoPorLobo * Mathf.Min(Maximo, Bando(Raio));
        return true;
    }
}
