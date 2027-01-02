using UnityEngine;

/// <summary>
/// Primeiro herói do jogo: o Pirata.
/// Reutiliza toda a infraestrutura existente (UnidadeController, SistemaIAUnidade,
/// MovimentoUnidade, AnimadorCriatura).
/// Facção: Jogador. Raridade: Azul.
/// </summary>
[RequireComponent(typeof(SistemaIAUnidade))]
[RequireComponent(typeof(MovimentoUnidade))]
public class HeroiPirataController : UnidadeController
{
    [Tooltip("O que sai da arma de fogo.")]
    [SerializeField] private GameObject bala;

    public override float AlcanceDeTiro => ItensDeHeroi.AlcanceDe(this);

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (AlcanceDeTiro > 0f) Atirar(bala, alvo.transform, GetDanoAtaque());
        else base.ExecutarAtaqueIA(alvo);
    }

    protected override void Awake()
    {
        base.Awake();
        faccao = Faccao.Jogador;
    }

    public override bool Defender()
    {
        if (!HabilidadeDoJogador.Sorte(ItensDeHeroi.ChanceDeBloquear(this))) return false;
        Combinacoes.Avisar(this, "Bloqueou!", Color.white);
        return true;
    }
}
