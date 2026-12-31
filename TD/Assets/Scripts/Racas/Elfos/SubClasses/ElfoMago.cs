using UnityEngine;

/// <summary>Do lado inimigo ataca o castelo; do lado do jogador, o inimigo mais próximo.</summary>
public class ElfoMago : UnidadeController
{
    [Header("Configuração de Ataque")]
    public float distanciaAtaque = 4f;

    public GameObject magiaPrefab;

    private float proximoAtaque;
    private Transform castelo;

    public override float AlcanceDeTiro => distanciaAtaque;

    public override void ExecutarAtaqueIA(UnidadeController alvo) => Atirar(magiaPrefab, alvo.transform, GetDanoAtaque());

    protected override void Start()
    {
        faccao = Faccao.Inimigo;

        base.Start();

        GameObject goCastelo = GameObject.FindGameObjectWithTag("Castelo");
        if (goCastelo != null && goCastelo.TryGetComponent(out EstruturasController c) && c.faccao != faccao)
            castelo = goCastelo.transform;
    }

    private void Update()
    {
        if (!estaVivo || IAManda) return;

        Transform alvo = castelo;
        if (alvo == null)
        {
            UnidadeController inimigo = EncontrarInimigoMaisProximo(distanciaAtaque);
            if (inimigo == null) return;
            alvo = inimigo.transform;
        }

        if (Vector2.Distance(transform.position, alvo.position) > distanciaAtaque * ReliquiaDoJogador.AlcanceDe(this))
        {
            movimento?.ContinuarMovimento();
            return;
        }

        movimento?.PararMovimento();
        if (Time.time < proximoAtaque) return;
        proximoAtaque = Time.time + GetIntervaloAtaque();
        Atirar(magiaPrefab, alvo, GetDanoAtaque());
    }

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = Color.cyan;
        Gizmos.DrawWireSphere(transform.position, distanciaAtaque);
    }
}