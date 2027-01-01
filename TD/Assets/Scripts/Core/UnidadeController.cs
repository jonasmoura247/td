using UnityEngine;

public class UnidadeController : MonoBehaviour, IDanificavel
{
    [Header("Status Base")]
    public int vidaMaxima = 100;
    protected int vidaAtual;
    public int danoBase = 1;
    protected bool estaVivo = true;

    [Header("Faccao")]
    public Faccao faccao;

    // Permite que o WaveManager force a facção antes de Start() rodar.
    // Unidades colocadas manualmente no editor não chamam DefinirFaccaoParaSpawn
    // e usam a facção padrão definida no prefab/controller.
    private bool _faccaoForcada = false;
    private Faccao _faccaoForcadaValor;

    /// <summary>
    /// Nome do prefab original (sem "(Clone)"). Definido em Awake antes de qualquer rename.
    /// </summary>
    public string NomePrefab { get; private set; }

    /// <summary>
    /// Chamar após Instantiate (antes de Start) para forçar a facção desta unidade.
    /// Sobrepõe qualquer valor hardcoded no controller (ex: GoblinController seta Inimigo por padrão).
    /// Atualiza também o layer do GameObject para que OverlapCircle funcione corretamente.
    /// </summary>
    public void DefinirFaccaoParaSpawn(Faccao faccaoForcada)
    {
        _faccaoForcada = true;
        _faccaoForcadaValor = faccaoForcada;
        VestirFaccao(); // já: até o Start o castelo a veria como inimiga
        if (faccaoForcada != Faccao.Jogador) return;
        ModificadoresPartidaTalentos.Aplicar(this, null);
        HabilidadeDoJogador.AoNascer(this);
    }

    private void VestirFaccao()
    {
        faccao = _faccaoForcadaValor;
        int layer = LayerMask.NameToLayer(faccao == Faccao.Jogador ? "Jogador" : "Inimigo"); // para o OverlapCircle
        if (layer >= 0) gameObject.layer = layer;
    }

    /// <summary>Multiplica vida e dano no Start, quando a criatura já definiu os próprios números.</summary>
    public float ForcaDaOnda { get; set; } = 1f;
    /// <summary>Onda em que veio como inimiga; 0 = não veio em onda. Decide o passo.</summary>
    public int OndaDeOrigem { get; set; }

    /// <summary>De onde esta unidade nasceu, para poder nascer outra igual.</summary>
    public GameObject Prefab { get; set; }

    /// <summary>Nasceu de outra criatura no meio da onda: não paga ouro nem experiência.</summary>
    public bool Reforco { get; set; }
    /// <summary>Veio como chefe da onda: ao cair, pode deixar runa e relíquia.</summary>
    public bool Chefe { get; set; }

    [Header("Combate")]
    [Tooltip("Intervalo em segundos entre ataques (vale para unidades e para o castelo). Menor = mais rápido.")]
    [SerializeField] private float intervaloAtaque = 1f;

    [Header("Crítico")]
    [Tooltip("Chance de causar um golpe crítico (0 = 0%, 1 = 100%). Padrão: 10%.")]
    [Range(0f, 1f)] public float chanceCritico = 0.10f;
    [Tooltip("Multiplicador de dano em golpes críticos.")]
    public float multiplicadorCritico = 1.5f;

    protected Rigidbody2D rb;
    protected Collider2D col;
    protected MovimentoUnidade movimento;

    public bool EstaVivo => estaVivo;

    /// <summary>Disparado quando uma unidade morre. Escutado pelo EstatisticasManager.</summary>
    public static event System.Action<UnidadeController> OnUnidadeMorreu;

    /// <summary>Disparado toda vez que esta unidade executa um ataque (melee ou ranged).</summary>
    public event System.Action OnAtaqueExecutado;

    /// <summary>
    /// Notifica que esta unidade executou um ataque. Use quando o dano é aplicado por
    /// um sistema externo (ex: CasteloController) sem passar por ExecutarAtaqueIA.
    /// </summary>
    public void NotificarAtaque() => OnAtaqueExecutado?.Invoke();

    /// <summary>Segundos entre começar o ataque e a arma acertar. Definido pelo AnimadorCriatura; 0 = dano imediato.</summary>
    public float AtrasoDoGolpe { get; set; }

