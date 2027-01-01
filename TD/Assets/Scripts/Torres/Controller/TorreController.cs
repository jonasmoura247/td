using UnityEngine;

public class TorreController : MonoBehaviour, IDanificavel
{
    [Header("Dados")]
    [SerializeField] protected TorreDadosSO dados;

    [Header("Prioridade de alvo")]
    [Tooltip("Usado quando o inimigo não tem MovimentoUnidade (fallback por distância ao objetivo).")]
    [SerializeField] protected Transform referenciaObjetivoTrajetoFallback;

    [SerializeField] protected bool procurarCasteloPorTag = true;

    private TorreBaseCore _vida;
    private TorreSistemaModificadoresCore _mods;
    private TorreAtributosCore _atributos;
    private TorreAlvejamentoCore _alvejamento;
    private VisualTorre _visual;
    private float _proximoTiro, _feiticoAte = -DescansoDoFeitico, _ritmo, _curtaAte;

    public const float DescansoDoFeitico = 4f; // depois de um feitiço, este tempo livre de outro
    public bool Enfeiticada => Time.time < _feiticoAte;
    private float _miraRuimAte, _chanceDeErrar;
    public bool MiraRuim => Time.time < _miraRuimAte;
    public bool PodeEnfeiticar => EstaViva && Time.time >= _feiticoAte + DescansoDoFeitico;

    private const float AlturaDaMarca = 4.2f;

    public TorreDadosSO Dados => dados;
    public TorreSistemaModificadoresCore Modificadores => _mods;
    public Transform AlvoAtual => _alvejamento != null ? _alvejamento.AlvoAtual : null;
    public bool EstaViva => _vida != null && _vida.EstaViva;
    public bool EstaVivo => EstaViva;

    public int Nivel { get; private set; }
    public PrioridadeAlvoTorre Prioridade { get; private set; }
    public float Alcance => _atributos.ObterAlcanceEfetivo();
    public int CustoDaMelhoria => HabilidadeDoJogador.CustoDeMelhorar(TorreEconomia.CustoDaMelhoria(dados.custoConstrucao, Nivel, NivelMaximo));
    public int NivelMaximo => HabilidadeDoJogador.NivelMaximo(this);
    /// <summary>Emprestada por um poder: não se vende nem melhora.</summary>
    public bool Provisoria { get; set; }
    public int ValorDeVenda => TorreEconomia.ValorDeVenda(dados.custoConstrucao, Nivel, HabilidadeDoJogador.ParteDaVenda(TorreEconomia.ParteDaVenda));

    /// <summary>Paga e sobe um nível. Falso se já está no máximo ou falta ouro.</summary>
    public bool Melhorar()
    {
        if (Provisoria || Nivel >= NivelMaximo || !OuroManager.Instance.GastarOuro(CustoDaMelhoria)) return false;
        SubirNivel();
        return true;
    }

    public void SubirNivel()
    {
        Nivel++;
        SomarNivel(TipoStatTorre.Dano, TorreEconomia.Forca(Nivel) / TorreEconomia.Forca(Nivel - 1));
        SomarNivel(TipoStatTorre.Alcance, TorreEconomia.Alcance(Nivel) / TorreEconomia.Alcance(Nivel - 1));
        _visual.Nivel = Mathf.Min(Nivel, TorreEconomia.NivelMaximo);
        if (Nivel > TorreEconomia.NivelMaximo && EfeitoVisual.Tocar("obra", transform.position, 1f, 60, float.MaxValue, 0f, transform) is EfeitoVisual estrela) estrela.Desvio = Vector3.up * AlturaDaMarca;
    }

    /// <summary>Atira neste ritmo por um tempo; 0 = não atira.</summary>
    public bool Enfeiticar(float ritmo, float segundos, string marca)
    {
        if (!PodeEnfeiticar) return false;
        if (Resistiu()) { _feiticoAte = Time.time; return false; } // e fica livre pelo mesmo descanso
        segundos *= HabilidadeDoJogador.TempoDoFeitico;
        (_ritmo, _feiticoAte) = (ritmo, Time.time + segundos);
        EfeitoVisual.Tocar(marca, transform.position + Vector3.up * AlturaDaMarca, 8f, 140, segundos);
        return true;
    }

    /// <summary>Enxerga menos por um tempo. Duas nevascas não somam: a segunda só estica o tempo.</summary>
    public void EncurtarAlcance(float sobra, float segundos)
    {
        if (Resistiu()) return;
        segundos *= HabilidadeDoJogador.TempoDoFeitico;
        bool ja = _curtaAte > 0f;
        _curtaAte = Mathf.Max(_curtaAte, Time.time + segundos);
        if (!ja) StartCoroutine(FicarCurta(sobra));
    }

    private System.Collections.IEnumerator FicarCurta(float sobra)
    {
        _mods.Adicionar(new ModificadorTorreEntrada { tipo = TipoStatTorre.Alcance, multiplicador = sobra });
        EfeitoVisual marca = EfeitoVisual.Tocar("neve", transform.position + Vector3.up * AlturaDaMarca, 8f, 140, 60f);
        while (Time.time < _curtaAte) yield return null;
        if (marca != null) Destroy(marca.gameObject);
        _mods.RemoverPrimeiro(m => m.tipo == TipoStatTorre.Alcance && m.multiplicador == sobra);
        _curtaAte = 0f;
    }

