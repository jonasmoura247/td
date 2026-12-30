using UnityEngine;

/// <summary>
/// Controller da feiticeira humana. Unidade de combate mago.
/// Se SistemaIAUnidade estiver presente, este Update() é ignorado.
/// </summary>
public class HumanoFeiticeiraController : HumanoController
{
    [Header("Configuração de Ataque")]
    [SerializeField] private float rangeDeAtaque = 30f;

    [SerializeField] private GameObject fireballPrefab;
    [SerializeField] private AudioClip somFireball;

    private float proximoAtaque;
    private SistemaIAUnidade _ia;

    public override float AlcanceDeTiro => rangeDeAtaque;

    protected override void Start()
    {
        faccao = Faccao.Jogador;
        base.Start();
        _ia = GetComponent<SistemaIAUnidade>();
        CarregarRecursos();
    }

    private void Update()
    {
        if (_ia != null && _ia.enabled) return;
        if (!estaVivo) return;

        UnidadeController inimigo = EncontrarInimigoMaisProximo(rangeDeAtaque);
        if (inimigo == null)
        {
            if (faccao == Faccao.Inimigo) movimento?.ContinuarMovimento();
            else movimento?.PararMovimento();
            return;
        }

        float dist = Vector2.Distance(transform.position, inimigo.transform.position);
        if (dist <= rangeDeAtaque)
        {
            movimento?.PararMovimento();
            AtacarLegado(inimigo.transform);
        }
        else
        {
            movimento?.ContinuarMovimento();
        }
    }

    // ── Chamado pelo SistemaIAUnidade ────────────────────────────────────

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null) return;
        LancarMagia(alvo.transform);
    }

    private void LancarMagia(Transform alvo)
    {
        CarregarRecursos();
        Atirar(fireballPrefab, alvo, GetDanoAtaque());
        if (somFireball != null)
            AudioSource.PlayClipAtPoint(somFireball, transform.position);
    }

    // ── Legado ──────────────────────────────────────────────────────────

    private void AtacarLegado(Transform alvo)
    {
        if (Time.time < proximoAtaque || alvo == null) return;
        proximoAtaque = Time.time + GetIntervaloAtaque();
        LancarMagia(alvo);
    }

    private void CarregarRecursos()
    {
        if (fireballPrefab == null)
            fireballPrefab = Resources.Load<GameObject>("Fireball");
        if (somFireball == null)
            somFireball = Resources.Load<AudioClip>("Sons/Humanos/Feiticeiro/fireball");
    }

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = Color.magenta;
        Gizmos.DrawWireSphere(transform.position, rangeDeAtaque);
    }
}
