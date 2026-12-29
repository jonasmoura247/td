using System.Collections.Generic;
using UnityEngine;

/// <summary>Ataca de longe e solta uma nevasca que deixa as tropas lentas.</summary>
public class MobEspirito : MobAtirador
{
    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(75, 11, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> perto = EmVolta(7f);
        if (perto.Count == 0) return false;
        foreach (UnidadeController u in perto) EstadoDaUnidade.De(u).Desacelerar(0.6f, 3f, "gelo");
        Onda(Gelo, "Nevasca!", 1.6f);
        return true;
    }
}
