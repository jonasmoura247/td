using UnityEngine;

/// <summary>Quem está mais embaixo na tela é desenhado na frente. O pivô do sprite precisa ficar no pé.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class OrdemPorProfundidade : MonoBehaviour
{
    private const float PassosPorUnidade = 16f;

    private SpriteRenderer _sprite;

    public static int Calcular(float y) => -Mathf.RoundToInt(y * PassosPorUnidade);

    private void Awake() => _sprite = GetComponent<SpriteRenderer>();
    private void LateUpdate() => _sprite.sortingOrder = Calcular(transform.position.y);
}
