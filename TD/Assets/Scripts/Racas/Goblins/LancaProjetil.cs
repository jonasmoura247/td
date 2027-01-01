using UnityEngine;

public class LancaProjetil : MonoBehaviour
{
    public float velocidade = 8f;
    public float distanciaImpacto = 0.5f;

    [Tooltip("0 = sem limite. Evita projéteis presos se o alvo fugir ou for destruído de forma anómala.")]
    public float tempoVidaMaximo = 0f;

    [Tooltip("Se ativo, regista no console cada impacto com dano.")]
    public bool registrarImpactoNoConsole = false;

    private Transform alvo;
    private int dano;
    private string origemNome;
    private float tempoCriacao;
    private System.Action aoAcertar;

    /// <summary>Quem atirou, para as habilidades dele valerem no acerto.</summary>
    public UnidadeController Autor { get; set; }

    public void Inicializar(
        Transform novoAlvo,
        int novoDano,
        string nomeOrigem = null,
        System.Action aoAcertar = null) // no lugar do dano direto: quem lançou resolve o golpe
    {
        alvo = novoAlvo;
        dano = novoDano;
        origemNome = nomeOrigem;
        this.aoAcertar = aoAcertar;
        tempoCriacao = Time.time;
    }

    private void Update()
    {
        if (tempoVidaMaximo > 0f && Time.time - tempoCriacao >= tempoVidaMaximo)
        {
            Destroy(gameObject);
            return;
        }

        if (alvo == null)
        {
            Destroy(gameObject);
            return;
        }

        IDanificavel vidaAlvo = alvo.GetComponentInParent<IDanificavel>();
        if (vidaAlvo != null && !vidaAlvo.EstaVivo)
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
            if (aoAcertar != null) aoAcertar();
            else if (vidaAlvo != null && vidaAlvo.EstaVivo && !EstadoDaUnidade.Errou(Autor))
            {
                Vector3 posFeedback = alvo.position;
                int forte = HabilidadeDoJogador.DanoDoGolpe(Autor, vidaAlvo as UnidadeController, dano, out bool critico);
                bool pegou = ServicoAplicacaoDano.Aplicar(
                    vidaAlvo,
                    posFeedback,
                    forte,
                    PedidoDanoFlutuante.Criar(forte, TipoDanoCombate.Fisico, critico),
                    dispararProcsRunaBestiario: true,
                    tiro: true,
                    de: Autor != null ? Autor.transform.position : transform.position);
                if (pegou && vidaAlvo is UnidadeController u)
                {
                    if (TryGetComponent(out FlechaNoMapa flecha)) flecha.Levar(u);
                    if (Autor != null) Autor.GolpePegou(u);
                }
                if (registrarImpactoNoConsole)
                {
                    string origem = string.IsNullOrEmpty(origemNome) ? "Projetil" : origemNome;
                    Debug.Log($"[LancaProjetil] {origem} causou {dano} de dano em {alvo.name}.");
                }
            }

            Destroy(gameObject);
        }
    }
}