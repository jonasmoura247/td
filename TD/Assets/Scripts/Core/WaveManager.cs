using UnityEngine;
using UnityEngine.UI;
using TMPro;
using System.Collections;
using System.Collections.Generic;
using System.Linq;
using UnityEngine.SceneManagement;

public class WaveManager : MonoBehaviour
{
    public const int TotalOndas = 8;

    public static System.Action<LadoSpawn> OnProximaWaveDefinida;
    public static System.Action OnWaveIniciada;
    /// <summary>Disparado ao fim de cada wave (parametro: numero da wave concluida).</summary>
    public static System.Action<int> OnWaveCompletada;

    private static readonly int[] InimigosComunsPorOndaDesign = { 5, 7, 10, 15, 15, 20, 25, 30 };

    [System.Serializable]
    public class WaveRacaConfig
    {
        public TipoRaca raca;
        [Tooltip("Prefabs masculinos dos inimigos comuns desta raça.")]
        public GameObject[] prefabs;
        [Tooltip("Prefabs femininos dos inimigos comuns (mesma ordem de prefabs[]). Se vazio, usa apenas masculino.")]
        public GameObject[] prefabsFemininos;
        public int baseQtd = 1;
        public int incrementoPorWave = 1;
        public bool temBoss = false;
        public GameObject bossPrefab;
        [Tooltip("Variante feminina do boss (opcional). Se vazio, usa bossPrefab.")]
        public GameObject bossPrefabFeminino;
    }

    [System.Serializable]
    public class WaveConfig
    {
        [Tooltip("Se Aleatoria: escolhe criaturas disponíveis da raça. Se Fixa: usa prefabs específicos.")]
        public ModoWave modoWave = ModoWave.Fixa;

        [Tooltip("Lado do mapa de onde todos os inimigos da wave surgirão.")]
        public LadoSpawn ladoSpawn = LadoSpawn.Esquerda;

        [Tooltip("Quantidade fixa de bosses nesta wave.")]
        public int quantidadeBoss = 0;

        [Tooltip("Prefab do boss utilizado (obrigatório se quantidadeBoss > 0).")]
        public GameObject bossPrefab;

        [Tooltip("Variante feminina do boss (opcional). Se vazio, usa bossPrefab.")]
        public GameObject bossPrefabFeminino;

        [Tooltip("Quantidade fixa de inimigos comuns nesta wave.")]
        public int quantidadeComuns = 0;

        [Tooltip("Prefabs específicos para modo Fixa. Usados em sequência/ciclo. Ignorado no modo Aleatoria.")]
        public GameObject[] prefabsComuns;

        [Tooltip("Variantes femininas de prefabsComuns (mesma ordem). Ignorado no modo Aleatoria.")]
        public GameObject[] prefabsComunsFemininos;
    }

    [Header("===== TIMER =====")]
    [SerializeField] private float tempoEntreWaves = 60f;
    private float tempoAtual;

    [SerializeField] private TextMeshProUGUI textoTimer;
    [SerializeField] private TextMeshProUGUI textoProximaWave;
    [SerializeField] private TextMeshProUGUI textoIndicadorOnda;

    [SerializeField] private Button botaoPlay;
    [SerializeField] private Button botaoReiniciar;

    [Header("===== SPAWN =====")]
    [SerializeField] private float intervaloEntreSpawns = 0.3f;
    [SerializeField] private float offsetSpawn = 0.2f;

    [Header("===== ROTAS =====")]
    [SerializeField] private Transform rotasPai;
    /// <summary>As estradas da fase, uma por filho.</summary>
    public Transform Rotas => rotasPai;

    [Header("===== CONFIGURACOES DE WAVES =====")]
    [Tooltip("Configuração de cada wave. Índice 0 = Wave 1, índice 1 = Wave 2, etc. Se vazio, usa config padrão.")]
    [SerializeField] private WaveConfig[] configuracoesWaves;

