using UnityEngine;

/// <summary>Porta da mina: o trabalhador entra por ela e some lá dentro até voltar com o ouro. Não acaba.</summary>
public class MinaDeOuro : MonoBehaviour
{
    private static readonly Vector2 Lado = new Vector2(1.1f, -0.9f), Boca = new Vector2(0f, -0.15f);

    /// <summary>Onde ele para antes de entrar, ao lado do carrinho.</summary>
    public Vector2 Frente => (Vector2)transform.position + Lado;
    public Vector2 Porta => (Vector2)transform.position + Boca;
    /// <summary>O morro, no chão: vai da porta para trás. Quem vem por trás dá a volta.</summary>
    public Rect Pedra => new Rect((Vector2)transform.position + new Vector2(-4.4f, 0f), new Vector2(8.8f, 4f));
}
