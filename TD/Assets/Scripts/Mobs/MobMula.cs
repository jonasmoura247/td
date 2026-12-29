using System.Collections.Generic;
using UnityEngine;

/// <summary>Dispara de tempos em tempos e põe fogo em quem está perto.</summary>
public class MobMula : MobController
{
    protected override float Recarga => 3f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(170, 16, 10f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> perto = EmVolta(2.8f);
        if (perto.Count == 0) return false;
        foreach (UnidadeController u in perto) Contaminar(u);
        if (!Sorte()) return true;
        StartCoroutine(Arrancar(1.8f, 1.5f));
        Combinacoes.Avisar(this, "Disparou!", Fogo);
        return true;
    }
}
