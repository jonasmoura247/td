using UnityEngine;

/// <summary>Pisca a criatura por um instante quando ela leva dano.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class ClaraoDeDano : MonoBehaviour
{
    private const float Duracao = 0.08f;
    private static Material _claro;

    private SpriteRenderer _sprite;
    private Material _normal;
    private float _ate;

    public static void Piscar(Component quem)
    {
        if (!quem.TryGetComponent(out SpriteRenderer _)) return;
        if (!quem.TryGetComponent(out ClaraoDeDano c)) c = quem.gameObject.AddComponent<ClaraoDeDano>();
        c._ate = Time.time + Duracao;
        c.enabled = true;
    }

    private void Awake()
    {
        if (_claro == null) _claro = new Material(Resources.Load<Shader>("Efeitos/ClaraoDeDano"));
        _sprite = GetComponent<SpriteRenderer>();
        _normal = _sprite.sharedMaterial;
    }

    private void OnEnable() => _sprite.sharedMaterial = _claro;
    private void OnDisable() => _sprite.sharedMaterial = _normal;
    private void Update() { if (Time.time >= _ate) enabled = false; }
}
