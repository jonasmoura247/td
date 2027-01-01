using System.Collections;
using UnityEngine;

/// <summary>Chefe. Sem vida, desmonta. Se ninguém quebrar os ossos a tempo, ele se levanta com meia vida, quantas vezes for.</summary>
public class MobEsqueletoRei : MobController
{
    public const float NoChao = 6f;
    private const float VidaDosOssos = 0.25f, VidaAoVoltar = 0.5f;
    private static readonly Color Alma = new Color32(96, 236, 206, 255);

    public bool EmOssos { get; private set; }

    protected override void Start()
    {
        Ser(200, 18, 6f);
        base.Start();
    }

    public override int DanoNoCastelo() => EmOssos ? 0 : base.DanoNoCastelo();

    protected override void Morrer()
    {
        if (!estaVivo) return;
        if (EmOssos) { base.Morrer(); return; }
        StartCoroutine(Desmontar());
    }

    private IEnumerator Desmontar()
    {
        EmOssos = true;
        vidaAtual = Mathf.Max(1, Mathf.RoundToInt(vidaMaxima * VidaDosOssos));
        if (TryGetComponent(out ClaraoDeDano clarao)) clarao.enabled = true;
        if (TryGetComponent(out ControladorEfeitosStatusUnidade males)) males.Limpar();
        Combinacoes.Avisar(this, "Quebre os ossos!", Alma);

        TryGetComponent(out SistemaIAUnidade ia);
        TryGetComponent(out AnimadorCriatura animador);
        bool pensava = ia != null && ia.enabled;
        if (pensava) ia.LimparAlvo();
        movimento.PararMovimento();
        rb.constraints = RigidbodyConstraints2D.FreezeAll;
        float demora = animador != null ? animador.Desmontar() : 0f;
        bool levantando = false;
        for (float t = 0f; t < NoChao && estaVivo; t += Time.deltaTime)
        {
            if (ia != null) ia.enabled = false; // um atordoamento que acaba agora a ligaria de volta
            if (!levantando && t >= NoChao - demora)
            {
                levantando = true;
                animador?.Remontar();
                Onda(Alma, "Remontando!");
            }
            yield return null;
        }
        if (!estaVivo) yield break;
        EmOssos = false;
        vidaAtual = Mathf.Max(vidaAtual, Mathf.RoundToInt(vidaMaxima * VidaAoVoltar));
        rb.constraints = RigidbodyConstraints2D.FreezeRotation;
        if (ia != null) ia.enabled = pensava;
        movimento.EntrarModoWaypoints();
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (!EmOssos) base.ExecutarAtaqueIA(alvo);
    }
}
