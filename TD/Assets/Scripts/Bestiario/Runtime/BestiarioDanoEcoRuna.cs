using System.Linq;
using UnityEngine;

/// <summary>O que as runas fazem quando a criatura leva um golpe do jogador.</summary>
public static class BestiarioDanoEcoRuna
{
    private const float RaioDoEstouro = 3f;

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
            if (alvo.GetVidaAtual() <= 0 && runa.tipoEfeito != TipoEfeitoRuna.Saltar) continue; // já caiu com este golpe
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
                case TipoEfeitoRuna.Queimar:
                    ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TipoEfeitoStatusDot.Queimadura));
                    break;
                case TipoEfeitoRuna.Gelar: ElementosDaUnidade.De(alvo).Aplicar(Elemento.Frio); break;
                case TipoEfeitoRuna.Eletrocutar: ElementosDaUnidade.De(alvo).Aplicar(Elemento.Choque); break;
                case TipoEfeitoRuna.Sangrar: ElementosDaUnidade.De(alvo).Aplicar(Elemento.Sangramento); break;
                case TipoEfeitoRuna.Olear: ElementosDaUnidade.De(alvo).Aplicar(Elemento.Oleo); break;
                case TipoEfeitoRuna.Atordoar: EstadoDaUnidade.De(alvo).Atordoar(runa.parametroValor); break;
                case TipoEfeitoRuna.Assustar: EstadoDaUnidade.De(alvo).Assustar(NaFrente(alvo), runa.parametroValor); break;
                case TipoEfeitoRuna.Saltar: Saltar(alvo, quantidadeRecebida); break;
            }
        }
    }

    private static Vector2 NaFrente(UnidadeController u) => (Vector2)u.transform.position + (u.TryGetComponent(out Rigidbody2D rb) ? rb.linearVelocity.normalized : Vector2.zero);

    private static void Saltar(UnidadeController de, int dano)
    {
        Vector3 aqui = de.transform.position;
        UnidadeController outra = Combinacoes.Vizinhos(aqui, TiroDeTorre.RaioDoSalto, Faccao.Inimigo).Where(v => v != de).OrderBy(v => Vector2.Distance(aqui, v.transform.position)).FirstOrDefault();
        if (outra == null) return;
        Combinacoes.Ligar(aqui, outra.transform.position);
        Combinacoes.Ferir(outra, dano, ElementosDaUnidade.Raio);
    }

    /// <summary>A criatura caiu: a explosão da runa pega quem está em volta.</summary>
    public static void AoMorrer(UnidadeController u)
    {
        if (!RunaEstadoInimigo.Saiu(u, TipoEfeitoRuna.ExplodirAoMorrer)) return;
        int dano = Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * RunaEstadoInimigo.Valor(u, TipoEfeitoRuna.ExplodirAoMorrer)));
        EfeitoVisual.Tocar("fogo", u.transform.position, 16f, 24);
        Combinacoes.Avisar(u, "Estourou!", ElementosDaUnidade.Fogo);
        foreach (UnidadeController v in Combinacoes.Vizinhos(u.transform.position, RaioDoEstouro, Faccao.Inimigo))
            if (v != u) Combinacoes.Ferir(v, dano, ElementosDaUnidade.Fogo);
    }

    private static void Extra(UnidadeController alvo, int dano, bool critico)
    {
        dano = Mathf.Max(1, dano);
        ServicoAplicacaoDano.Aplicar(alvo, alvo.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.EcoRuna, critico), dispararProcsRunaBestiario: false, golpe: false);
    }
}
