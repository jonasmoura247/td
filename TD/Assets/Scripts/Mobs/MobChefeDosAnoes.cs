using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe de raça. Atira de longe e monta canhões na estrada, que ficam atirando até alguém quebrar.</summary>
public class MobChefeDosAnoes : MobAtirador
{
    private const int Limite = 2;

    private readonly List<UnidadeController> _canhoes = new();

    protected override float Recarga => 10f;

    protected override void Start()
    {
        Ser(380, 20, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        _canhoes.RemoveAll(c => c == null || !c.EstaVivo);
        if (_canhoes.Count >= Limite || Ondas == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Vector3 onde = movimento.NaEstrada();
            _canhoes.Add(Chamar(onde, 1f));
            EfeitoVisual.Tocar("poeira", onde, 12f, 20);
            Combinacoes.Avisar(this, "Canhão!", Dourado);
        });
        return true;
    }
}
