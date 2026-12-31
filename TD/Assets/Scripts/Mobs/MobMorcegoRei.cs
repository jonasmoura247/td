using System.Linq;
using UnityEngine;

/// <summary>Chefe. Voa por cima da estrada e suga a vida de três tropas de uma vez. Toda mordida o cura.</summary>
public class MobMorcegoRei : MobController
{
    private const float Raio = 5.5f;
    private static readonly Color Sangue = new Color32(240, 60, 70, 255);

    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(240, 15, 8f);
        movimento.Voar();
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Raio).Count == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            foreach (UnidadeController u in EmVolta(Raio).OrderBy(u => Vector2.Distance(u.transform.position, transform.position)).Take(3))
            {
                EfeitoVisual.Tocar("jorra_sangue", u.transform.position + Vector3.up, 15f, 32);
                Ferir(u);
            }
            Onda(Sangue, "Sugou!", 1.5f);
        });
        return true;
    }

    protected override void AoAcertar(UnidadeController alvo) => CurarVida(GetDanoAtaque());
    protected override void AoMatar(UnidadeController alvo) => CurarVida(GetDanoAtaque());
}
