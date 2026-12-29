using UnityEngine;

/// <summary>Joga fogo de longe e cura os aliados em volta.</summary>
public class MobCultista : MobAtirador
{
    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(80, 12, 7f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        bool curou = false;
        foreach (UnidadeController u in Aliados(6f))
        {
            if (u.GetVidaAtual() >= u.vidaMaxima) continue;
            u.CurarVida(Mathf.Max(1, u.vidaMaxima / 6));
            curou = true;
        }
        if (curou) Onda(Fogo, "Ritual!", 1.4f);
        return curou;
    }
}
