using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Enquanto vive, chama ratos de dois em dois, até um limite de ratos de pé.</summary>
public class MobReiRato : MobController
{
    private const int Limite = 6;

    private readonly List<UnidadeController> _ratos = new();

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(160, 10, 7f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        _ratos.RemoveAll(r => r == null || !r.EstaVivo);
        if (_ratos.Count >= Limite || Ondas == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            foreach (float lado in new[] { -1.3f, 1.3f }) _ratos.Add(Chamar(transform.position + Vector3.right * lado, 0.7f));
            Onda(Dourado, "Venham, ratos!", 1.4f);
        });
        return true;
    }
}
