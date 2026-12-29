using UnityEngine;

/// <summary>Cada golpe na muralha dói mais que o anterior.</summary>
public class MobMinotauro : MobController
{
    private const float AumentoPorGolpe = 0.2f;
    private const int Maximo = 10;

    private int _golpes;

    protected override void Start()
    {
        vidaMaxima = 280;
        danoBase   = 25;
        movimento.velocidade = 5f;
        base.Start();
    }

    public override int DanoNoCastelo()
    {
        if (_golpes == 1) EstadoDaUnidade.De(this).Enfurecer(1f, 3600f); // só a marca: daqui em diante cresce
        return Mathf.RoundToInt(GetDanoAtaque() * (1f + AumentoPorGolpe * Mathf.Min(Maximo, _golpes++)));
    }
}
