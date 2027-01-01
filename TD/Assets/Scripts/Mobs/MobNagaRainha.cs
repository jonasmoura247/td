using System.Linq;
using UnityEngine;

/// <summary>Chefe. O olhar dela vira pedra quem estiver olhando de volta. Quem está de costas ou lutando com outro escapa.</summary>
public class MobNagaRainha : MobAtirador
{
    private const float Raio = 7.5f, DePedra = 3f, Olhando = 0.6f;
    private static readonly Color Pedra = new Color32(206, 210, 216, 255);

    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(360, 24, 5.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (!EmVolta(Raio).Any(OlhaParaMim)) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Pedra, "Olhar de pedra!", 2.2f);
            foreach (UnidadeController u in EmVolta(Raio).Where(OlhaParaMim).ToArray()) Petrificar(u, DePedra, Pedra, "Virou pedra!");
        });
        return true;
    }

    private bool OlhaParaMim(UnidadeController u) => u.TryGetComponent(out AnimadorCriatura a) && a.NaFrente(transform.position) > Olhando;
}