    [Header("===== CONFIGURACOES POR RACA (para modo Aleatoria) =====")]
    [Tooltip("Uma entrada por TipoRaca (Goblin, Humano, Elfo, Anao). Usada no modo Aleatoria e para comuns/boss quando a wave nao define prefabs proprios. Com perfil ativo, a raca do jogador e excluida do sorteio.")]
    [SerializeField] private WaveRacaConfig[] configuracoesRacas;

    [Header("===== MONSTROS (neutros, vem com qualquer raca) =====")]
    [Tooltip("Do mais fraco ao mais forte. Cada fase usa so os do proprio mundo.")]
    [SerializeField] private GameObject[] monstros;
    [Tooltip("Chefes das ondas 3, 6 e 8 quando a raca sorteada nao tem chefe proprio.")]
    [SerializeField] private GameObject[] chefesMonstros;

    [Header("===== TALENTOS =====")]
    [SerializeField] private TalentTreeDatabase talentTreeDatabase;

    [Header("===== BESTIARIO =====")]
    [SerializeField] private BestiarioDatabase bestiarioDatabase;

    private readonly List<GameObject> inimigosVivos = new List<GameObject>();

    private bool waveAtiva = false;
    private bool spawnDestaWaveConcluido = false;
    private int numeroWave = 0;
    private Coroutine rotinaSpawn;

    private WaveConfig configWaveAtual;
    private WaveRacaConfig configRacaAtual;
    private LadoSpawn _proximoLadoSpawn;

    private bool partidaFinalizada;

    // Sorteada já ao definir a próxima wave, para a HUD mostrar exatamente quem vem.
    private List<(GameObject prefab, GameObject feminino)> _fila = new List<(GameObject, GameObject)>();
    private int _faltaNascer;

    public int NumeroDaOnda => Mathf.Min(waveAtiva || numeroWave >= TotalOndas ? numeroWave : numeroWave + 1, TotalOndas);
    public bool OndaAtiva => waveAtiva;
    public bool Venceu => partidaFinalizada;
    public float TempoAteOnda => Mathf.Max(0f, tempoAtual);
    public IReadOnlyList<GameObject> InimigosVivos => inimigosVivos;
    public int InimigosRestantes => _faltaNascer + inimigosVivos.Count;
    /// <summary>Composição da onda atual (ou da próxima), chefe primeiro.</summary>
    public List<(string nome, int quantidade)> ResumoDaOnda() => Resumir(_fila.Where(f => f.prefab != null).Select(f => f.prefab));

    /// <summary>Junta os repetidos, mantendo a ordem em que aparecem.</summary>
    public static List<(string nome, int quantidade)> Resumir(IEnumerable<GameObject> prefabs)
    {
        var resumo = new List<(string nome, int quantidade)>();
        foreach (GameObject p in prefabs)
        {
            int i = resumo.FindIndex(r => r.nome == p.name);
            if (i < 0) resumo.Add((p.name, 1));
            else resumo[i] = (p.name, resumo[i].quantidade + 1);
        }
        return resumo;
    }

    private void Awake()
    {
        rotasPai = MapaDaFase.Colocar(FaseIdentificacao.FaseAtualId) ?? rotasPai;
        (string[] daqui, string[] chefes) = ComposicaoDaOnda.DaFase(FaseIdentificacao.FaseAtualId);
        GameObject[] todos = monstros.Concat(chefesMonstros).ToArray();
        (monstros, chefesMonstros) = (Escolher(todos, daqui), Escolher(todos, chefes));

        if (FindFirstObjectByType<RunExpPartida>(FindObjectsInactive.Include) == null)
        {
            var go = new GameObject("RunExpPartida");
            go.AddComponent<RunExpPartida>();
        }
    }

    private static GameObject[] Escolher(GameObject[] todos, string[] simbolos) =>
        simbolos.Select(s => todos.FirstOrDefault(p => p != null && TelaPixel.SimboloDe(p.name) == s)).Where(p => p != null).ToArray();

