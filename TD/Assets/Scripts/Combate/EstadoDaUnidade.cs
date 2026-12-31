using UnityEngine;

/// <summary>O que as habilidades fazem com uma unidade por um tempo: atordoar, assustar, prender na teia, enfurecer.</summary>
[RequireComponent(typeof(UnidadeController))]
[DefaultExecutionOrder(1000)] // corrige a velocidade depois que movimento, IA e patrulha já decidiram
public class EstadoDaUnidade : MonoBehaviour
{
    public const float Descanso = 4f; // depois de um susto ou atordoamento, este tempo livre de outro
    public const float EntreTravas = 0.5f; // levar muitos golpes seguidos não pode parar ninguém de vez
    private const float VelocidadeDaFuga = 4.5f;
    private const int NaFrente = 40; // a marca aparece mesmo no meio do bolo

    private UnidadeController _unidade;
    private SistemaIAUnidade _ia;
    private Rigidbody2D _rb;
    private bool _presa, _iaLigada;
    private float _presaAte = -Descanso, _lentaAte, _ritmoDaTeia = 1f, _furiaAte, _dano = 1f, _golpe = 1f, _voltaEm, _pressa = 1f, _pressaAte, _protegidaAte, _travadaAte = -EntreTravas, _barradaAte;
    private Vector2 _muro, _beira;
    private Vector2 _fuga;
    private EfeitoVisual _marca;

    /// <summary>Passo de quem corre em bando. 1 = normal.</summary>
    public float Passo { get; set; } = 1f;
    public bool Presa => _presa;
    /// <summary>Correria que outro passou para ela (uivo, rastro de gelo). Não soma: vale a última.</summary>
    public float Pressa => Time.time < _pressaAte ? _pressa : 1f;
    public float Ritmo => (Time.time < _lentaAte ? _ritmoDaTeia : 1f) * RitmoDosElementos;
    /// <summary>Lentidão do frio e do óleo.</summary>
    public float RitmoDosElementos { get; set; } = 1f;
    public float Dano => Time.time < _furiaAte ? _dano : 1f;
    /// <summary>Quantas vezes mais rápido ela bate; não muda o passo.</summary>
    public float PressaNoGolpe => Time.time < _furiaAte ? _golpe : 1f;

    public static EstadoDaUnidade De(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) ? e : u.gameObject.AddComponent<EstadoDaUnidade>();

    private void Awake()
    {
        _unidade = GetComponent<UnidadeController>();
        _ia = GetComponent<SistemaIAUnidade>();
        _rb = GetComponent<Rigidbody2D>();
    }

    /// <summary>Não anda nem ataca. Falso se ainda descansa do último.</summary>
    public bool Atordoar(float segundos, string marca = "tonto") => Prender(segundos, marca, 8f);

    /// <summary>Corre para longe de <paramref name="de"/> e volta.</summary>
    public bool Assustar(Vector2 de, float segundos)
    {
        if (!Prender(segundos, "medo", 10f)) return false;
        Vector2 longe = (Vector2)transform.position - de;
        _fuga = (longe.sqrMagnitude > 0.01f ? longe.normalized : Vector2.right) * VelocidadeDaFuga;
        _voltaEm = Time.time + segundos / 2f;
        return true;
    }

    private bool Prender(float segundos, string marca, float fps)
    {
        if (!_unidade.EstaVivo || _presa || Time.time < _presaAte + Descanso) return false;
        (_presa, _presaAte, _fuga) = (true, Time.time + segundos, Vector2.zero);
        _iaLigada = _ia != null && _ia.enabled;
        if (_iaLigada)
        {
            _ia.LimparAlvo();
            _ia.enabled = false;
        }
        _unidade.enabled = false; // quem atira sem IA decide no próprio Update
        _marca = EfeitoVisual.Tocar(marca, transform.position, fps, NaFrente, segundos, 0f, transform);
        return true;
    }

    /// <summary>O instante parado de quem levou o golpe. Falso se acabou de ter um.</summary>
    public bool Travar(float segundos)
    {
        if (Time.time < _travadaAte + EntreTravas) return false;
        _travadaAte = Time.time + segundos;
        return true;
    }

    /// <summary>Tem um muro na frente (e a beira dele ao lado): não avança, mas luta e abre espaço para quem está junto.</summary>
    public void Barrar(Vector2 frente, Vector2 beira, float segundos) => (_muro, _beira, _barradaAte) = (frente, beira, Time.time + segundos);

    /// <summary>Acaba antes da hora (o gelo quebrou ou derreteu).</summary>
    public void Soltar()
    {
        if (!_presa) return;
        _presaAte = Time.time;
        if (_marca != null) Destroy(_marca.gameObject);
    }

    /// <summary>Anda e ataca neste ritmo (0.5 = metade).</summary>
    public void Desacelerar(float ritmo, float segundos, string marca = "teia")
    {
        if (Time.time >= _lentaAte) EfeitoVisual.Tocar(marca, transform.position, 1f, -1, segundos, 0f, transform);
        (_ritmoDaTeia, _lentaAte) = (ritmo, Time.time + segundos);
    }

    public void Acelerar(float pressa, float segundos) => (_pressa, _pressaAte) = (pressa, Time.time + segundos);

    /// <summary>Barreira: nenhum tiro pega por um tempo.</summary>
    public void Proteger(float segundos)
    {
        _protegidaAte = Time.time + segundos;
        EfeitoVisual.Tocar("escudo", transform.position, 6f, NaFrente, segundos, 0f, transform);
    }

    public static bool Barrado(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && Time.time < e._protegidaAte;

    /// <summary>Uma fúria mais fraca e que acabaria antes não estraga a que já está valendo.</summary>
    public void Enfurecer(float dano, float segundos, float golpe = 1f)
    {
        if (Time.time + segundos <= _furiaAte && dano <= _dano && golpe <= _golpe) return;
        if (Time.time >= _furiaAte) EfeitoVisual.Tocar("furia", transform.position, 4f, NaFrente, segundos, 0f, transform);
        (_dano, _golpe, _furiaAte) = (dano, golpe, Time.time + segundos);
    }

    private void Update()
    {
        if (!_presa || Time.time < _presaAte) return;
        _presa = false;
        _unidade.enabled = true;
        if (_iaLigada) _ia.enabled = true;
    }

    private void FixedUpdate()
    {
        if (_rb == null || !_unidade.EstaVivo) return;
        _rb.linearVelocity = _presa ? (Time.time < _voltaEm ? _fuga : -_fuga) : Time.time < _travadaAte ? Vector2.zero : _rb.linearVelocity * (Ritmo * Passo * Pressa);
        if (Time.time >= _barradaAte) return;
        foreach (Vector2 lado in new[] { _muro, _beira }) _rb.linearVelocity -= lado * Mathf.Max(0f, Vector2.Dot(_rb.linearVelocity, lado));
    }
}