    /// <summary>Executa o golpe quando a arma acerta. Se esta unidade morrer antes, o golpe não sai.</summary>
    public void NoMomentoDoGolpe(System.Action golpe)
    {
        if (EstadoDaUnidade.SemAtaque(this)) return;
        if (AtrasoDoGolpe <= 0f)
            golpe();
        else
            StartCoroutine(EsperarGolpe(golpe));
    }

    private System.Collections.IEnumerator EsperarGolpe(System.Action golpe)
    {
        yield return new WaitForSeconds(AtrasoDoGolpe);
        if (estaVivo && !EstadoDaUnidade.SemAtaque(this)) golpe();
    }

    private static readonly Vector3 AlturaDaMao = new Vector3(0f, 1.6f);
    private const float EntreDoisTiros = .18f;
    private const float VelocidadeDoTiro = 25f; // dá para ver a flecha voando

    /// <summary>Vira para o alvo e começa a animação; o golpe sai quando a arma acerta.</summary>
    protected void Golpear(Transform alvo, System.Action golpe)
    {
        NotificarAtaque();
        if (TryGetComponent(out AnimadorCriatura animador)) animador.OlharPara(alvo.position);
        NoMomentoDoGolpe(() => { if (alvo != null) golpe(); });
    }

    /// <summary>Solta a flecha, a lança ou a magia da mão, no momento do golpe.</summary>
    protected void Atirar(GameObject prefab, Transform alvo, int dano, float escala = 1f)
    {
        if (prefab == null || alvo == null) return;
        Golpear(alvo, () =>
        {
            Soltar(prefab, alvo, dano, escala);
            if (HabilidadeDoJogador.RepeteOTiro(this)) StartCoroutine(SoltarOutro(prefab, alvo, dano, escala));
            if (HabilidadeDoJogador.OutroAlvo(this, alvo) is { } outro) StartCoroutine(SoltarOutro(prefab, outro, dano, escala));
        });
    }

    private System.Collections.IEnumerator SoltarOutro(GameObject prefab, Transform alvo, int dano, float escala)
    {
        yield return new WaitForSeconds(EntreDoisTiros);
        if (estaVivo && alvo != null) Soltar(prefab, alvo, dano, escala);
    }

    private void Soltar(GameObject prefab, Transform alvo, int dano, float escala)
    {
        GameObject tiro = Instantiate(prefab, transform.position + AlturaDaMao, Quaternion.identity);
        tiro.transform.localScale *= escala;
        if (tiro.TryGetComponent(out LancaProjetil lanca))
        {
            lanca.velocidade = VelocidadeDoTiro;
            lanca.Inicializar(alvo, dano, name);
            lanca.Autor = this;
            if (faccao == Faccao.Jogador) FlechaNoMapa.Por(tiro, dano);
        }
        else if (tiro.TryGetComponent(out FireballProjetil magia))
        {
            magia.Inicializar(alvo, dano, name);
            magia.Autor = this;
        }
    }

    /// <summary>Quem atira no castelo por conta própria não leva o golpe automático de quem encosta na muralha.</summary>
    public virtual bool AtacaCasteloDeLonge => false;

    /// <summary>Até onde esta tropa atira; 0 = corpo a corpo.</summary>
    public virtual float AlcanceDeTiro => 0f;
    public bool AtacaDeLonge => AtacaCasteloDeLonge || AlcanceDeTiro > 0f;
    public virtual bool Voa => movimento != null && movimento.Voa;

    private const float TempoEmbaixo = 0.5f;
    private float _embaixoAte = float.NegativeInfinity;

    /// <summary>O voador desceu para morder: por um instante, quem luta de perto alcança.</summary>
    protected void Descer() => _embaixoAte = Time.time + TempoEmbaixo;

    /// <summary>De perto não se acerta quem está no ar. Quem voa ou ataca de longe acerta todos.</summary>
    /// <param name="golpeComecouHa">Segundos desde o começo do golpe: o que saiu a tempo ainda pega.</param>
    public bool Alcanca(UnidadeController alvo, float golpeComecouHa = 0f) =>
        !alvo.Voa || Voa || AtacaDeLonge || Time.time - golpeComecouHa <= alvo._embaixoAte;

