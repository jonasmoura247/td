using UnityEngine;
using UnityEngine.Serialization;

/// <summary>Criatura que ataca de longe, em unidades e na muralha.</summary>
public abstract class MobAtirador : MobController
{
    private const float AlcanceCastelo = 13f;  // a muralha fica a até 9,6 do centro
    private const float RaioMuralha = 5f;
    private const float VelocidadeDaLanca = 25f;

    [FormerlySerializedAs("lancaPrefab")] [SerializeField] private GameObject tiroPrefab;

    private SistemaIAUnidade _ia;
    private CasteloController _castelo;
    private float _proximoAtaque;

    protected virtual float Escala => 1f;
    protected virtual float AlturaDaMao => 1.6f;

    public override bool AtacaCasteloDeLonge => true;

    protected override void Start()
    {
        base.Start();
        _ia = GetComponent<SistemaIAUnidade>();
        _castelo = FindFirstObjectByType<CasteloController>();
    }

    protected override void Update()
    {
        base.Update();
        // Com uma unidade por perto quem manda é a IA; sem ninguém, o alvo é o castelo.
        if (!estaVivo || _castelo == null || !_castelo.EstaVivo) return;
        if (_ia != null && _ia.Estado != EstadoIA.Ocioso) return;
        if (Vector2.Distance(transform.position, _castelo.transform.position) > AlcanceCastelo * ReliquiaDoJogador.AlcanceDe(this)) return;

        movimento.PararMovimento();
        if (Time.time < _proximoAtaque) return;
        _proximoAtaque = Time.time + GetIntervaloAtaque();
        Golpear(_castelo.transform, () => Arremessar(_castelo.transform, RaioMuralha, _ => { if (_castelo != null) _castelo.ReceberGolpe(this); }));
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null || !alvo.EstaVivo) return;
        Golpear(alvo.transform, () => { if (alvo.EstaVivo) Arremessar(alvo.transform, 0.5f, tipo => { if (alvo != null && alvo.EstaVivo) Ferir(alvo, tipo); }); });
    }

    /// <summary>O golpe só vale quando o tiro chega, e só se quem atirou ainda está de pé.</summary>
    protected virtual void Arremessar(Transform alvo, float distancia, System.Action<TipoDanoCombate> chegou)
    {
        GameObject tiro = Instantiate(tiroPrefab, transform.position + Vector3.up * AlturaDaMao, Quaternion.identity);
        tiro.transform.localScale *= Escala;
        void Chegar(TipoDanoCombate tipo) { if (this != null && estaVivo) chegou(tipo); }
        if (tiro.TryGetComponent(out LancaProjetil lanca))
        {
            (lanca.velocidade, lanca.distanciaImpacto) = (VelocidadeDaLanca, distancia);
            lanca.Inicializar(alvo, 0, name, () => Chegar(TipoDanoCombate.Fisico));
        }
        else if (tiro.TryGetComponent(out FireballProjetil magia))
        {
            magia.distanciaImpacto = distancia;
            magia.Inicializar(alvo, 0, name, () => Chegar(TipoDanoCombate.Magico));
        }
    }
}
