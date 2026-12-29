using UnityEngine;

/// <summary>Voa na vassoura e joga poções de longe, com chance de espirrar veneno em volta.</summary>
public class MobBruxa : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(110, 14, 9f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (!Sorte()) return;
        EfeitoVisual.Tocar("poeira", alvo.transform.position, 12f, 2)?.Pintar(Verde);
        foreach (UnidadeController u in Combinacoes.Vizinhos(alvo.transform.position, 2f, OutroLado)) Contaminar(u);
        Combinacoes.Avisar(alvo, "Poção!", Verde);
    }
}
