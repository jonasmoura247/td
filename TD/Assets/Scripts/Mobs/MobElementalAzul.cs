using UnityEngine;

/// <summary>Chefe. Fogo nele não fere: vira vida. O golpe dele tem chance de queimar.</summary>
public class MobElementalAzul : MobController
{
    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(520, 26, 6f);
        base.Start();
    }

    public override bool Absorver(TipoDanoCombate tipo, int quantidade)
    {
        if (tipo != TipoDanoCombate.Fogo) return false;
        CurarVida(quantidade);
        TextoDanoFlutuante.Criar(transform.position + Vector3.up * 3f, "+" + quantidade, Gelo, 36, 1f);
        return true;
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
