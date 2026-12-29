using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Faz o vulcão explodir: fere e põe fogo em todas as tropas em volta e atrasa uma torre.</summary>
public class MobSenhor : MobController
{
    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(950, 40, 3f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> perto = EmVolta(6f);
        if (perto.Count == 0) return false;
        foreach (UnidadeController u in perto)
        {
            EfeitoVisual.Tocar("fogo", u.transform.position, 15f, 32);
            Ferir(u, TipoDanoCombate.Fogo, 0.7f);
            Contaminar(u, 1f);
        }
        TorreController torre = TorreParaEnfeiticar(10f);
        if (torre != null) torre.Enfeiticar(0.5f, 4f, "grito");
        Onda(Fogo, "Erupção!", 1.8f);
        TremorDaCamera.Tremer();
        return true;
    }
}
