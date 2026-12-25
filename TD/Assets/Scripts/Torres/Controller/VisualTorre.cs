using UnityEngine;

/// <summary>Desenha a torre no estilo da raça do jogador.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class VisualTorre : MonoBehaviour
{
    [Tooltip("Um sprite por raça, na ordem de TipoRaca.")]
    [SerializeField] private Sprite[] porRaca;

    public Sprite Atual => porRaca != null && porRaca.Length > (int)PerfilJogadorAtivo.Raca ? porRaca[(int)PerfilJogadorAtivo.Raca] : null;

    public void Configurar(Sprite[] sprites) => porRaca = sprites;

    private void Awake()
    {
        if (Atual != null) GetComponent<SpriteRenderer>().sprite = Atual;
    }
}
