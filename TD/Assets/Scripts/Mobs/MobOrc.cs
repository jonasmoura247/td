using System.Collections.Generic;
using UnityEngine;

/// <summary>Grito de guerra: os aliados em volta batem mais forte por um tempo.</summary>
public class MobOrc : MobController
{
    private const float Raio = 6f, Dano = 1.3f, Duracao = 5f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        vidaMaxima = 200;
        danoBase   = 18;
        movimento.velocidade = 5f;
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> aliados = Combinacoes.Vizinhos(transform.position, Raio, faccao);
        if (aliados.Count < 2) return false; // sozinho não grita
        foreach (UnidadeController u in aliados) EstadoDaUnidade.De(u).Enfurecer(Dano, Duracao);
        EfeitoVisual.Tocar("onda", transform.position, 14f, -1)?.Pintar(new Color32(255, 96, 70, 255), 2f);
        Combinacoes.Avisar(this, "Grito de guerra!", new Color32(255, 110, 80, 255));
        return true;
    }
}
