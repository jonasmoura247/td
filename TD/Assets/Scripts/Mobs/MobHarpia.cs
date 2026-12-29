using UnityEngine;

/// <summary>Voa até perto do castelo, arremessa a lança de longe, em unidades e na muralha, e grita com uma torre, que atira na metade do ritmo.</summary>
public class MobHarpia : MobController
{
    private const float AlcanceCastelo = 13f;  // a muralha fica a até 9,6 do centro
    private const float RaioMuralha = 5f;
    private const float VelocidadeLanca = 25f;
    private static readonly Vector3 AlturaDaMao = new Vector3(0f, 2f);

    private const float AlcanceDoGrito = 9f, RitmoDaTorre = 0.5f, DuracaoDoGrito = 4f;

    [SerializeField] private GameObject lancaPrefab;

    private SistemaIAUnidade _ia;
    private AnimadorCriatura _animador;
    private CasteloController _castelo;
    private float _proximoAtaque;

    public override bool AtacaCasteloDeLonge => true;
    protected override float Recarga => 9f;

    protected override void Start()
    {
        vidaMaxima = 90;
        danoBase   = 12;
        movimento.velocidade = 10f;

        // Voadores ignoram waypoints e voam direto ao castelo
        gameObject.AddComponent<ComportamentoVoador>();

        base.Start();
        _ia = GetComponent<SistemaIAUnidade>();
        _animador = GetComponent<AnimadorCriatura>();
        _castelo = FindFirstObjectByType<CasteloController>();
    }

    protected override bool UsarHabilidade()
    {
        TorreController torre = TorreParaEnfeiticar(AlcanceDoGrito);
        if (torre == null || !torre.Enfeiticar(RitmoDaTorre, DuracaoDoGrito, "grito")) return false;
        EfeitoVisual.Tocar("onda", transform.position + AlturaDaMao, 14f, 40)?.Pintar(new Color32(255, 214, 70, 255));
        Combinacoes.Avisar(this, "Grito!", new Color32(255, 214, 70, 255));
        return true;
    }

    protected override void Update()
    {
        base.Update();
        // Com uma unidade por perto quem manda é a IA; sem ninguém, o alvo é o castelo.
        if (!estaVivo || _castelo == null || !_castelo.EstaVivo) return;
        if (_ia != null && _ia.Estado != EstadoIA.Ocioso) return;
        if (Vector2.Distance(transform.position, _castelo.transform.position) > AlcanceCastelo) return;

        movimento.PararMovimento();
        if (Time.time < _proximoAtaque) return;
        _proximoAtaque = Time.time + GetIntervaloAtaque();
        NotificarAtaque();
        if (_animador != null) _animador.OlharPara(_castelo.transform.position);
        NoMomentoDoGolpe(() =>
        {
            if (_castelo == null) return;
            LancaProjetil lanca = Arremessar(_castelo.transform, () => { if (this != null && estaVivo) _castelo.ReceberGolpe(this); });
            lanca.distanciaImpacto = RaioMuralha;
        });
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null || !alvo.EstaVivo) return;
        NotificarAtaque();
        NoMomentoDoGolpe(() => { if (alvo != null && alvo.EstaVivo) Arremessar(alvo.transform); });
    }

    private LancaProjetil Arremessar(Transform alvo, System.Action aoAcertar = null)
    {
        var lanca = Instantiate(lancaPrefab, transform.position + AlturaDaMao, Quaternion.identity).GetComponent<LancaProjetil>();
        lanca.velocidade = VelocidadeLanca;
        lanca.transform.localScale *= 0.6f; // do tamanho da que ela segura
        lanca.Inicializar(alvo, GetDanoAtaque(), name, aoAcertar: aoAcertar);
        return lanca;
    }
}
