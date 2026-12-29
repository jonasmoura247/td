using UnityEngine;

/// <summary>Voa, atira o ferrão de longe e tem chance de envenenar.</summary>
public class MobVespa : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.35f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(40, 8, 11f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