    /// <summary>Com a IA ligada, é ela quem escolhe o alvo e manda atacar.</summary>
    protected bool IAManda => TryGetComponent(out SistemaIAUnidade ia) && ia.enabled;

    protected virtual void Awake()
    {
        NomePrefab = gameObject.name.Replace("(Clone)", "").Trim();

        rb        = GetComponent<Rigidbody2D>();
        col       = GetComponent<Collider2D>();
        movimento = GetComponent<MovimentoUnidade>();

        if (GetComponent<SpriteRenderer>() != null && GetComponent<OrdemPorProfundidade>() == null)
            gameObject.AddComponent<OrdemPorProfundidade>();
    }

    protected virtual void Start()
    {
        // Se o WaveManager (ou qualquer sistema de spawn externo) chamou DefinirFaccaoParaSpawn()
        // antes deste Start() rodar, sobrepõe a facção padrão do prefab/subclass.
        if (_faccaoForcada) VestirFaccao();

        if (ForcaDaOnda != 1f)
        {
            vidaMaxima = Mathf.RoundToInt(vidaMaxima * ForcaDaOnda);
            danoBase = Mathf.RoundToInt(danoBase * ForcaDaOnda);
        }
        if (OndaDeOrigem > 0 && movimento != null) movimento.velocidade = ComposicaoDaOnda.Passo(movimento.velocidade, FaseIdentificacao.FaseAtualId, OndaDeOrigem);
        vidaAtual = vidaMaxima;
        TabelaDeArmaduras.Vestir(this);

        if (faccao == Faccao.Jogador)
        {
            UnidadesManager mgr = UnidadesManager.Instancia;
            if (mgr == null)
                mgr = FindFirstObjectByType<UnidadesManager>(FindObjectsInactive.Exclude);
            mgr?.Registar(this);
            if (FindFirstObjectByType<WaveManager>() is { Venceu: true }) Festejar(); // chegou com a festa começada
        }
    }

    protected virtual void OnDestroy()
    {
        if (faccao == Faccao.Jogador && UnidadesManager.Instancia != null)
            UnidadesManager.Instancia.Desregistar(this);
    }

    /// <summary>
    /// Chamar após talentos/runas no spawn. Evita colisão física antes de <see cref="Start"/> com <c>vidaAtual</c> ainda 0.
    /// </summary>
    public void SincronizarVidaAposSpawn()
    {
        if (!estaVivo)
            return;
        vidaAtual = vidaMaxima;
    }

    /// <summary>A partida acabou: para tudo e dança.</summary>
    public virtual void Festejar()
    {
        if (!estaVivo) return;
        if (TryGetComponent(out PatrulhaUnidade patrulha)) patrulha.enabled = false;
        if (TryGetComponent(out SistemaIAUnidade ia))
        {
            ia.LimparAlvo();
            ia.enabled = false;
        }
        if (movimento != null) movimento.PararMovimento();
        if (TryGetComponent(out AnimadorCriatura anim)) anim.Dancar();
        enabled = false;
    }

    public void CurarVida(int quantidade)
    {
        if (!estaVivo || quantidade <= 0 || EstadoDaUnidade.SemCura(this)) return;
        if (faccao == Faccao.Inimigo) quantidade = Mathf.CeilToInt(quantidade * ReliquiaDoJogador.CuraDoInimigo);
        vidaAtual = Mathf.Min(vidaAtual + quantidade, vidaMaxima);
    }

    /// <summary>Verdadeiro se este golpe não pega (desviou, bloqueou). Gasta a defesa.</summary>
    public virtual bool Defender() => false;

    /// <summary>Verdadeiro se um golpe vindo deste lado não entra.</summary>
    public virtual bool Aparar(Vector2 de) => false;

    /// <summary>Verdadeiro se este dano faz bem a ela em vez de ferir.</summary>
    public virtual bool Absorver(TipoDanoCombate tipo, int quantidade) => false;

    /// <summary>Dano que sobra depois da armadura desta unidade.</summary>
    public int DepoisDaArmadura(int quantidade, TipoDanoCombate tipo) =>
        TryGetComponent(out ResistenciaDano armadura) ? armadura.CalcularDanoFinal(quantidade, tipo) : quantidade;

    public virtual void ReceberDano(int quantidade) => PerderVida(DepoisDaArmadura(quantidade, TipoDanoCombate.Fisico), true);

