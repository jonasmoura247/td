using System.Collections;
using UnityEngine;

/// <summary>Ovo da Formiga Rainha: treme e choca se ninguém quebrar.</summary>
public class MobOvo : MobParado
{
    private const float Choca = 6f, Tremendo = 0.9f;

    protected override void Start()
    {
        Ser(40, 0, 0f);
        base.Start();
        StartCoroutine(Chocar());
    }

    private IEnumerator Chocar()
    {
        yield return new WaitForSeconds(Choca - Tremendo);
        NotificarAtaque();
        yield return new WaitForSeconds(Tremendo);
        if (!estaVivo) yield break;
        if (Ondas != null)
        {
            foreach (float lado in new[] { -0.6f, 0.6f }) Chamar(transform.position + Vector3.right * lado, 0.8f);
            Combinacoes.Avisar(this, "Chocou!", Dourado);
        }
        Abrir();
    }
}
