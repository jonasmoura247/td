using System.Linq;
using UnityEngine;

/// <summary>Chefe. Ferido, queima o aliado mais fraco por perto e fica com a vida dele. Sem aliados em volta, não se cura.</summary>
public class MobSumoCultista : MobAtirador
{
    private const float Raio = 8f, Ferido = 0.75f, CuraMinima = 0.15f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(340, 20, 5.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (vidaAtual > vidaMaxima * Ferido) return false;
        UnidadeController vitima = Aliados(Raio).Where(u => !u.Chefe && u is not MobParado && !EstadoDaUnidade.EstaVirada(u)).OrderBy(u => u.GetVidaAtual()).FirstOrDefault();
        if (vitima == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            if (vitima == null || !vitima.EstaVivo) return;
            int vida = vitima.GetVidaAtual();
            EfeitoVisual.Tocar("fogo", vitima.transform.position, 15f, 32);
            vitima.ReceberDanoSemProcs(vida);
            CurarVida(Mathf.Max(vida, Mathf.RoundToInt(vidaMaxima * CuraMinima)));
            Onda(Fogo, "Sacrifício!", 1.5f);
        });
        return true;
    }
}
