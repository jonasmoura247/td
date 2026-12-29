using System.Collections;
using UnityEngine;

/// <summary>Abaixa a cabeça e tem chance de investir: bate mais forte e empurra a tropa.</summary>
public class MobJavali : MobController
{
    protected override float Recarga => 3f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(90, 12, 10f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(8f);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= 2.2f) return false;
        if (Sorte()) StartCoroutine(Investir(alvo));
        return true;
    }

    private IEnumerator Investir(UnidadeController alvo)
    {
        yield return Saltar(alvo, 0f, 0.4f, 1.5f);
        if (!estaVivo || alvo == null || !alvo.EstaVivo) yield break;
        Empurrar(alvo, 2.5f);
        Combinacoes.Avisar(this, "Investida!", Dourado);
    }
}
