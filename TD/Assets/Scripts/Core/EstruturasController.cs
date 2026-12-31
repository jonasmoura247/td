using UnityEngine;

public class EstruturasController : MonoBehaviour, IDanificavel
{
    [Header("Configura��es de Estrutura")]
    public int vidaMaxima = 15;
    protected int vidaAtual;
    protected bool destruida = false;

    [Header("Faccao")]
    public Faccao faccao;

    /// <summary>Avisa a fração de vida (0 a 1) a cada dano, antes de a estrutura ser destruída.</summary>
    public event System.Action<float> AoMudarVida;

    public bool EstaVivo => !destruida;
    public bool EstaDestruida => destruida;

    protected virtual void Start()
    {
        if (vidaMaxima <= 0)
            vidaMaxima = 1;

        vidaAtual = vidaMaxima;
    }

    public virtual void ReceberDano(int quantidade)
    {
        if (destruida || quantidade <= 0)
            return;

        ServicoDanoFlutuante.Mostrar(
            transform.position,
            PedidoDanoFlutuante.Criar(quantidade, TipoDanoCombate.Fisico));

        AplicarDanoSomenteVida(quantidade);
    }

    /// <summary>Aplica perda de vida sem texto (o feedback j? foi exibido por <see cref="ServicoAplicacaoDano"/>).</summary>
    public void AplicarDanoSomenteVida(int quantidade)
    {
        if (destruida || quantidade <= 0)
            return;

        vidaAtual -= quantidade;
        AoMudarVida?.Invoke(Mathf.Clamp01((float)vidaAtual / vidaMaxima));

        if (vidaAtual <= 0)
            DestruirEstrutura();
    }

    protected virtual void DestruirEstrutura()
    {
        destruida = true;

        if (faccao == Faccao.Jogador)
            GameManager.Instance.GameOver();

        Destroy(gameObject);
    }

    public void Curar(int quanto)
    {
        if (destruida || quanto <= 0 || vidaAtual >= vidaMaxima) return;
        vidaAtual = Mathf.Min(vidaMaxima, vidaAtual + quanto);
        AoMudarVida?.Invoke((float)vidaAtual / vidaMaxima);
    }

    public int GetVidaAtual() => vidaAtual;
}