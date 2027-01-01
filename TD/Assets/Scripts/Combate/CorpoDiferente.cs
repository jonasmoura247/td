using UnityEngine;

/// <summary>Muda só o desenho da unidade: vira estátua de uma cor ou sai do chão. O corpo de verdade fica onde está.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class CorpoDiferente : MonoBehaviour
{
    private static readonly int Altura = Shader.PropertyToID("_Altura"), Cor = Shader.PropertyToID("_Estatua");
    private static Material _material;

    private SpriteRenderer _sprite;
    private Material _normal;
    private MaterialPropertyBlock _bloco;
    private float _altura, _ate;
    private Color _cor;

    public bool EhEstatua => Time.time < _ate;
    public float AlturaDoChao => _altura;

    /// <summary>Nulo em quem não tem desenho.</summary>
    public static CorpoDiferente De(UnidadeController u) =>
        u.TryGetComponent(out CorpoDiferente c) ? c : u.TryGetComponent(out SpriteRenderer _) ? u.gameObject.AddComponent<CorpoDiferente>() : null;

    private void Awake()
    {
        _sprite = GetComponent<SpriteRenderer>();
        _bloco = new MaterialPropertyBlock();
        if (_material == null) _material = new Material(Resources.Load<Shader>("Efeitos/CorpoDiferente"));
    }

    public void VirarEstatua(Color cor, float segundos)
    {
        (_cor, _ate) = (cor, Time.time + segundos);
        Mostrar();
    }

    public void Erguer(float altura)
    {
        _altura = Mathf.Round(altura * 32f) / 32f; // pixel inteiro
        Mostrar();
    }

    private void Update()
    {
        if (_ate <= 0f || EhEstatua) return;
        _ate = 0f;
        Mostrar();
    }

    private void Mostrar()
    {
        bool diferente = EhEstatua || _altura > 0f;
        if (diferente && _normal == null)
        {
            _normal = ClaraoDeDano.NormalDe(_sprite);
            ClaraoDeDano.Vestir(_sprite, _material);
        }
        else if (!diferente && _normal != null)
        {
            ClaraoDeDano.Vestir(_sprite, _normal);
            _normal = null;
        }
        _sprite.GetPropertyBlock(_bloco);
        _bloco.SetFloat(Altura, _altura);
        _bloco.SetColor(Cor, EhEstatua ? _cor : Color.clear);
        _sprite.SetPropertyBlock(_bloco);
    }
}