    private void Start()
    {
        tempoAtual = tempoEntreWaves;
        Render(ReliquiaDoJogador.OuroInicial);

        if (!PerfilJogadorAtivo.TemPerfilAtivo)
            Debug.LogWarning("[WaveManager] Perfil ativo nao encontrado: o filtro de raca inimiga esta desativado (todas as racas em configuracoesRacas podem ser sorteadas). Entre no mapa pelo fluxo de slots (criar ou carregar perfil).");

        if (HeroisManager.Instance != null && rotasPai != null) HeroisManager.Instance.EntrarNaPartida(rotasPai);
        DefinirProximaWave();

        botaoPlay.onClick.AddListener(ForcarInicioWave);
        botaoPlay.interactable = true;

        if (botaoReiniciar != null)
            botaoReiniciar.onClick.AddListener(ReiniciarPartida);

        if (PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados != null)
        {
            var db = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(talentTreeDatabase);
            db?.RecalcularPontosDisponiveis(PerfilJogadorAtivo.Dados);
        }
    }

    private void Update()
    {
        if (partidaFinalizada)
            return;
        if (waveAtiva) return;

        ReliquiaDoJogador.EntreOndas(Time.deltaTime);
        tempoAtual -= Time.deltaTime;

        if (textoTimer != null)
            textoTimer.text = Mathf.CeilToInt(tempoAtual).ToString();

        if (tempoAtual <= 0)
        {
            IniciarWave();
        }
    }

    private void DefinirProximaWave()
    {
        configRacaAtual = SortearConfigRacaInimiga();
        configWaveAtual = ObterConfigWave(numeroWave + 1);
        SortearFila();

        _proximoLadoSpawn = configWaveAtual.modoWave == ModoWave.Aleatoria
            ? SortearLado(rotasPai)
            : configWaveAtual.ladoSpawn;

        OnProximaWaveDefinida?.Invoke(_proximoLadoSpawn);

        AtualizarHudOndas();
    }

    /// <summary>Sorteia só entre as entradas que o mapa tem.</summary>
    public static LadoSpawn SortearLado(Transform rotas)
        => rotas == null || rotas.childCount == 0 ? LadoSpawn.Esquerda : LadoDaRota(rotas.GetChild(Random.Range(0, rotas.childCount)));

    /// <summary>O lado vem do nome da estrada: "Rota_Direita" entra pela direita.</summary>
    public static LadoSpawn LadoDaRota(Transform rota)
        => System.Enum.TryParse(rota.name.Replace("Rota_", ""), out LadoSpawn lado) ? lado : LadoSpawn.Esquerda;

    private WaveConfig ObterConfigWave(int waveNumero)
    {
        if (configuracoesWaves != null && waveNumero > 0 && waveNumero <= configuracoesWaves.Length)
        {
            WaveConfig config = configuracoesWaves[waveNumero - 1];
            if (config != null)
                return config;
        }

        return CriarConfigPadrao(waveNumero);
    }

    private WaveConfig CriarConfigPadrao(int waveNumero)
    {
        WaveRacaConfig raca = configRacaAtual;
        if (raca == null)
            return new WaveConfig();

        int comuns;
        if (waveNumero >= 1 && waveNumero <= TotalOndas)
            comuns = InimigosComunsPorOndaDesign[waveNumero - 1];
        else
            comuns = Mathf.Max(0, raca.baseQtd + (waveNumero * raca.incrementoPorWave));

        bool ondaBoss = waveNumero == 3 || waveNumero == 6 || waveNumero == TotalOndas;
        GameObject boss = raca.bossPrefab;
        if (chefesMonstros != null && chefesMonstros.Length > 0)
        {
            GameObject daqui = chefesMonstros[Mathf.Min(ComposicaoDaOnda.IndiceDoChefe(waveNumero), chefesMonstros.Length - 1)];
            if (boss == null || !monstros.Contains(daqui)) boss = daqui; // o chefe do mundo vem na frente do chefe da raça; o gigante, não
        }
        int bosses = ondaBoss && boss != null ? 1 : 0;

        return new WaveConfig
        {
            modoWave = ModoWave.Aleatoria,
            quantidadeBoss = bosses,
            bossPrefab = boss,
            quantidadeComuns = comuns,
            prefabsComuns = null
        };
    }

