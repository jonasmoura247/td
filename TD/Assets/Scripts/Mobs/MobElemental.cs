using UnityEngine;

/// <summary>Explode quando cai e põe fogo nas tropas em volta.</summary>
public class MobElemental : MobController
{
    protected override void Start()
    {
        Ser(150, 17, 7f);
        base.Start();
    }

    protected override void Morrer()
    {
        if (!estaVivo) return;
        EfeitoVisual.Tocar("fogo", transform.position, 15f, 32)?.Pintar(Color.white, 1.4f);
        foreach (UnidadeController u in EmVolta(3f))
        {
            Ferir(u, TipoDanoCombate.Fogo);
            Contaminar(u);
        }
        base.Morrer();
    }
}
