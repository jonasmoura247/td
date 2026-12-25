using UnityEngine;

/// <summary>
/// Quem está mais embaixo na tela é desenhado na frente. Vale o pé: o pivô, se ele já estiver no pé, ou a base do sprite.
/// </summary>
[DisallowMultipleComponent]
[RequireComponent(typeof(SpriteRenderer))]
public class OrdemPorProfundidade : MonoBehaviour
{
    /// <summary>Projéteis e prévias de construção: acima de todo o cenário, abaixo da barra de vida (1500).</summary>
    public const int AcimaDeTudo = 1450;

    private const float PassosPorUnidade = 16f;
    private const int Meio = 700; // chão antigo fica na ordem 0

    private SpriteRenderer[] _sprites;
    private int[] _diferencas;
    private float _pe;

    public static int Calcular(float y) => Mathf.Clamp(Meio - Mathf.RoundToInt(y * PassosPorUnidade), 10, 1400);

    private void Awake()
    {
        var raiz = GetComponent<SpriteRenderer>();
        _sprites = GetComponentsInChildren<SpriteRenderer>(true);
        _diferencas = System.Array.ConvertAll(_sprites, s => s.sortingOrder - raiz.sortingOrder);

        Sprite sprite = raiz.sprite;
        if (sprite != null && sprite.pivot.y > sprite.rect.height * 0.3f) _pe = raiz.bounds.min.y - transform.position.y;
        LateUpdate();
    }

    private void LateUpdate()
    {
        int ordem = Calcular(transform.position.y + _pe);
        for (int i = 0; i < _sprites.Length; i++)
            if (_sprites[i] != null) _sprites[i].sortingOrder = ordem + _diferencas[i];
    }
}