    /// <summary>Tira vida direto, sem armadura e sem disparar runas.</summary>
    public void ReceberDanoSemProcs(int quantidade) => PerderVida(quantidade, false);

    /// <summary>Tira vida já descontada a armadura (ver <see cref="ServicoAplicacaoDano"/>).</summary>
    public void PerderVida(int quantidade, bool dispararRunas)
    {
        if (!estaVivo || quantidade <= 0)
            return;

        quantidade = ReliquiaDoJogador.Dividir(this, Repartir(quantidade));
        vidaAtual -= quantidade;
        if (vidaAtual <= 0 && HabilidadeDoJogador.Milagre(this)) vidaAtual = Mathf.Max(1, vidaMaxima / 2);
        if (vidaAtual <= 0 && ReliquiaDoJogador.NaoCaiu(this)) vidaAtual = 1;

        if (dispararRunas && faccao == Faccao.Inimigo)
            BestiarioDanoEcoRuna.TentarAposDanoDoJogador(this, quantidade);

        if (vidaAtual <= 0)
        {
            if (TryGetComponent(out ClaraoDeDano clarao)) clarao.enabled = false; // o corpo caído copia o material
            Morrer();
        }
        else
            ClaraoDeDano.Piscar(this);
        AoPerderVida(quantidade);
    }

    /// <summary>Passa parte do dano para outros. Devolve o que fica com ela.</summary>
    protected virtual int Repartir(int quantidade) => quantidade;

    protected virtual void AoPerderVida(int quantidade) { }

    /// <summary>
    /// Chamado pelo castelo ao detectar colisão com esta unidade.
    /// Para o movimento para que a unidade fique parada ao redor do castelo
    /// e o componente de ataque ao castelo assuma o controle.
    /// (Recuo removido conforme novo comportamento TD.)
    /// </summary>
    public void ImpactarCastelo(Vector2 origemImpacto)
    {
        if (!estaVivo) return;
        movimento?.PararMovimento();
    }

    protected virtual void Morrer()
    {
        if (!estaVivo)
            return;

        if (TryGetComponent(out EstadoDaUnidade estado)) estado.Desvirar(); // enfeitiçada, morre como tropa do jogador
        estaVivo = false;
        HabilidadeDoJogador.AoMorrer(this);

        OnUnidadeMorreu?.Invoke(this);

        NotificarMorte();

        if (rb != null)
        {
            rb.linearVelocity = Vector2.zero;
            rb.simulated = false;
        }

        if (movimento != null)
            movimento.PararMovimento();

        if (col != null)
            col.enabled = false;

        Destroy(gameObject, 0.1f);
    }

    private void NotificarMorte()
    {
        var componentes = GetComponents<MonoBehaviour>();
        foreach (var componente in componentes)
        {
            if (componente is IMorteListener listener)
                listener.OnMorte(this);
        }
    }

    public int GetVidaAtual() => vidaAtual;

    public virtual int GetDanoAtaque() => AplicarModificadoresTalentosDano(danoBase);

    /// <summary>Dano de um golpe na muralha.</summary>
    public virtual int DanoNoCastelo() => GetDanoAtaque();

    public float GetIntervaloAtaque() => Mathf.Max(0.1f, intervaloAtaque) / (HabilidadeDoJogador.Ritmo(this) * (TryGetComponent(out EstadoDaUnidade e) ? e.Ritmo * e.PressaNoGolpe : 1f));

    protected int AplicarModificadoresTalentosDano(int valor)
    {
        if (TryGetComponent(out EstadoDaUnidade e)) valor = Mathf.RoundToInt(valor * e.Dano);
        valor = Mathf.RoundToInt(valor * HabilidadeDoJogador.Dano(this));
        var m = GetComponent<UnidadeModificadores>();
        if (m == null)
            return valor;
        return m.ModificarDanoFinal(valor);
    }

    protected bool EhAlvoInimigoValido(UnidadeController alvo)
    {
        return alvo != null &&
               alvo != this &&
               alvo.EstaVivo &&
               alvo.faccao != faccao &&
               !EstadoDaUnidade.Invisivel(alvo) &&
               Alcanca(alvo);
    }

    // Buffer reutilizável por instância para EncontrarInimigoMaisProximo
    private readonly Collider2D[] _bufferDeteccao = new Collider2D[32];

