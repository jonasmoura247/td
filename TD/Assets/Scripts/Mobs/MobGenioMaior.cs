using System.Linq;
using UnityEngine;

/// <summary>Chefe. A cada vez sorteia um poder, nunca o mesmo duas vezes seguidas: fogo, gelo, raio ou vida.</summary>
public class MobGenioMaior : MobAtirador
{
    public enum Poder { Fogo, Gelo, Raio, Vida }

    private const float Raio = 8f, Cura = 0.15f;
    private const int Alvos = 3;

    public Poder? Ultimo { get; private set; }

    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(440, 26, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Raio).Count == 0) return false;
        int sorte = Random.Range(0, Ultimo == null ? 4 : 3);
        if (Ultimo != null && sorte >= (int)Ultimo) sorte++;
        Ultimo = (Poder)sorte;
        NotificarAtaque();
        NoMomentoDoGolpe(() => Usar((Poder)sorte));
        return true;
    }

    public void Usar(Poder poder)
    {
        UnidadeController[] tropas = EmVolta(Raio).OrderBy(u => Vector2.Distance(u.transform.position, transform.position)).ToArray();
        switch (poder)
        {
            case Poder.Fogo:
                Onda(Fogo, "Fogo!", 2.2f);
                foreach (UnidadeController u in tropas) Contaminar(u, 1f);
                break;
            case Poder.Gelo:
                Onda(Gelo, "Gelo!", 2.2f);
                foreach (UnidadeController u in tropas.Take(Alvos)) ElementosDaUnidade.De(u).Congelar();
                break;
            case Poder.Raio:
                Onda(Dourado, "Raio!", 2.2f);
                foreach (UnidadeController u in tropas.Reverse().Take(Alvos)) // procura quem está lá atrás
                {
                    Combinacoes.Ligar(transform.position, u.transform.position);
                    Ferir(u, TipoDanoCombate.Magico, 1.5f);
                }
                break;
            case Poder.Vida:
                Onda(Verde, "Vida!", 2.2f);
                foreach (UnidadeController u in Aliados(Raio).Append(this)) u.CurarVida(Mathf.CeilToInt(u.vidaMaxima * Cura));
                break;
        }
    }
}
