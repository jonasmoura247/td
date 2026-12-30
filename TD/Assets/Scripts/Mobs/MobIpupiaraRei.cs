using System.Linq;
using UnityEngine;

/// <summary>Chefe. Puxa várias tropas de uma vez para perto dele e as deixa lentas.</summary>
public class MobIpupiaraRei : MobController
{
    private const int Maximo = 5;

    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(560, 24, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController[] longe = EmVolta(9f).Where(u => Vector2.Distance(u.transform.position, transform.position) > 2.5f).Take(Maximo).ToArray();
        if (longe.Length == 0) return false;
        foreach (UnidadeController u in longe)
        {
            StartCoroutine(Levar(u, transform.position + (u.transform.position - transform.position).normalized * 1.8f, 0.5f));
            EstadoDaUnidade.De(u).Desacelerar(0.6f, 3f, "gelo");
        }
        Onda(Gelo, "Maré!", 2.2f);
        return true;
    }
}
