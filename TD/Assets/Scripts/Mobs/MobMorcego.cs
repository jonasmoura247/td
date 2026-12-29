using UnityEngine;

/// <summary>Voa e tem chance de jogar fumaça nos olhos da tropa, que ataca devagar.</summary>
public class MobMorcego : MobController
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(45, 9, 12f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (!Sorte()) return;
        EstadoDaUnidade.De(alvo).Desacelerar(0.6f, 2.5f, "tonto");
        Combinacoes.Avisar(alvo, "Fumaça!", Cinza);
    }
}
