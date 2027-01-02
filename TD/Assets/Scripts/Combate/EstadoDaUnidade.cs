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
    private Vector2 _muro, _beira, _empurrao;
    private float _semCuraAte, _empurraoAte, _sumidaAte, _vistaAte, _marcadaAte;
    private bool _fantasma, _apagada, _cega;
    private float _vista, _escudoAte, _viradaAte;
    private int _escudo;
    private EfeitoVisual _escudoNoCorpo, _feitico;
    private UnidadeController _quemVirou;
    private const float TempoDoEmpurrao = .25f, VistaAoAtacar = .5f;
    private static readonly Color CorDoEscudo = new Color32(255, 214, 90, 255), CorDoFeitico = new Color32(160, 230, 90, 255), CorSemCura = new Color32(190, 90, 255, 255);
    private static readonly Color Apagada = new(.62f, .8f, 1f, .4f);
    private float _semAtaqueAte, _azarAte, _chanceDeErrar, _fracaAte, _fraqueza = 1f;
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
    public float Dano => (Time.time < _furiaAte ? _dano : 1f) * (Time.time < _fracaAte ? _fraqueza : 1f) * Rancor;
    /// <summary>Dano que cresce a cada companheira que cai (Frasco escuro).</summary>
    public float Rancor { get; set; } = 1f;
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
    public bool Atordoar(float segundos, string marca = "tonto") => !(marca.StartsWith("gel") && ItensDeHeroi.ImuneAoGelo(_unidade)) && Prender(segundos, marca, 8f);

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

    /// <summary>Presa no chão, mas ainda luta.</summary>
    public void Enraizar(float segundos, string marca = "raiz")
    {
        _travadaAte = Mathf.Max(_travadaAte, Time.time + segundos);
        EfeitoVisual.Tocar(marca, transform.position, 1f, NaFrente, segundos, 0f, transform);
    }

    /// <summary>Joga para trás: contra o próprio passo ou, parada, para longe de quem bateu.</summary>
    public void Empurrar(Vector2 longe, float distancia)
    {
        if (_presa || Time.time < _empurraoAte + EntreTravas || _rb == null) return;
        Vector2 passo = _rb.linearVelocity, para = passo.sqrMagnitude > .1f ? -passo : longe;
        if (para.sqrMagnitude < .0001f) para = Vector2.right;
        (_empurrao, _empurraoAte) = (para.normalized * (distancia / TempoDoEmpurrao), Time.time + TempoDoEmpurrao);
        EfeitoVisual.Tocar("poeira", transform.position, 14f, 2);
    }

    /// <summary>Marcada, leva mais dano de tudo.</summary>
    public void Marcar(float segundos)
    {
        if (Time.time >= _marcadaAte && EfeitoVisual.Tocar("marca", transform.position, 1f, NaFrente, segundos, 0f, transform) is EfeitoVisual m) m.Desvio = Vector3.up * 3.2f;
        _marcadaAte = Time.time + segundos;
    }
    public static bool Marcada(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && Time.time < e._marcadaAte;

    /// <summary>Nada a cura por um tempo.</summary>
    public void ProibirCura(float segundos)
    {
        if (Time.time >= _semCuraAte && EfeitoVisual.Tocar("cura", transform.position, 1f, NaFrente, 1f, 0f, transform) is EfeitoVisual m) m.Pintar(CorSemCura).Desvio = Vector3.up * 3.2f;
        _semCuraAte = Time.time + segundos;
    }
    public static bool SemCura(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && Time.time < e._semCuraAte;

    /// <summary>Perde o golpe que estava dando e não começa outro por um tempo. Ainda anda.</summary>
    public void Interromper(float segundos)
    {
        _semAtaqueAte = Time.time + segundos;
        if (TryGetComponent(out AnimadorCriatura animador)) animador.PararGolpe();
        EfeitoVisual.Tocar("medo", transform.position, 8f, NaFrente, segundos, 0f, transform);
    }
    public static bool SemAtaque(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && Time.time < e._semAtaqueAte;

    /// <summary>Azar: cada golpe ou tiro dela tem esta chance de falhar.</summary>
    public void Azarar(float chance, float segundos)
    {
        if (Time.time >= _azarAte && EfeitoVisual.Tocar("marca", transform.position, 1f, NaFrente, segundos, 0f, transform) is EfeitoVisual m) m.Pintar(CorSemCura).Desvio = Vector3.up * 3.2f;
        (_chanceDeErrar, _azarAte) = (chance, Time.time + segundos);
    }

    /// <summary>Erra o próximo golpe ou tiro.</summary>
    public void Cegar()
    {
        if (_cega) return;
        _cega = true;
        Combinacoes.Avisar(_unidade, "Cegou!", CorSemCura);
    }

    private UnidadeController _insiste;
    private int _seguidos;
    /// <summary>Quantas vezes já bateu neste mesmo alvo sem trocar.</summary>
    public int GolpesSeguidosEm(UnidadeController alvo) => _insiste == alvo ? _seguidos : 0;
    public void BateuEm(UnidadeController alvo) => (_insiste, _seguidos) = (alvo, GolpesSeguidosEm(alvo) + 1);

    /// <summary>O azar, a cegueira ou o Chapéu de palha pegou neste golpe?</summary>
    public static bool Errou(UnidadeController u)
    {
        if (u == null) return false;
        bool errou = u.TryGetComponent(out EstadoDaUnidade e) && (e._cega || Time.time < e._azarAte && Random.value < e._chanceDeErrar);
        if (errou) e._cega = false;
        if (!errou && !ReliquiaDoJogador.ErrouOTiro(u)) return false;
        Combinacoes.Avisar(u, "Errou!", CorSemCura);
        return true;
    }

    /// <summary>Bate mais fraco por um tempo (0.5 = metade). Verdadeiro se ainda não estava fraca.</summary>
    public bool Enfraquecer(float sobra, float segundos)
    {
        bool nova = Time.time >= _fracaAte;
        (_fraqueza, _fracaAte) = (sobra, Time.time + segundos);
        return nova;
    }

    /// <summary>Ninguém consegue mirar nela por um tempo.</summary>
    public void Sumir(float segundos) => _sumidaAte = Time.time + segundos;

    /// <summary>Só aparece quando ataca, e fica à vista por <paramref name="vista"/> segundos.</summary>
    public void VirarFantasma(float vista = VistaAoAtacar)
    {
        _vista = vista;
        if (_fantasma) return;
        _fantasma = true;
        _unidade.OnAtaqueExecutado += () => _vistaAte = Time.time + _vista;
    }

    private bool Sumida => Time.time < _sumidaAte || _fantasma && Time.time >= _vistaAte;
    public static bool Invisivel(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && e.Sumida;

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
        if (ItensDeHeroi.ImuneAoGelo(_unidade)) return;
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

    /// <summary>Escudo que aguenta certa quantidade de dano de qualquer tipo. Não soma: vale o último.</summary>
    public void Escudar(int aguenta, float segundos)
    {
        TirarEscudo();
        (_escudo, _escudoAte) = (aguenta, Time.time + segundos);
        _escudoNoCorpo = EfeitoVisual.Tocar("escudo", transform.position, 6f, NaFrente, segundos, 0f, transform)?.Pintar(CorDoEscudo);
    }

    private void TirarEscudo()
    {
        _escudoAte = 0f;
        if (_escudoNoCorpo != null) Destroy(_escudoNoCorpo.gameObject);
    }

    /// <summary>O dano que passa do escudo.</summary>
    public static int DepoisDoEscudo(UnidadeController u, int dano)
    {
        if (!u.TryGetComponent(out EstadoDaUnidade e) || Time.time >= e._escudoAte) return dano;
        int segura = Mathf.Min(dano, e._escudo);
        e._escudo -= segura;
        if (e._escudo > 0) return dano - segura;
        e.TirarEscudo();
        Combinacoes.Avisar(u, "Escudo quebrou!", CorDoEscudo);
        return dano - segura;
    }

    public bool Virada { get; private set; }
    public static bool EstaVirada(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && e.Virada;

    /// <summary>Luta do outro lado até o tempo acabar ou <paramref name="quem"/> cair.</summary>
    public void Virar(UnidadeController quem, float segundos)
    {
        if (Virada || !_unidade.EstaVivo) return;
        (Virada, _quemVirou, _viradaAte) = (true, quem, Time.time + segundos);
        TrocarDeLado();
        _feitico = EfeitoVisual.Tocar("furia", transform.position, 4f, NaFrente, segundos, 0f, transform)?.Pintar(CorDoFeitico);
    }

    public void Desvirar()
    {
        if (!Virada) return;
        Virada = false;
        TrocarDeLado();
        if (_feitico != null) Destroy(_feitico.gameObject);
    }

    private void TrocarDeLado()
    {
        _unidade.faccao = _unidade.faccao == Faccao.Jogador ? Faccao.Inimigo : Faccao.Jogador;
        gameObject.layer = LayerMask.NameToLayer(_unidade.faccao == Faccao.Jogador ? "Jogador" : "Inimigo");
        if (_ia != null) _ia.TrocarDeLado();
    }

    /// <summary>Uma fúria mais fraca e que acabaria antes não estraga a que já está valendo.</summary>
    public void Enfurecer(float dano, float segundos, float golpe = 1f)
    {
        if (Time.time + segundos <= _furiaAte && dano <= _dano && golpe <= _golpe) return;
        if (Time.time >= _furiaAte) EfeitoVisual.Tocar("furia", transform.position, 4f, NaFrente, segundos, 0f, transform);
        (_dano, _golpe, _furiaAte) = (dano, golpe, Time.time + segundos);
    }

    private void Update()
    {
        if (_apagada != Sumida)
        {
            _apagada = !_apagada;
            ControladorEfeitosStatusUnidade.De(_unidade).Tingir(_apagada ? Apagada : Color.white);
        }
        if (Virada && (Time.time >= _viradaAte || _quemVirou == null || !_quemVirou.EstaVivo)) Desvirar();
        if (!_presa || Time.time < _presaAte) return;
        _presa = false;
        _unidade.enabled = true;
        if (_iaLigada) _ia.enabled = true;
    }

    private void FixedUpdate()
    {
        if (_rb == null || !_unidade.EstaVivo) return;
        if (Time.time < _empurraoAte) { _rb.linearVelocity = _empurrao; return; }
        _rb.linearVelocity = _presa ? (Time.time < _voltaEm ? _fuga : -_fuga) : Time.time < _travadaAte ? Vector2.zero : _rb.linearVelocity * (Ritmo * Passo * Pressa);
        if (Time.time >= _barradaAte) return;
        foreach (Vector2 lado in new[] { _muro, _beira }) _rb.linearVelocity -= lado * Mathf.Max(0f, Vector2.Dot(_rb.linearVelocity, lado));
    }
}
