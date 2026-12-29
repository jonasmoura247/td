using System.Collections;
using UnityEngine;

/// <summary>Ao ver uma tropa de longe, tem chance de saltar em cima dela e cair batendo dobrado.</summary>
public class MobTigre : MobController
{
    private const float Visao = 9f, Perto = 2.2f, TempoNoAr = 0.45f, Altura = 2.4f;

    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        vidaMaxima = 80;
        danoBase   = 14;
        movimento.velocidade = 11f;
        base.Start();
    }

    protected override float Recarga => 2f;

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Visao);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= Perto) return false;
        if (Sorte()) StartCoroutine(Saltar(alvo));
        return true; // sem sorte, vai andando e tenta de novo depois da recarga
    }

    private IEnumerator Saltar(UnidadeController alvo)
    {
        var ia = GetComponent<SistemaIAUnidade>();
        bool pensava = ia != null && ia.enabled;
        if (ia != null) ia.enabled = false;
        rb.simulated = false; // no ar não esbarra em nada
        NotificarAtaque();
        Vector3 saida = transform.position, chegada = saida;
        for (float t = 0f; t < TempoNoAr && estaVivo; t += Time.deltaTime)
        {
            float u = t / TempoNoAr;
            if (alvo != null) chegada = alvo.transform.position + (saida - alvo.transform.position).normalized;
            transform.position = Vector3.Lerp(saida, chegada, u) + Vector3.up * (Altura * 4f * u * (1f - u));
            yield return null;
        }
        if (!estaVivo) yield break;
        transform.position = chegada;
        rb.simulated = true;
        if (ia != null) ia.enabled = pensava;
        EfeitoVisual.Tocar("poeira", chegada, 14f, 2);
        if (alvo == null || !alvo.EstaVivo) yield break;
        multiplicadorDano *= 2f;
        Ferir(alvo);
        multiplicadorDano /= 2f;
    }
}
