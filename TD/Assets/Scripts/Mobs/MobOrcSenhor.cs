using UnityEngine;

/// <summary>Chefe. Com pouca vida fica furioso: bate mais forte, mais rápido e corre. Se alguém o curar, a fúria passa.</summary>
public class MobOrcSenhor : MobController
{
    private const float PoucaVida = 0.4f, Dura = 4f, Dano = 1.6f, Golpe = 1.5f, Pressa = 1.5f;

    protected override float Recarga => Dura;

    protected override void Start()
    {
        Ser(300, 20, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (vidaAtual > vidaMaxima * PoucaVida) return false;
        EstadoDaUnidade estado = EstadoDaUnidade.De(this);
        estado.Enfurecer(Dano, Dura, Golpe);
        estado.Acelerar(Pressa, Dura);
        Onda(new Color32(255, 80, 50, 255), "Fúria!", 1.6f);
        return true;
    }
}
