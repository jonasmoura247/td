using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Põe ovos na estrada: quem não for quebrado a tempo vira formigas.</summary>
public class MobFormigaRainha : MobController
{
    private const int Limite = 4;

    private readonly List<UnidadeController> _ovos = new();

    protected override float Recarga => 5f;

    protected override void Start()
    {
        Ser(190, 9, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        _ovos.RemoveAll(o => o == null || !o.EstaVivo);
        if (_ovos.Count >= Limite || Ondas == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            _ovos.Add(Chamar(movimento.NaEstrada(), 1f));
            Combinacoes.Avisar(this, "Ovo!", Dourado);
        });
        return true;
    }
}
