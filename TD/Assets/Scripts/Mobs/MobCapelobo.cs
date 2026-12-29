using UnityEngine;

/// <summary>O couro segura fogo, veneno e magia: só o golpe físico entra cheio. Fere mais fundo quem já apanhou.</summary>
public class MobCapelobo : MobController
{
    protected override void Start()
    {
        Ser(170, 17, 7f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (alvo.GetVidaAtual() * 2 < alvo.vidaMaxima) ServicoAplicacaoDano.Aplicar(alvo, alvo.transform.position, danoBase / 2, PedidoDanoFlutuante.Criar(danoBase / 2, TipoDanoCombate.Fisico), true);
    }
}
