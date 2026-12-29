using System.Collections.Generic;
using UnityEngine;

/// <summary>Pisa no chão, fere e joga para longe todas as tropas em volta.</summary>
public class MobMamute : MobController
{
    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(420, 24, 4f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> perto = EmVolta(3.6f);
        if (perto.Count == 0) return false;
        foreach (UnidadeController u in perto)
        {
            Ferir(u, vezes: 0.6f);
            if (u.EstaVivo) Empurrar(u, 2.5f);
        }
        Onda(Cinza, "Pisada!", 1.2f);
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2);
        TremorDaCamera.Tremer();
        return true;
    }
}
