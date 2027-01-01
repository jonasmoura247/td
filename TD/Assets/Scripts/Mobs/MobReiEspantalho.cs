using System.Linq;
using UnityEngine;

/// <summary>Chefe. Manda corvos para até três torres: enquanto eles voam em volta, metade dos tiros erra.</summary>
public class MobReiEspantalho : MobController
{
    private const int Torres = 3;
    private const float Alcance = 11f, Duracao = 5f, ChanceDeErrar = 0.5f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(340, 22, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController[] torres = TorresParaEnfeiticar(Alcance).Where(t => !t.MiraRuim).Take(Torres).ToArray();
        if (torres.Length == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Combinacoes.Avisar(this, "Corvos!", Roxo);
            foreach (TorreController t in torres)
                if (t != null) StartCoroutine(Jogar("corvos", t.transform, 1f, 0.7f, () => t.AtrapalharMira(ChanceDeErrar, Duracao)));
        });
        return true;
    }
}