    private WaveRacaConfig SortearConfigRacaInimiga()
    {
        if (configuracoesRacas == null || configuracoesRacas.Length == 0)
            return null;

        var candidatos = new List<WaveRacaConfig>();

        if (!PerfilJogadorAtivo.TemPerfilAtivo)
        {
            foreach (var c in configuracoesRacas)
            {
                if (c != null)
                    candidatos.Add(c);
            }
        }
        else
        {
            TipoRaca racaJogador = PerfilJogadorAtivo.Raca;
            foreach (var c in configuracoesRacas)
            {
                if (c != null && c.raca != racaJogador)
                    candidatos.Add(c);
            }
        }

        if (candidatos.Count > 0)
            return candidatos[Random.Range(0, candidatos.Count)];

        if (PerfilJogadorAtivo.TemPerfilAtivo)
            Debug.LogError("[WaveManager] Nenhuma raca inimiga apos excluir a raca do jogador (" + PerfilJogadorAtivo.Raca + "). Preencha configuracoesRacas com pelo menos uma raca diferente da do perfil.");
        else
            Debug.LogWarning("[WaveManager] Nenhuma entrada valida em configuracoesRacas.");

        return null;
    }

    /// <summary>
    /// Indica se a wave depende de configRacaAtual para prefabs de comuns ou boss.
    /// </summary>
    private static bool WavePrecisaConfigRacaParaSpawn(WaveConfig cfg)
    {
        if (cfg == null)
            return false;

        bool comunsVemDaRaca = cfg.modoWave == ModoWave.Aleatoria ||
            cfg.prefabsComuns == null || cfg.prefabsComuns.Length == 0;

        if (comunsVemDaRaca)
            return true;

        return cfg.quantidadeBoss > 0 && cfg.bossPrefab == null;
    }

    private void AtualizarHudOndas()
    {
        if (textoIndicadorOnda != null)
        {
            if (waveAtiva)
                textoIndicadorOnda.text = $"Wave {numeroWave}/{TotalOndas}";
            else if (numeroWave >= TotalOndas)
                textoIndicadorOnda.text = $"Wave {TotalOndas}/{TotalOndas}";
            else
                textoIndicadorOnda.text = $"Wave {numeroWave + 1}/{TotalOndas}";
        }

        AtualizarTextoProximaWave();
    }

    private void AtualizarTextoProximaWave()
    {
        if (textoProximaWave == null)
            return;
        if (configRacaAtual != null)
            textoProximaWave.text = "Proxima Wave: " + ObterNomeRacaAmigavel(configRacaAtual.raca);
        else
            textoProximaWave.text = "Proxima Wave: —";
    }

    private static string ObterNomeRacaAmigavel(TipoRaca raca)
    {
        return raca switch
        {
            TipoRaca.Goblin => "Goblin",
            TipoRaca.Humano => "Humano",
            TipoRaca.Elfo => "Elfo",
            TipoRaca.Anao => "Anão",
            _ => raca.ToString()
        };
    }

    private static void Render(int ouro)
    {
        if (ouro > 0 && OuroManager.Instance != null) OuroManager.Instance.AdicionarOuro(ouro);
    }

    public void ForcarInicioWave()
    {
        if (partidaFinalizada)
            return;
        if (waveAtiva) return;

        Render(ReliquiaDoJogador.OuroPorAdiantar(tempoAtual));
        tempoAtual = 0;
        IniciarWave();
    }

