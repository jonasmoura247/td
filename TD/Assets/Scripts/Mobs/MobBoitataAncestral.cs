using System.Linq;
using UnityEngine;

/// <summary>Chefe. Um clarão dos olhos cega todas as torres em volta: param de atirar por um tempo. Cospe fogo de longe.</summary>
public class MobBoitataAncestral : MobAtirador
{
    private const float Raio = 10f, Cegas = 3f;

    protected override float Recarga => 9f;

    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(660, 28, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (!TorresParaEnfeiticar(Raio).Any()) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            foreach (TorreController t in TorresParaEnfeiticar(Raio).ToArray()) t.Enfeiticar(0f, Cegas, "tonto");
            Onda(Dourado, "Clarão!", 3f);
        });
        return true;
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }
}
