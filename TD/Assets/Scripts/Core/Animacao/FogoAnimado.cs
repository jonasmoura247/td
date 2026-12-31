using UnityEngine;

/// <summary>Repete uma lista de sprites. Usado nas tochas, na lava do castelo, na água e no moinho.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class FogoAnimado : MonoBehaviour
{
    private const float TempoPorQuadro = 0.1f;

    private Sprite[] _quadros;
    private SpriteRenderer _sprite;
    private float _defasagem;

    public static void Criar(Transform pai, Vector3 posicaoLocal, Sprite[] quadros, int ordem, float defasagem)
    {
        var fogo = new GameObject("Fogo").AddComponent<FogoAnimado>();
        fogo.transform.SetParent(pai, false);
        fogo.transform.localPosition = posicaoLocal;
        fogo._quadros = quadros;
        fogo._defasagem = defasagem;
        fogo._sprite.sprite = quadros[0];
        fogo._sprite.sortingOrder = ordem;
    }

    private void Awake() => _sprite = GetComponent<SpriteRenderer>();
    private void Update() => _sprite.sprite = _quadros[(int)(Time.time / TempoPorQuadro + _defasagem) % _quadros.Length];
}