    /// <summary>
    /// Busca o inimigo mais próximo dentro de <paramref name="alcanceMaximo"/>.
    /// Usa OverlapCircle com ContactFilter2D (mais eficiente que FindObjectsByType).
    /// Continua funcionando sem layer configurada (fallback por GetComponent).
    /// </summary>
    protected UnidadeController EncontrarInimigoMaisProximo(float alcanceMaximo, LayerMask? layerOverride = null)
    {
        alcanceMaximo *= ReliquiaDoJogador.AlcanceDe(this);
        LayerMask mask = layerOverride ?? LayerMask.GetMask(
            faccao == Faccao.Jogador ? "Inimigo" : "Jogador");

        // Se nenhuma layer válida, faz fallback com Physics2D.defaultContactOffset
        var filtro = new ContactFilter2D();
        filtro.SetLayerMask(mask.value != 0 ? mask : (LayerMask)~0);
        int count = Physics2D.OverlapCircle(transform.position, alcanceMaximo, filtro, _bufferDeteccao);

        UnidadeController maisProximo = null;
        float menorDistancia = alcanceMaximo + 1f;

        for (int i = 0; i < count; i++)
        {
            if (_bufferDeteccao[i] == null) continue;
            var u = _bufferDeteccao[i].GetComponentInParent<UnidadeController>();
            if (!EhAlvoInimigoValido(u)) continue;

            float dist = Vector2.Distance(transform.position, u.transform.position);
            if (dist < menorDistancia)
            {
                menorDistancia = dist;
                maisProximo = u;
            }
        }

        return maisProximo;
    }

    /// <summary>
    /// Ponto de extensão para o SistemaIAUnidade executar o ataque desta unidade.
    /// Implementação padrão: dano melee direto.
    /// Unidades ranged (arqueiro, lanceiro, mago) devem sobrescrever para disparar projétil.
    /// O SistemaIAUnidade gerencia o cooldown externamente — este método executa o ataque imediatamente.
    /// </summary>
    public virtual void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null || !alvo.EstaVivo) return;

        OnAtaqueExecutado?.Invoke();

        NoMomentoDoGolpe(() => { if (alvo != null && alvo.EstaVivo) Ferir(alvo); });
    }

    /// <summary>O golpe corpo a corpo acertando.</summary>
    protected void Ferir(UnidadeController alvo, TipoDanoCombate tipo = TipoDanoCombate.Fisico, float vezes = 1f)
    {
        if (!Alcanca(alvo, AtrasoDoGolpe) || EstadoDaUnidade.Errou(this)) return;
        if (Voa && !AtacaDeLonge) Descer();
        int dano = HabilidadeDoJogador.DanoDoGolpe(this, alvo, Mathf.RoundToInt(GetDanoAtaque() * vezes), out bool critico);
        bool pegou = ServicoAplicacaoDano.Aplicar(
            alvo,
            alvo.transform.position,
            dano,
            PedidoDanoFlutuante.Criar(dano, tipo, critico),
            dispararProcsRunaBestiario: true,
            de: transform.position);
        if (pegou) GolpePegou(alvo);
        if (!alvo.EstaVivo) AoMatar(alvo);
        else if (pegou) AoAcertar(alvo);
        if (pegou) HabilidadeDoJogador.Espinhar(alvo, this, dano);
        if (pegou && HabilidadeDoJogador.Revida(alvo, this))
        {
            Combinacoes.Avisar(alvo, "Revidou!", Color.white);
            alvo.Ferir(this);
        }
    }

    /// <summary>O golpe desta unidade pegou, de perto ou de longe: hora das habilidades com chance.</summary>
    public void GolpePegou(UnidadeController alvo)
    {
        HabilidadeDoJogador.AoPegar(this, alvo);
        if (!alvo.EstaVivo) return;
        ElementoDaClasse.NoGolpe(this, alvo);
        if (alvo.EstaVivo && TryGetComponent(out UnidadeModificadores m)) m.NoGolpe(alvo);
    }

    /// <summary>O golpe pegou e o alvo continua de pé.</summary>
    protected virtual void AoAcertar(UnidadeController alvo) { }

    protected virtual void AoMatar(UnidadeController alvo) { }
}
