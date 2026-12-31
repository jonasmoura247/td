using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Trabalhador do jogador: o mineiro entra na mina e volta com um saco de ouro; o lenhador derruba árvores e volta com a tora no ombro. Base comum às raças.</summary>
public abstract class MineiroAliadoController : UnidadeController
{
    public enum Trabalho { Ouro, Madeira }
    private enum Passo { Procurando, Indo, Extraindo, Entrando, Dentro, Voltando, Largando }

    private const float Perto = 0.5f, PertoDaBase = 1f, TempoNaMina = 4f, TempoDeEntrar = 1.5f, EntreBuscas = 1f, EntreGolpes = 0.8f;
    private static readonly Vector2 Escada = new Vector2(-6.6f, -3.9f);
    private static readonly Color CorDoOuro = new Color32(255, 214, 92, 255), CorDaMadeira = new Color32(222, 164, 104, 255);

    [SerializeField] private Trabalho trabalho;

    private AnimadorCriatura _anim;
    private Passo _passo;
    private float _ate, _proximoGolpe;
    private int _carga;
    private MinaDeOuro _mina;
    private ArvoreDeCorte _arvore;
    private Transform _castelo, _rota;

    /// <summary>Pé da escada do castelo: onde o trabalhador nasce e entrega.</summary>
    public static Vector2 PortaDoCastelo => GameObject.FindWithTag("Castelo") is GameObject c && c != null ? (Vector2)c.transform.position + Escada : Vector2.zero;

    public Trabalho Fazendo => trabalho;
    public int Nivel { get; private set; } = 1;
    public bool DentroDaMina { get; private set; }
    public int Carga => _carga;

    protected virtual void AplicarBonusRacialMineiro() { }

    protected override void Start()
    {
        vidaMaxima = 100;
        danoBase = 1;
        faccao = Faccao.Jogador;
        base.Start();
        _anim = GetComponent<AnimadorCriatura>();
        AplicarBonusRacialMineiro();
        // Todos usam a mesma trilha: um passa pelo outro, senão quem vai e quem volta se travam.
        movimento.layerUnidades = 0;
        GetComponent<Rigidbody2D>().excludeLayers = LayerMask.GetMask("Default", "Jogador"); // o corpo de alguns está na camada padrão
        _castelo = GameObject.FindWithTag("Castelo")?.transform;
    }

    public bool Melhorar()
    {
        if (Nivel >= ColetaRegras.NivelMaximo || OuroManager.Instance == null || !OuroManager.Instance.GastarOuro(ColetaRegras.CustoDaMelhoria)) return false;
        Nivel++;
        return true;
    }

    // Dentro da mina ninguém alcança.
    public override bool Defender() => DentroDaMina;

    private void Update()
    {
        if (!EstaVivo || movimento == null) return;
        switch (_passo)
        {
            case Passo.Procurando when Time.time >= _ate:
                _ate = Time.time + EntreBuscas;
                Procurar();
                break;
            case Passo.Indo when Chegou(_mina != null ? _mina.Frente : _arvore.Lugar, Perto):
                if (_mina != null) // entra direto, sem golpe na porta
                {
                    (_passo, _ate) = (Passo.Entrando, Time.time + TempoDeEntrar);
                    Andar(_mina.Porta);
                    break;
                }
                movimento.PararMovimento();
                (_passo, _proximoGolpe) = (Passo.Extraindo, 0f);
                break;
            case Passo.Extraindo:
                Extrair();
                break;
            case Passo.Entrando when Longe(_mina.Porta) <= Perto || Time.time >= _ate:
                Sumir(true);
                (_passo, _ate) = (Passo.Dentro, Time.time + TempoNaMina);
                break;
            case Passo.Dentro when Time.time >= _ate:
                Sumir(false);
                transform.position = _mina.Porta;
                Carregar(_mina.Frente);
                break;
            case Passo.Voltando when _castelo != null && Chegou((Vector2)_castelo.position + Escada, PertoDaBase):
                movimento.PararMovimento();
                (_passo, _ate) = (Passo.Largando, Time.time + (_anim != null ? _anim.Largar() : 0f));
                break;
            case Passo.Largando when Time.time >= _ate:
                if (_anim != null) _anim.DeixarCarga();
                Entregar();
                break;
        }
    }