    /// <summary>Corvos em volta: cada tiro tem esta chance de ir para o lado.</summary>
    public bool AtrapalharMira(float chance, float segundos)
    {
        if (!EstaViva || MiraRuim || Resistiu()) return false;
        segundos *= HabilidadeDoJogador.TempoDoFeitico;
        (_chanceDeErrar, _miraRuimAte) = (chance, Time.time + segundos);
        EfeitoVisual.Tocar("corvos", transform.position, 9f, 140, segundos);
        return true;
    }

    private bool Resistiu()
    {
        if (!HabilidadeDoJogador.TorreResistiu()) return false;
        TextoDanoFlutuante.Criar(transform.position + Vector3.up * AlturaDaMarca, "Resistiu!", new Color32(255, 214, 110, 255), 40, 1.2f);
        return true;
    }

    private void SomarNivel(TipoStatTorre stat, float vezes) => _mods.Adicionar(new ModificadorTorreEntrada { tipo = stat, multiplicador = vezes });

    public void Vender()
    {
        if (!EstaViva || Provisoria) return;
        OuroManager.Instance.AdicionarOuro(ValorDeVenda);
        _vida.ReceberDano(int.MaxValue); // só rende uma vez
    }

    protected virtual void Awake()
    {
        _visual = GetComponent<VisualTorre>();
        _vida = new TorreBaseCore();
        _mods = new TorreSistemaModificadoresCore();
        _atributos = new TorreAtributosCore();
        _atributos.Configurar(dados, _mods);
        SomarNivel(TipoStatTorre.Alcance, ReliquiaDoJogador.AlcanceDaTorre);

        _alvejamento = new TorreAlvejamentoCore();
        if (dados != null) Prioridade = dados.prioridadeAlvo;

        if (dados != null)
            _vida.Inicializar(_atributos.ObterVidaMaximaEfetiva());
        else
            _vida.Inicializar(1);

        _vida.AoMorrer += AoMorrerTorre;
    }

    protected virtual void Start()
    {
        if (referenciaObjetivoTrajetoFallback == null && procurarCasteloPorTag)
        {
            GameObject castelo = GameObject.FindGameObjectWithTag("Castelo");
            if (castelo != null)
                referenciaObjetivoTrajetoFallback = castelo.transform;
        }

        _alvejamento.Configurar(transform, _atributos, referenciaObjetivoTrajetoFallback, Prioridade);

        TorresManager mgr = TorresManager.Instancia;
        if (mgr == null)
            mgr = FindFirstObjectByType<TorresManager>(FindObjectsInactive.Exclude);

        mgr?.Registar(this);
    }

    protected virtual void OnDestroy()
    {
        if (_vida != null)
            _vida.AoMorrer -= AoMorrerTorre;

        if (TorresManager.Instancia != null)
            TorresManager.Instancia.Desregistar(this);
    }

    protected virtual void Update()
    {
        if (!EstaViva || (Enfeiticada && _ritmo <= 0f))
            return;

        _alvejamento.AtualizarAlvo();
        Transform alvo = _alvejamento.AlvoAtual;
        if (alvo == null || !_visual.Mirar(alvo.position + Vector3.up * TiroDeTorre.AlturaDoPeito) || Time.time < _proximoTiro)
            return;

        _proximoTiro = Time.time + _atributos.ObterIntervaloEfetivo() / (Enfeiticada ? _ritmo : 1f);
        TiroDeTorre tiro = TiroDeTorre.Criar(_visual.Disparar(), alvo, dados.tipo, _atributos.ObterDanoEfetivo(), _atributos.ObterDefinicaoDot(), TorreEconomia.Forca(Nivel));
        if (MiraRuim && Random.value < _chanceDeErrar) tiro.Desviar();
    }

    public virtual void ReceberDano(int quantidade)
    {
        if (!EstaViva || quantidade <= 0)
            return;

        ServicoDanoFlutuante.Mostrar(
            transform.position,
            PedidoDanoFlutuante.Criar(quantidade, TipoDanoCombate.Fisico));

        AplicarDanoSomenteVida(quantidade);
    }

    /// <summary>Aplica dano na vida da torre sem texto (feedback já exibido por <see cref="ServicoAplicacaoDano"/>).</summary>
    public void AplicarDanoSomenteVida(int quantidade)
    {
        _vida?.ReceberDano(quantidade);
    }

    protected virtual void AoMorrerTorre(TorreBaseCore _)
    {
        Destroy(gameObject);
    }

    /// <summary>
    /// Altera a prioridade de alvo em runtime (ex.: via HUD).
    /// Reflete imediatamente no próximo frame de atualização do alvejamento.
    /// </summary>
    public void DefinirPrioridadeAlvo(PrioridadeAlvoTorre prioridade)
    {
        Prioridade = prioridade;
        _alvejamento?.DefinirPrioridade(prioridade);
    }

    protected virtual void OnDrawGizmosSelected()
    {
        if (dados == null || !dados.mostrarGizmos)
            return;

        float r = dados.alcanceAtaque;
        Gizmos.color = new Color(0.25f, 0.85f, 0.35f, 0.9f);
        Gizmos.DrawWireSphere(transform.position, r);

#if UNITY_EDITOR
        if (!Application.isPlaying)
            return;
#endif
        if (AlvoAtual != null)
        {
            Gizmos.color = Color.red;
            Gizmos.DrawLine(transform.position, AlvoAtual.position);
        }
    }
}
