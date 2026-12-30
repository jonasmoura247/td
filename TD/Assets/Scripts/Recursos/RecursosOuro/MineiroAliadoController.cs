using System.Linq;
using UnityEngine;

/// <summary>Trabalhador do jogador: entra na mina e volta com ouro, ou derruba árvores e volta com madeira. Base comum às raças.</summary>
public abstract class MineiroAliadoController : UnidadeController
{
    public enum Trabalho { Ouro, Madeira }
    private enum Passo { Procurando, Indo, Extraindo, Entrando, Dentro, Voltando }

    private const float Perto = 0.5f, PertoDaBase = 1f, TempoNaMina = 4f, TempoDeEntrar = 1.5f, EntreBuscas = 1f, EntreGolpes = 0.8f;
    private static readonly Vector2 Escada = new Vector2(-6.6f, -3.9f), MeioCastelo = new Vector2(9.1f, 4.55f); // o castelo é um losango fechado
    private static readonly Color CorDoOuro = new Color32(255, 214, 92, 255), CorDaMadeira = new Color32(222, 164, 104, 255);

    private Passo _passo;
    private float _ate, _proximoGolpe;
    private int _carga;
    private Trabalho _cargaDe;
    private MinaDeOuro _mina;
    private ArvoreDeCorte _arvore;
    private Transform _castelo, _rota;
    private Vector2 _destino;

    /// <summary>Pé da escada do castelo: onde o trabalhador nasce e entrega.</summary>
    public static Vector2 PortaDoCastelo => GameObject.FindWithTag("Castelo") is GameObject c && c != null ? (Vector2)c.transform.position + Escada : Vector2.zero;

    public Trabalho Fazendo { get; private set; }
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
        AplicarBonusRacialMineiro();
        // Todos usam a mesma trilha: um passa pelo outro, senão quem vai e quem volta se travam.
        movimento.layerUnidades = 0;
        GetComponent<Rigidbody2D>().excludeLayers = LayerMask.GetMask("Default", "Jogador"); // o corpo de alguns está na camada padrão
        _castelo = GameObject.FindWithTag("Castelo")?.transform;
    }

    /// <summary>Troca o trabalho. Quem já está carregado entrega primeiro; quem está dentro da mina termina a viagem.</summary>
    public void Mandar(Trabalho trabalho)
    {
        if (trabalho == Fazendo) return;
        Fazendo = trabalho;
        bool caindo = _arvore != null && !_arvore.EmPe;
        if (_carga == 0 && !DentroDaMina && !caindo) Recomecar();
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
        Apontar();
        switch (_passo)
        {
            case Passo.Procurando when Time.time >= _ate:
                _ate = Time.time + EntreBuscas;
                Procurar();
                break;
            case Passo.Indo when Longe(_mina != null ? _mina.Frente : _arvore.Lugar) <= Perto:
                movimento.PararMovimento();
                (_passo, _proximoGolpe) = (Passo.Extraindo, 0f);
                if (_mina != null) _ate = Time.time + EntreGolpes;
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
                Carregar(Trabalho.Ouro);
                break;
            case Passo.Voltando when _castelo != null && Longe((Vector2)_castelo.position + Escada) <= PertoDaBase:
                Entregar();
                break;
        }
    }

    private float Longe(Vector2 lugar) => Vector2.Distance(transform.position, lugar);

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
        if (_mina != null)
        {
            if (_proximoGolpe == 0f)
            {
                _proximoGolpe = float.MaxValue;
                Golpear(_mina.transform, () => { }); // um golpe na porta, e entra
            }
            if (Time.time < _ate) return;
            (_passo, _ate) = (Passo.Entrando, Time.time + TempoDeEntrar);
            IrAte(_mina.Porta);
        }
        else if (_arvore.EmPe && Time.time >= _proximoGolpe)
        {
            _proximoGolpe = Time.time + Mathf.Max(EntreGolpes, GetIntervaloAtaque());
            ArvoreDeCorte arvore = _arvore;
            Golpear(arvore.transform, () => { if (EstaVivo && _arvore == arvore) arvore.Golpear(() => { if (this != null && EstaVivo) Carregar(Trabalho.Madeira); }); });
        }
    }

    private void Carregar(Trabalho oQue)
    {
        (_carga, _cargaDe, _mina, _arvore, _passo) = (ColetaRegras.Sortear(Nivel), oQue, null, null, Passo.Voltando);
        if (_castelo != null) IrAte((Vector2)_castelo.position + Escada);
    }

    private void Entregar()
    {
        if (OuroManager.Instance != null)
        {
            if (_cargaDe == Trabalho.Ouro) OuroManager.Instance.AdicionarOuro(_carga);
            else OuroManager.Instance.Madeira.AdicionarOuro(_carga);
            Combinacoes.Avisar(this, _cargaDe == Trabalho.Ouro ? $"+{_carga} ouro" : $"+{_carga} madeira", _cargaDe == Trabalho.Ouro ? CorDoOuro : CorDaMadeira);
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

    private void IrAte(Vector2 destino)
    {
        if (_rota == null)
        {
            _rota = new GameObject("RotaDoTrabalhador").transform;
            new GameObject("Destino").transform.SetParent(_rota);
        }
        _destino = destino;
        Apontar();
        movimento.DefinirRota(_rota);
        movimento.ContinuarMovimento();
    }

    // O castelo no caminho: dá a volta nele.
    private void Apontar()
    {
        if (_rota != null) _rota.GetChild(0).position = _castelo != null ? Lago.Volta(transform.position, _destino, _castelo.position, MeioCastelo) : _destino;
    }

    protected override void OnDestroy()
    {
        if (_rota != null) Destroy(_rota.gameObject);
        base.OnDestroy();
    }
}
