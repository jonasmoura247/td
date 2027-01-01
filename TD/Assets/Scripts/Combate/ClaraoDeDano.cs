using System.Linq;
using UnityEngine;

/// <summary>Pisca a criatura por um instante quando ela leva dano. No golpe, o desenho também dá um tranco para o lado; o corpo de verdade não sai do lugar.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class ClaraoDeDano : MonoBehaviour
{
    private const float Duracao = 0.08f, Tranco = 5f / 32f;
    private static readonly int Recuo = Shader.PropertyToID("_Recuo");
    private static Material[] _claros; // tranco para a esquerda, sem tranco, para a direita

    private SpriteRenderer _sprite;
    private Material _normal;
    private float _ate;

    /// <param name="lado">-1 = tranco para a esquerda, 1 = para a direita, 0 = só pisca.</param>
    public static void Piscar(Component quem, int lado = 0)
    {
        if (!quem.TryGetComponent(out SpriteRenderer _)) return;
        if (!quem.TryGetComponent(out ClaraoDeDano c)) c = quem.gameObject.AddComponent<ClaraoDeDano>();
        c._ate = Time.time + Duracao;
        c.enabled = true;
        c._sprite.sharedMaterial = Claro(lado);
    }

    public static Material Claro(int lado)
    {
        if (_claros == null || _claros[0] == null)
        {
            var shader = Resources.Load<Shader>("Efeitos/ClaraoDeDano");
            _claros = new[] { -Tranco, 0f, Tranco }.Select(r => { var m = new Material(shader); m.SetFloat(Recuo, r); return m; }).ToArray();
        }
        return _claros[lado + 1];
    }

    public static Material NormalDe(SpriteRenderer sprite) => sprite.TryGetComponent(out ClaraoDeDano c) ? c._normal : sprite.sharedMaterial;

    /// <summary>Troca o material de sempre, mesmo no meio de um clarão.</summary>
    public static void Vestir(SpriteRenderer sprite, Material material)
    {
        if (sprite.TryGetComponent(out ClaraoDeDano c)) c._normal = material;
        if (c == null || !c.enabled) sprite.sharedMaterial = material;
    }

    private void Awake()
    {
        _sprite = GetComponent<SpriteRenderer>();
        _normal = _sprite.sharedMaterial;
    }

    private void OnEnable() => _sprite.sharedMaterial = Claro(0);
    private void OnDisable() => _sprite.sharedMaterial = _normal;
    private void Update() { if (Time.time >= _ate) enabled = false; }
}
