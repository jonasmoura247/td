using System.Linq;
using UnityEngine;

/// <summary>Chefe. Três cabeças: cada ataque morde até três tropas, e a mordida tem chance de pôr fogo.</summary>
public class MobCerbero : MobController
{
    private const int Cabecas = 3;
    private const float Raio = 3.4f;

    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(340, 20, 8f);
        base.Start();
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo == null || !alvo.EstaVivo) return;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            foreach (UnidadeController u in EmVolta(Raio).Where(u => u != alvo).OrderBy(u => Vector2.Distance(u.transform.position, transform.position)).Prepend(alvo).Where(u => u != null && u.EstaVivo).Take(Cabecas).ToArray())
                Ferir(u);
        });
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
