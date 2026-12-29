using UnityEngine;

/// <summary>Cospe fogo de longe e cresce quando tem fogo por perto, em qualquer um.</summary>
public class MobBoitata : MobAtirador
{
    private const int VidaPorFogo = 20;

    private int _cresceu;

    protected override float Recarga => 3f;

    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(240, 18, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        bool fogo = EmVolta(7f).Exists(Queima) || Aliados(7f).Exists(Queima);
        if (!fogo || _cresceu >= 8) return false;
        _cresceu++;
        transform.localScale *= 1.05f;
        vidaMaxima += VidaPorFogo;
        CurarVida(VidaPorFogo * 2);
        danoBase += 2;
        Combinacoes.Avisar(this, "Cresceu!", Fogo);
        return true;
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
