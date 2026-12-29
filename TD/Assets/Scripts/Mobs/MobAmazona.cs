using System.Collections;
using UnityEngine;

/// <summary>Gira a lança e acerta todos em volta.</summary>
public class MobAmazona : MobController
{
    private const float Raio = 2.8f, TempoDoGiro = 0.4f;

    protected override void Start()
    {
        vidaMaxima = 70;
        danoBase   = 16;
        movimento.velocidade = 7f;
        base.Start();
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null || !alvo.EstaVivo) return;
        NotificarAtaque();
        StartCoroutine(Girar());
        NoMomentoDoGolpe(() =>
        {
            EfeitoVisual.Tocar("onda", transform.position, 20f, -1)?.Pintar(new Color32(255, 214, 120, 255));
            foreach (UnidadeController u in Combinacoes.Vizinhos(transform.position, Raio, OutroLado)) Ferir(u);
        });
    }

    private IEnumerator Girar()
    {
        if (!TryGetComponent(out AnimadorCriatura animador)) yield break;
        for (float t = 0f; t < TempoDoGiro; t += Time.deltaTime)
        {
            float a = t / TempoDoGiro * 2f * Mathf.PI;
            animador.OlharPara((Vector2)transform.position + new Vector2(Mathf.Cos(a), Mathf.Sin(a) * 0.5f));
            yield return null;
        }
    }
}
