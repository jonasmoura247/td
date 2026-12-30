using UnityEngine;

public class ElfoAssassino : ElfoController
{
    [SerializeField] private float multiplicadorDanoAssassino = 1f;
    [Header("Configuracao Ranged")]
    [SerializeField] private float alcanceAtaque = 25f;
    [SerializeField] private int danoFlecha = 2;
    [SerializeField] private GameObject prefabFlecha;

    private float proximoAtaque;
    private SistemaIAUnidade _ia;
    private PatrulhaUnidade _patrulha;

    public override float AlcanceDeTiro => 25f; // vale antes do Start, que põe o mesmo valor no prefab

    protected override void Start()
    {
        alcanceAtaque = AlcanceDeTiro;
        danoFlecha = 2;
        base.Start();
        _ia = GetComponent<SistemaIAUnidade>();
        _patrulha = GetComponent<PatrulhaUnidade>();
        CarregarPrefabFlechaSeNecessario();
    }

    private void Update()
    {
        if (_ia != null && _ia.enabled) return;
        if (_patrulha != null && _patrulha.EstaPatrulhando) return;
        if (!estaVivo) return;

        UnidadeController inimigo = EncontrarInimigoMaisProximo(alcanceAtaque);
        if (!EhAlvoInimigoValido(inimigo))
        {
            movimento?.ContinuarMovimento();
            return;
        }

        float dist = Vector2.Distance(transform.position, inimigo.transform.position);
        if (dist <= alcanceAtaque)
        {
            movimento?.PararMovimento();
            AtacarLegado(inimigo.transform);
            return;
        }

        movimento?.ContinuarMovimento();
    }

    // ── Chamado pelo SistemaIAUnidade ────────────────────────────────────

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null) return;
        CarregarPrefabFlechaSeNecessario();
        Atirar(prefabFlecha, alvo.transform, danoFlecha);
    }

    // ── Legado ──────────────────────────────────────────────────────────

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
            Debug.LogError($"[ElfoAssassino] prefabFlecha não encontrado em Resources/Projetis/Flecha. Atribua o prefab da flecha no componente '{name}'.", this);
    }

    public override int GetDanoMagicoFinal()
        => Mathf.RoundToInt(base.GetDanoMagicoFinal() * multiplicadorDanoAssassino);

    public override int GetDanoAtaque() => AplicarModificadoresTalentosDano(GetDanoMagicoFinal());
}
