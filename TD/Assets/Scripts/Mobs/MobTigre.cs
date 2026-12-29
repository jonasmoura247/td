using System.Collections;
using UnityEngine;

/// <summary>Salta em cima da primeira tropa que vê e cai batendo dobrado.</summary>
public class MobTigre : MobController
{
    private const float Visao = 9f, Perto = 2.2f, TempoNoAr = 0.45f, Altura = 2.4f;

    private bool _saltou;

    protected override void Start()
    {
        vidaMaxima = 80;
        danoBase   = 14;
        movimento.velocidade = 11f;
        base.Start();
    }

    protected override void Update()
    {
        if (_saltou || !estaVivo) return;
        UnidadeController alvo = EncontrarInimigoMaisProximo(Visao);
        if (alvo == null) return;
        _saltou = true;
        if (Vector2.Distance(alvo.transform.position, transform.position) > Perto) StartCoroutine(Saltar(alvo));
    }

    private IEnumerator Saltar(UnidadeController alvo)
    {
        var ia = GetComponent<SistemaIAUnidade>();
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
        if (ia != null) ia.enabled = true;
        EfeitoVisual.Tocar("poeira", chegada, 14f, 2);
        if (alvo == null || !alvo.EstaVivo) yield break;
        multiplicadorDano *= 2f;
        Ferir(alvo);
        multiplicadorDano /= 2f;
    }
}
