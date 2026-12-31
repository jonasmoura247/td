using System.Collections;
using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Com tropa por perto, dá uma volta correndo em círculo e queima tudo por onde passa.</summary>
public class MobMulaInfernal : MobController
{
    private const float Visao = 6.5f, RaioDaVolta = 3.4f, Volta = 1.5f, Largura = 2.4f, EntreChamas = 0.12f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(460, 24, 9f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Visao).Count == 0) return false;
        Combinacoes.Avisar(this, "Roda de fogo!", Fogo);
        StartCoroutine(Passar(1f, Volta, intocavel: false));
        StartCoroutine(Girar());
        return true;
    }

    private IEnumerator Girar()
    {
        bool andava = movimento.EstaMovimentando();
        movimento.EntrarModoLivre();
        var pegos = new HashSet<UnidadeController>();
        float lado = Random.value < 0.5f ? 1f : -1f, giro = 2f * Mathf.PI / Volta, chama = 0f;
        for (float t = 0f; t < Volta && estaVivo; t += Time.fixedDeltaTime)
        {
            float a = giro * t;
            rb.linearVelocity = new Vector2(Mathf.Cos(a), lado * Mathf.Sin(a) / 2f) * (RaioDaVolta * giro); // a tela achata a altura
            if (t >= chama)
            {
                chama += EntreChamas;
                EfeitoVisual.Tocar("chama", transform.position, 10f, 1, 1.2f);
            }
            foreach (UnidadeController u in EmVolta(Largura))
            {
                if (!pegos.Add(u)) continue;
                Ferir(u, TipoDanoCombate.Fogo);
                Contaminar(u, 1f);
            }
            yield return new WaitForFixedUpdate();
        }
        if (!estaVivo) yield break;
        if (andava) movimento.EntrarModoWaypoints();
        else movimento.PararMovimento();
    }
}
