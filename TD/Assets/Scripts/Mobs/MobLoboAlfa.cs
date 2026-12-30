using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Uiva e todos os inimigos em volta correm mais por um tempo.</summary>
public class MobLoboAlfa : MobController
{
    private const float Raio = 9f, Pressa = 1.5f, Duracao = 4f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(220, 16, 9f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> bando = Aliados(Raio);
        if (bando.Count == 0) return false;
        foreach (UnidadeController u in bando)
        {
            EstadoDaUnidade.De(u).Acelerar(Pressa, Duracao);
            EfeitoVisual.Tocar("poeira", u.transform.position, 12f, 2)?.Pintar(Gelo);
        }
        EstadoDaUnidade.De(this).Acelerar(Pressa, Duracao);
        Onda(Gelo, "Auuuu!", 2.4f);
        return true;
    }
}
