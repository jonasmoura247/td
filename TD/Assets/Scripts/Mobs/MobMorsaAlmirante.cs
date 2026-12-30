using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Ergue uma barreira de gelo: por um tempo, nenhum tiro pega nele nem em quem está perto. Golpe de perto passa.</summary>
public class MobMorsaAlmirante : MobController
{
    private const float Raio = 4.5f, Duracao = 4f;

    protected override float Recarga => 10f;

    protected override void Start()
    {
        Ser(480, 22, 4.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (vidaAtual == vidaMaxima) return false; // só depois do primeiro tiro
        List<UnidadeController> protegidos = Aliados(Raio);
        protegidos.Add(this);
        foreach (UnidadeController u in protegidos) EstadoDaUnidade.De(u).Proteger(Duracao);
        Onda(Gelo, "Barreira!", 1.6f);
        return true;
    }
}
