using UnityEngine;

/// <summary>O que as runas fazem quando a criatura leva um golpe do jogador.</summary>
public static class BestiarioDanoEcoRuna
{
    public static void TentarAposDanoDoJogador(UnidadeController alvo, int quantidadeRecebida)
    {
        if (alvo == null || !alvo.EstaVivo || quantidadeRecebida <= 0)
            return;
        if (alvo.faccao != Faccao.Inimigo)
            return;

        if (!alvo.TryGetComponent(out RunaEstadoInimigo st))
            return;
        foreach (BestiarioRunaDef runa in st.Runas)
        {
            if (!alvo.EstaVivo) return;
            if (Random.value >= runa.parametroChance) continue;
            switch (runa.tipoEfeito)
            {
                case TipoEfeitoRuna.DanoEcoAoReceberDano:
                    Extra(alvo, Mathf.CeilToInt(runa.parametroValor * alvo.vidaMaxima), false);
                    break;
                case TipoEfeitoRuna.CriticoAoReceberDano:
                    Extra(alvo, Mathf.CeilToInt((runa.parametroValor - 1f) * quantidadeRecebida), true);
                    break;
                case TipoEfeitoRuna.VenenoAoReceberDano:
                    ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(st.Veneno);
                    break;
            }
        }
    }

    private static void Extra(UnidadeController alvo, int dano, bool critico)
    {
        dano = Mathf.Max(1, dano);
        ServicoAplicacaoDano.Aplicar(alvo, alvo.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.EcoRuna, critico), dispararProcsRunaBestiario: false, golpe: false);
    }
}
