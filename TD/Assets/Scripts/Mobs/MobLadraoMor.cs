using UnityEngine;

/// <summary>Chefe. Rouba a cada golpe; com o saco cheio, foge pela estrada. Quem o derruba antes recupera o ouro.</summary>
public class MobLadraoMor : MobController
{
    private const int PorGolpe = 12, SacoCheio = 48;
    private const float PressaDaFuga = 1.5f;

    public bool Fugindo { get; private set; }

    protected override void Start()
    {
        Ser(210, 10, 9f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo) => Pegar();

    public override int DanoNoCastelo()
    {
        Pegar();
        return base.DanoNoCastelo();
    }

    private void Pegar()
    {
        if (Fugindo || !Roubar(PorGolpe) || Roubado < SacoCheio) return;
        Fugindo = true;
        if (TryGetComponent(out SistemaIAUnidade ia))
        {
            ia.LimparAlvo();
            ia.enabled = false;
        }
        EstadoDaUnidade.De(this).Passo = PressaDaFuga;
        movimento.DarMeiaVolta();
        Combinacoes.Avisar(this, "Fugiu com o ouro!", Dourado);
    }

    protected override void Update()
    {
        base.Update();
        if (Fugindo && estaVivo && movimento.ChegouAoFim) Destroy(gameObject); // escapou: o ouro foi junto
    }
}
