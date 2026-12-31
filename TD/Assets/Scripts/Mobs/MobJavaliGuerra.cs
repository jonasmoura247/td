using System.Collections;
using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Investe pela estrada e atravessa a defesa: fere e joga para o lado cada tropa do caminho. Na corrida, ninguém o segura.</summary>
public class MobJavaliGuerra : MobController
{
    private const float Visao = 8f, Corrida = 1.1f, Pressa = 3f, Largura = 2.2f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(260, 16, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Visao).Count == 0) return false;
        NotificarAtaque();
        Combinacoes.Avisar(this, "Investida!", Dourado);
        StartCoroutine(Passar(Pressa, Corrida, intocavel: false));
        StartCoroutine(Atropelar());
        return true;
    }

    private IEnumerator Atropelar()
    {
        var pegos = new HashSet<UnidadeController>();
        for (float t = 0f; t < Corrida && estaVivo; t += Time.deltaTime)
        {
            foreach (UnidadeController u in EmVolta(Largura))
            {
                if (!pegos.Add(u)) continue;
                Ferir(u, vezes: 1.5f);
                if (u.EstaVivo) Empurrar(u, 2.5f);
                EfeitoVisual.Tocar("poeira", u.transform.position, 14f, 2);
            }
            yield return null;
        }
    }
}