    private void IniciarWave()
    {
        if (partidaFinalizada)
            return;
        if (waveAtiva) return;

        int proximaWave = numeroWave + 1;
        WaveConfig cfgPreview = ObterConfigWave(proximaWave);
        if (WavePrecisaConfigRacaParaSpawn(cfgPreview) && configRacaAtual == null)
        {
            Debug.LogError("[WaveManager] Wave " + proximaWave + " precisa de configuracoesRacas validas (raca inimiga), mas nenhuma esta disponivel. Corrija o Inspector ou entre pelo fluxo de slots.");
            tempoAtual = tempoEntreWaves;
            if (botaoPlay != null)
                botaoPlay.interactable = true;
            return;
        }

        waveAtiva = true;
        spawnDestaWaveConcluido = false;
        numeroWave++;

        botaoPlay.interactable = false;

        OnWaveIniciada?.Invoke();

        AtualizarHudOndas();

        rotinaSpawn = StartCoroutine(GerarWaveComDelay());
    }

    private IEnumerator GerarWaveComDelay()
    {
        if (configWaveAtual == null)
        {
            Debug.LogError("Configuracao da wave esta nula. Verifique o WaveManager.");
            yield break;
        }

        LadoSpawn ladoEscolhido = _proximoLadoSpawn;

        Transform rota = ObterRotaPorLado(ladoEscolhido);
        if (rota == null)
        {
            Debug.LogError("Nao foi possivel obter a rota para o lado: " + ladoEscolhido);
            yield break;
        }

        _faltaNascer = _fila.Count;
        foreach ((GameObject prefab, GameObject feminino) in _fila)
        {
            Spawnar(prefab, feminino, rota, _fila.Count - _faltaNascer < configWaveAtual.quantidadeBoss);
            _faltaNascer--;
            yield return new WaitForSeconds(intervaloEntreSpawns);
        }

        spawnDestaWaveConcluido = true;
        rotinaSpawn = null;

        if (inimigosVivos.Count == 0 && waveAtiva)
            FinalizarWave();
    }

    private void SortearFila()
    {
        _fila = new List<(GameObject, GameObject)>();
        int numero = numeroWave + 1;

        GameObject boss = ObterPrefabBossParaSpawn();
        if (configWaveAtual.quantidadeBoss > 0 && boss == null)
            Debug.LogWarning($"Wave {numero}: quantidadeBoss={configWaveAtual.quantidadeBoss} mas nenhum bossPrefab (wave nem raca).");
        for (int i = 0; boss != null && i < configWaveAtual.quantidadeBoss; i++)
            _fila.Add((boss, ObterPrefabBossFemininoParaSpawn()));

        if (configWaveAtual.modoWave == ModoWave.Aleatoria && monstros != null && monstros.Length > 0)
        {
            GameObject[] tropas = configRacaAtual?.prefabs ?? new GameObject[0];
            GameObject[] mulheres = configRacaAtual?.prefabsFemininos ?? new GameObject[0];
            foreach (int i in ComposicaoDaOnda.Sortear(numero, configWaveAtual.quantidadeComuns, tropas.Length, monstros.Length, _fila.Count > 0))
                _fila.Add(i < 0 ? (monstros[-1 - i], null) : (tropas[i], i < mulheres.Length ? mulheres[i] : null));
            return;
        }

        GameObject[] comuns = ObterPrefabsComuns();
        GameObject[] femininos = ObterPrefabsComunsFemininos();
        if (comuns == null || comuns.Length == 0)
        {
            if (configWaveAtual.quantidadeComuns > 0)
                Debug.LogWarning($"Wave {numero}: Nenhum prefab de inimigo comum disponivel.");
            return;
        }

        for (int i = 0; i < configWaveAtual.quantidadeComuns; i++)
        {
            int idx = configWaveAtual.modoWave == ModoWave.Fixa ? i % comuns.Length : Random.Range(0, comuns.Length);
            if (comuns[idx] != null)
                _fila.Add((comuns[idx], femininos != null && idx < femininos.Length ? femininos[idx] : null));
        }
    }

