using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Voa por cima da estrada, atira ferrões e deixa ninhos, de onde saem vespas até alguém quebrar.</summary>
public class MobRainhaVespa : MobAtirador
{
    private const int Limite = 3;

    private readonly List<UnidadeController> _ninhos = new();

    protected override float Recarga => 7f;

    protected override void Awake()
    {
        chance = 0.35f; // de envenenar
        base.Awake();
    }

    protected override void Start()
    {
        Ser(220, 14, 7f);
        movimento.Voar();
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo);
    }

    protected override bool UsarHabilidade()
    {
        _ninhos.RemoveAll(n => n == null || !n.EstaVivo);
        if (_ninhos.Count >= Limite || Ondas == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            _ninhos.Add(Chamar(movimento.NaEstrada(), 1f));
            Combinacoes.Avisar(this, "Ninho!", Dourado);
        });
        return true;
    }
}
