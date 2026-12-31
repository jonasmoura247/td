using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Dá a quem está perto dela um escudo que aguenta parte da vida, contra qualquer golpe. Ela mesma não ganha.</summary>
public class MobRainhaAmazona : MobController
{
    private const float Raio = 6f, Parte = 0.4f, Duracao = 6f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(460, 24, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> irmas = Aliados(Raio);
        irmas.RemoveAll(u => u is MobParado);
        if (irmas.Count == 0) return false;
        NotificarAtaque();
        foreach (UnidadeController u in irmas) EstadoDaUnidade.De(u).Escudar(Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * Parte)), Duracao);
        Onda(Dourado, "Escudos!", 1.8f);
        return true;
    }
}