    private GameObject[] ObterPrefabsComuns()
    {
        if (configWaveAtual.modoWave == ModoWave.Fixa &&
            configWaveAtual.prefabsComuns != null &&
            configWaveAtual.prefabsComuns.Length > 0)
        {
            return configWaveAtual.prefabsComuns;
        }

        if (configRacaAtual != null && configRacaAtual.prefabs != null && configRacaAtual.prefabs.Length > 0)
        {
            return configRacaAtual.prefabs;
        }

        return null;
    }

    private GameObject[] ObterPrefabsComunsFemininos()
    {
        if (configWaveAtual.modoWave == ModoWave.Fixa &&
            configWaveAtual.prefabsComunsFemininos != null &&
            configWaveAtual.prefabsComunsFemininos.Length > 0)
        {
            return configWaveAtual.prefabsComunsFemininos;
        }

        if (configRacaAtual != null && configRacaAtual.prefabsFemininos != null && configRacaAtual.prefabsFemininos.Length > 0)
        {
            return configRacaAtual.prefabsFemininos;
        }

        return null;
    }

    private Transform ObterRotaPorLado(LadoSpawn lado)
    {
        if (rotasPai == null || rotasPai.childCount == 0)
            return null;

        // Mais de uma estrada pode sair do mesmo lado (bifurcação): o inimigo escolhe na hora.
        Transform[] doLado = rotasPai.Cast<Transform>().Where(r => LadoDaRota(r) == lado).ToArray();
        Transform rota = doLado.Length > 0 ? doLado[Random.Range(0, doLado.Length)] : rotasPai.GetChild(0);
        if (rota.childCount == 0)
            return null;

        return rota;
    }

    private GameObject ObterPrefabBossParaSpawn()
    {
        if (configWaveAtual != null && configWaveAtual.bossPrefab != null)
            return configWaveAtual.bossPrefab;
        if (configRacaAtual != null && configRacaAtual.bossPrefab != null)
            return configRacaAtual.bossPrefab;
        return null;
    }

    private GameObject ObterPrefabBossFemininoParaSpawn()
    {
        if (configWaveAtual != null && configWaveAtual.bossPrefabFeminino != null)
            return configWaveAtual.bossPrefabFeminino;
        if (configRacaAtual != null && configRacaAtual.bossPrefabFeminino != null)
            return configRacaAtual.bossPrefabFeminino;
        return null;
    }

    private void Spawnar(GameObject prefabMasculino, GameObject prefabFeminino, Transform rota, bool chefe)
    {
        bool gigante = chefe && prefabMasculino != null && ComposicaoDaOnda.Comum(TelaPixel.SimboloDe(prefabMasculino.name));
        GameObject prefab = SeletorPrefabPorSexo.Selecionar(prefabMasculino, prefabFeminino, out _);

        if (prefab == null)
        {
            Debug.LogWarning("Tentativa de spawnar um prefab nulo.");
            return;
        }

        if (rota == null || rota.childCount == 0)
        {
            Debug.LogWarning("Rota invalida para spawn!");
            return;
        }

        Transform pontoInicial = rota.GetChild(0);
        Vector2 offset = Random.insideUnitCircle * offsetSpawn;

        GameObject inimigo = Nascer(prefab, pontoInicial.position + (Vector3)offset, gigante ? ComposicaoDaOnda.ForcaDoGigante : 1f);
        inimigo.GetComponent<UnidadeController>().Chefe = chefe;
        if (gigante) inimigo.transform.localScale *= ComposicaoDaOnda.TamanhoDoGigante;
        if (inimigo.TryGetComponent(out MovimentoUnidade mov)) mov.DefinirRota(rota);
    }

