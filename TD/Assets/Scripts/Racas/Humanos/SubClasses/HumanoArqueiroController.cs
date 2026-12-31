using UnityEngine;

/// <summary>
/// Controller do arqueiro humano. Unidade de combate à distância.
/// Se SistemaIAUnidade estiver presente no prefab, este Update() é ignorado
/// e o ataque é executado via ExecutarAtaqueIA().
/// </summary>
public class HumanoArqueiroController : HumanoController
{
    [Header("Configuracao Arqueiro")]
    [SerializeField] private float alcanceAtaque = 25f;
    [SerializeField] private int danoFlecha = 2;
    [SerializeField] private GameObject prefabFlecha;

    private float proximoAtaque;
    private SistemaIAUnidade _ia;

    public override float AlcanceDeTiro => 25f * HabilidadeDoJogador.AlcanceDoArqueiro; // vale antes do Start, que põe o mesmo valor no prefab

    protected override void Start()
    {
        faccao = Faccao.Jogador;
        alcanceAtaque = AlcanceDeTiro;
        danoFlecha = 2;
        base.Start();
        _ia = GetComponent<SistemaIAUnidade>();
        CarregarPrefabFlechaSeNecessario();
    }

    private void Update()
    {
        // SistemaIAUnidade presente: delega toda a lógica de AI a ele
        if (_ia != null && _ia.enabled) return;

        if (!estaVivo) return;

        UnidadeController inimigoProximo = EncontrarInimigoMaisProximo(alcanceAtaque);
        if (!EhAlvoInimigoValido(inimigoProximo))
        {
            movimento?.ContinuarMovimento();
            return;
        }

        float distancia = Vector2.Distance(transform.position, inimigoProximo.transform.position);
        if (distancia <= alcanceAtaque)
        {
            movimento?.PararMovimento();
            AtacarLegado(inimigoProximo.transform);
            return;
        }

        movimento?.ContinuarMovimento();
    }

    // ── Chamado pelo SistemaIAUnidade (sem cooldown próprio — IA gerencia) ──

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null) return;
        CarregarPrefabFlechaSeNecessario();
        Atirar(prefabFlecha, alvo.transform, danoFlecha);
    }

    // ── Usado pelo Update() legado (com cooldown próprio) ──────────────────

    private void AtacarLegado(Transform alvo)
    {
        if (Time.time < proximoAtaque || alvo == null) return;
        CarregarPrefabFlechaSeNecessario();
        proximoAtaque = Time.time + GetIntervaloAtaque();
        Atirar(prefabFlecha, alvo, danoFlecha);
    }

    private void CarregarPrefabFlechaSeNecessario()
    {
        if (prefabFlecha != null) return;
        prefabFlecha = Resources.Load<GameObject>("Projetis/Flecha");
        if (prefabFlecha == null)
            Debug.LogError($"[HumanoArqueiroController] prefabFlecha não encontrado em Resources/Projetis/Flecha. Atribua o prefab da flecha no componente '{name}'.", this);
    }
}