    private float Longe(Vector2 lugar) => Vector2.Distance(transform.position, lugar);
    private bool Chegou(Vector2 lugar, float perto) => Longe(lugar) <= perto || movimento.ChegouAoFim;

    private void Recomecar()
    {
        if (_arvore != null) _arvore.Soltar(this);
        (_arvore, _mina, _passo, _ate) = (null, null, Passo.Procurando, 0f);
        movimento.PararMovimento();
    }

    private void Procurar()
    {
        if (Fazendo == Trabalho.Ouro) _mina = FindFirstObjectByType<MinaDeOuro>();
        else
        {
            _arvore = FindObjectsByType<ArvoreDeCorte>(FindObjectsSortMode.None).Where(a => a.Livre).OrderBy(a => Longe(a.transform.position)).FirstOrDefault();
            if (_arvore != null) _arvore.Reservar(this);
        }
        if (_mina == null && _arvore == null) return;
        _passo = Passo.Indo;
        IrAte(_mina != null ? _mina.Frente : _arvore.Lugar);
    }

    private void Extrair()
    {
        if (_arvore.EmPe && Time.time >= _proximoGolpe)
        {
            _proximoGolpe = Time.time + Mathf.Max(EntreGolpes, GetIntervaloAtaque());
            ArvoreDeCorte arvore = _arvore;
            Golpear(arvore.transform, () => { if (EstaVivo && _arvore == arvore) arvore.Golpear(() => { if (this != null && EstaVivo) Carregar(); }); });
        }
    }

    /// <summary>A partida acabou: larga o serviço e, se está na mina, sai para a festa.</summary>
    public override void Festejar()
    {
        if (_arvore != null) _arvore.Soltar(this);
        if (DentroDaMina)
        {
            Sumir(false);
            transform.position = _mina.Frente;
        }
        base.Festejar();
    }

    private void Carregar(Vector2? saida = null)
    {
        (_carga, _mina, _arvore, _passo) = (ColetaRegras.Sortear(Nivel), null, null, Passo.Voltando);
        if (_anim != null) _anim.Carregando = true;
        if (_castelo != null) IrAte((Vector2)_castelo.position + Escada, saida);
    }

    private void Entregar()
    {
        if (OuroManager.Instance != null)
        {
            if (trabalho == Trabalho.Ouro) _carga = HabilidadeDoJogador.OuroDaMina(_carga);
            if (trabalho == Trabalho.Ouro)
            {
                OuroManager.Instance.AdicionarOuro(_carga);
                HabilidadeDoJogador.AoEntregarOuro();
            }
            else OuroManager.Instance.Madeira.AdicionarOuro(_carga);
            Combinacoes.Avisar(this, trabalho == Trabalho.Ouro ? $"+{_carga} ouro" : $"+{_carga} madeira", trabalho == Trabalho.Ouro ? CorDoOuro : CorDaMadeira);
        }
        _carga = 0;
        Recomecar();
    }

    private void Sumir(bool dentro)
    {
        DentroDaMina = dentro;
        movimento.PararMovimento();
        foreach (Renderer r in GetComponentsInChildren<Renderer>()) r.enabled = !dentro;
        foreach (Collider2D c in GetComponentsInChildren<Collider2D>()) c.enabled = !dentro;
    }

    // Saindo da mina, primeiro passa pela frente dela.
    private void IrAte(Vector2 destino, Vector2? antes = null)
    {
        List<Vector2> pontos = Trilha.Achar(antes ?? transform.position, destino);
        if (antes is Vector2 a) pontos.Insert(0, a);
        Andar(pontos.ToArray());
    }

    private void Andar(params Vector2[] pontos)
    {
        if (_rota != null) Destroy(_rota.gameObject);
        _rota = new GameObject("RotaDoTrabalhador").transform;
        foreach (Vector2 p in pontos) new GameObject("Ponto") { transform = { parent = _rota, position = p } };
        movimento.DefinirRota(_rota);
        movimento.ContinuarMovimento();
    }

    protected override void OnDestroy()
    {
        if (_rota != null) Destroy(_rota.gameObject);
        base.OnDestroy();
    }
}
