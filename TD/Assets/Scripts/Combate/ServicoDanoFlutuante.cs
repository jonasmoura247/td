using UnityEngine;

/// <summary>Ponto único dos números de dano: a cor diz o tipo e o tamanho diz se a armadura segurou.</summary>
public static class ServicoDanoFlutuante
{
    private const float Altura = 2.4f, Espalhar = 0.5f;

    public static void Mostrar(Vector3 posicaoMundo, PedidoDanoFlutuante pedido)
    {
        if (pedido.ValorExibicao <= 0)
            return;

        var mapa = ConfiguracaoTextoDanoFlutuanteMapa.Instancia;
        Color cor = pedido.UsarCorOverride ? pedido.CorOverride
            : mapa != null && mapa.BibliotecaEstilosTipoDano != null ? mapa.BibliotecaEstilosTipoDano.CorDe(pedido.Tipo) : Color.white;
        Vector3 onde = posicaoMundo + new Vector3(Random.Range(-Espalhar, Espalhar), Altura);
        TextoDanoFlutuante.Criar(onde, pedido.ValorExibicao + (pedido.Critico || pedido.Armadura > 0 ? "!" : ""), cor, Tamanho(pedido));
    }

    /// <summary>Crítico e combinação = grande; fraqueza = médio; resistiu = pequeno.</summary>
    public static int Tamanho(PedidoDanoFlutuante p) => p.Critico ? 50 : p.Armadura > 0 ? 40 : p.Armadura < 0 ? 20 : 30;
}
