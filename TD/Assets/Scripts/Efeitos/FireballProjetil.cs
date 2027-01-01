using UnityEngine;

/// <summary>
/// Projétil de fireball que se move em direção ao alvo e aplica dano a cada inimigo que acertar.
/// </summary>
public class FireballProjetil : MonoBehaviour
{
    [SerializeField] private float velocidade = 12f;
    private const int DanoFireballPadrao = 10;

    [System.NonSerialized] public float distanciaImpacto = 0.3f;
    private System.Action aoAcertar;

    /// <summary>Quem lançou, para as habilidades dele valerem no acerto.</summary>
    public UnidadeController Autor { get; set; }

    private Transform alvo;
    private string origemNome;
    private int danoAplicar = DanoFireballPadrao;

    /// <param name="aoAcertar">No lugar do dano direto: quem lançou resolve o golpe.</param>
    public void Inicializar(Transform novoAlvo, int novoDano, string nomeOrigem = null, System.Action aoAcertar = null)
    {
        this.aoAcertar = aoAcertar;
        alvo = novoAlvo;
        origemNome = nomeOrigem;
        danoAplicar = novoDano > 0 ? novoDano : DanoFireballPadrao;
    }

    private void Update()
    {
        if (alvo == null)
        {
            Destroy(gameObject);
            return;
        }

        Vector2 direcao = (alvo.position - transform.position).normalized;

        transform.position += (Vector3)(direcao * velocidade * Time.deltaTime);

        float angulo = Mathf.Atan2(direcao.y, direcao.x) * Mathf.Rad2Deg;
        transform.rotation = Quaternion.Euler(0, 0, angulo - 90f);

        float distancia = Vector2.Distance(transform.position, alvo.position);

        if (distancia <= distanciaImpacto)
        {
            IDanificavel danificavel = alvo.GetComponentInParent<IDanificavel>();

            if (aoAcertar != null) aoAcertar();
            else if (danificavel != null && danificavel.EstaVivo && !EstadoDaUnidade.Errou(Autor))
            {
                int forte = HabilidadeDoJogador.DanoDoGolpe(Autor, danificavel as UnidadeController, danoAplicar, out bool critico);
                bool pegou = ServicoAplicacaoDano.Aplicar(
                    danificavel,
                    alvo.position,
                    forte,
                    PedidoDanoFlutuante.Criar(forte, TipoDanoCombate.Magico, critico),
                    dispararProcsRunaBestiario: true,
                    tiro: true,
                    de: Autor != null ? Autor.transform.position : transform.position);
                if (pegou && Autor != null && danificavel is UnidadeController u) Autor.GolpePegou(u);
            }

            Destroy(gameObject);
        }
    }
}
