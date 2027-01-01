using UnityEngine;

/// <summary>Aplica dano em <see cref="IDanificavel"/> e exibe texto flutuante (unidades com opção de procs de runa).</summary>
public static class ServicoAplicacaoDano
{
    private static readonly Color DanoNoJogador = new Color32(255, 92, 74, 255);

    /// <param name="golpe">Falso para o que já está no corpo (queimadura, veneno): disso ninguém desvia.</param>
    /// <param name="tiro">Veio voando (torre, flecha, magia): a barreira segura.</param>
    /// <param name="de">De onde veio, para quem só se fere por um lado. Sem isso, pega em todos.</param>
    /// <returns>Falso se o alvo se defendeu do golpe.</returns>
    public static bool Aplicar(
        IDanificavel alvo,
        Vector3 posicaoFeedback,
        int quantidade,
        PedidoDanoFlutuante pedidoApresentacao,
        bool dispararProcsRunaBestiario,
        bool golpe = true,
        bool tiro = false,
        Vector2? de = null)
    {
        if (alvo == null || quantidade <= 0 || !alvo.EstaVivo)
            return true;

        PedidoDanoFlutuante pedido = pedidoApresentacao;
        int cheio = quantidade;
        if (alvo is UnidadeController blindado)
        {
            if (blindado.Absorver(pedido.Tipo, quantidade)) return false;
            quantidade = blindado.DepoisDaArmadura(quantidade, pedido.Tipo);
            if (quantidade <= 0) return true; // imune
            if (golpe && de is Vector2 lado && (blindado.Aparar(lado) || MobChefeDosHumanos.Segura(blindado, lado))) return false;
            if (golpe && (blindado.Defender() || HabilidadeDoJogador.Escapou(blindado)) || tiro && EstadoDaUnidade.Barrado(blindado)) return false;
            pedido.Armadura = quantidade.CompareTo(cheio);
            if (pedido.Tipo == TipoDanoCombate.Fisico) quantidade = Mathf.CeilToInt(quantidade * ItensDeHeroi.DanoFisicoNo(blindado));
            if (ElementosDaUnidade.Tem(blindado, Elemento.Choque)) quantidade = Mathf.CeilToInt(quantidade * ElementosDaUnidade.DanoComChoque);
            if (EstadoDaUnidade.Marcada(blindado)) quantidade = Mathf.CeilToInt(quantidade * (1f + HabilidadeDoJogador.DanoNoMarcado));
            if (blindado.faccao == Faccao.Inimigo) quantidade = Mathf.RoundToInt(quantidade * (ReliquiaDoJogador.DanoNoInimigo(blindado, pedido.Tipo) + RunaEstadoInimigo.DanoAMais(blindado)));
            quantidade = EstadoDaUnidade.DepoisDoEscudo(blindado, quantidade);
            if (quantidade <= 0) return false;
            pedido.ValorExibicao = quantidade;
        }
        if (pedido.ValorExibicao <= 0)
            pedido.ValorExibicao = quantidade;

        if (alvo is UnidadeController { faccao: Faccao.Jogador } or EstruturasController { faccao: Faccao.Jogador })
            (pedido.UsarCorOverride, pedido.CorOverride) = (true, DanoNoJogador);
        ServicoDanoFlutuante.Mostrar(posicaoFeedback, pedido);

        switch (alvo)
        {
            case UnidadeController unidade:
                unidade.PerderVida(quantidade, dispararProcsRunaBestiario);
                if (golpe)
                {
                    ImpactoDoGolpe.No(unidade, quantidade, pedido.Critico);
                    Combinacoes.AoLevarGolpe(unidade, pedido.Tipo, cheio);
                    HabilidadeDoJogador.AoFerir(unidade);
                }
                break;
            case TorreController torre:
                torre.AplicarDanoSomenteVida(quantidade);
                break;
            case EstruturasController estrutura:
                estrutura.AplicarDanoSomenteVida(quantidade);
                break;
            default:
                alvo.ReceberDano(quantidade);
                break;
        }
        return true;
    }
}
