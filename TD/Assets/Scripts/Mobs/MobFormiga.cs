using UnityEngine;

/// <summary>Quanto mais formigas juntas, mais dano.</summary>
public class MobFormiga : MobController
{
    private const float Raio = 4f, DanoPorFormiga = 0.15f;
    private const int Maximo = 6;

    protected override void Start()
    {
        vidaMaxima = 25;
        danoBase   = 4;
        movimento.velocidade = 8f;
        base.Start();
    }

    public override int GetDanoFinal() => Mathf.RoundToInt(base.GetDanoFinal() * (1f + DanoPorFormiga * Mathf.Min(Maximo, Bando(Raio))));
}
