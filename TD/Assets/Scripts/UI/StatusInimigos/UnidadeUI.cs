using TMPro;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Troca a placa antiga (HP/DMG) da unidade pela <see cref="BarraDeVida"/> padrão, logo acima da cabeça.</summary>
public class UnidadeUI : MonoBehaviour
{
    private static readonly Vector2 Tamanho = new Vector2(1.75f, 0.25f);
    private const float AcimaDaCabeca = 0.35f;

    public UnidadeController unidade;

    [Header("Placa antiga (desligada no jogo)")]
    public Image barraVidaFill;
    public TextMeshProUGUI textoInfo;

    public BarraDeVida Barra { get; private set; }

    private void Start()
    {
        if (unidade == null || barraVidaFill == null) return;

        var sprite = unidade.GetComponent<SpriteRenderer>();
        Vector3 posicao = unidade.transform.position;
        posicao.y = (sprite != null ? sprite.bounds.max.y : barraVidaFill.transform.position.y) + AcimaDaCabeca;
        // Desliga a placa inteira, inclusive o texto.
        barraVidaFill.GetComponentInParent<Canvas>(true).gameObject.SetActive(false);
        Barra = BarraDeVida.Criar(unidade.transform, posicao, Tamanho,
            () => (float)unidade.GetVidaAtual() / Mathf.Max(1, unidade.vidaMaxima));
    }
}
