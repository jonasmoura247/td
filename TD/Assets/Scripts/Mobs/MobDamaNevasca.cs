using System.Linq;
using UnityEngine;

/// <summary>Chefe. Ataca de longe e solta uma nevasca que faz as torres enxergarem menos.</summary>
public class MobDamaNevasca : MobAtirador
{
    private const float Raio = 12f, Sobra = 0.55f, Duracao = 5f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(340, 20, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController[] torres = FindObjectsByType<TorreController>(FindObjectsSortMode.None)
            .Where(t => t.EstaViva && Vector2.Distance(t.transform.position, transform.position) <= Raio).ToArray();
        if (torres.Length == 0) return false;
        foreach (TorreController t in torres) t.EncurtarAlcance(Sobra, Duracao);
        Onda(Gelo, "Nevasca cega!", 2.4f);
        return true;
    }
}
