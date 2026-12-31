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