    /// <summary>Mais uma igual a <paramref name="quem"/> (ou outro <paramref name="prefab"/>) no meio da onda, seguindo a mesma estrada. A onda espera por ela.</summary>
    public UnidadeController Reforcar(UnidadeController quem, Vector3 onde, float forca, float tamanho, GameObject prefab = null)
    {
        var novo = Nascer(prefab != null ? prefab : quem.Prefab, onde, forca).GetComponent<UnidadeController>();
        novo.Reforco = true;
        novo.transform.localScale *= tamanho;
        novo.GetComponent<MovimentoUnidade>().SeguirComo(quem.GetComponent<MovimentoUnidade>());
        return novo;
    }

    private GameObject Nascer(GameObject prefab, Vector3 onde, float forca)
    {
        GameObject inimigo = Instantiate(prefab, onde, Quaternion.identity);
        MovimentoUnidade mov = inimigo.GetComponent<MovimentoUnidade>();

        UnidadeController uc = inimigo.GetComponent<UnidadeController>();

        // Força facção Inimigo para todas as unidades spawnadas pela wave,
        // independente do que o prefab define como padrão.
        if (uc != null)
            uc.DefinirFaccaoParaSpawn(Faccao.Inimigo);

        if (uc != null)
        {
            if (TabelaDeArmaduras.RacaDe(uc) is TipoRaca raca)
            {
                (uc.vidaMaxima, uc.danoBase, mov.velocidade) = ComposicaoDaOnda.Numeros(raca, uc is BossGoblinNivel3);
            }
            uc.ForcaDaOnda = ComposicaoDaOnda.Forca(numeroWave) * ComposicaoDaOnda.ForcaDaFase(FaseIdentificacao.FaseAtualId) * forca;
            uc.OndaDeOrigem = Mathf.Max(1, numeroWave);
            uc.Prefab = prefab;
        }

        // Registra origem para logs de diagnóstico
        if (uc != null)
            ModificadoresPartidaTalentos.Aplicar(uc, talentTreeDatabase);
        BestiarioRunasSpawnAplicador.Aplicar(inimigo, uc, bestiarioDatabase);
        if (uc != null)
            uc.SincronizarVidaAposSpawn();

        inimigosVivos.Add(inimigo);
        StartCoroutine(MonitorarMorte(inimigo));
        return inimigo;
    }

    private IEnumerator MonitorarMorte(GameObject inimigo)
    {
        while (inimigo != null)
            yield return null;

        inimigosVivos.Remove(inimigo);

        if (inimigosVivos.Count == 0 && waveAtiva && spawnDestaWaveConcluido)
            FinalizarWave();
    }

    private void FinalizarWave()
    {
        waveAtiva = false;

        OnWaveCompletada?.Invoke(numeroWave);

        if (numeroWave >= TotalOndas)
        {
            Vencer();
            return;
        }

        tempoAtual = tempoEntreWaves;
        botaoPlay.interactable = true;

        DefinirProximaWave();
    }

    public void Vencer()
    {
        partidaFinalizada = true;
        tempoAtual = tempoEntreWaves;
        botaoPlay.interactable = false;
        if (RunExpPartida.Instance != null)
            RunExpPartida.Instance.ConcluirComVitoria();
        if (textoIndicadorOnda != null)
            textoIndicadorOnda.text = "Vitoria";
        Festa(Faccao.Jogador);
    }

    /// <summary>Quem ganhou comemora: a tropa do jogador na vitória, os inimigos quando o castelo cai.</summary>
    public static void Festa(Faccao vencedora)
    {
        foreach (UnidadeController u in FindObjectsByType<UnidadeController>(FindObjectsSortMode.None))
            if (u.faccao == vencedora) u.Festejar();
    }

    public void ReiniciarPartida()
    {
        Time.timeScale = 1f;

        if (rotinaSpawn != null)
            StopCoroutine(rotinaSpawn);

        StopAllCoroutines();

        SceneManager.LoadScene(SceneManager.GetActiveScene().buildIndex);
    }
}
