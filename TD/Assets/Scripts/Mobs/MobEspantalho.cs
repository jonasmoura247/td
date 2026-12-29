using System.Linq;
using UnityEngine;

/// <summary>Assusta as tropas em volta, que fogem por um instante.</summary>
public class MobEspantalho : MobController
{
    private const float Raio = 4.5f, Duracao = 1.6f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        vidaMaxima = 120;
        danoBase   = 9;
        movimento.velocidade = 5f;

        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController[] fugiram = Combinacoes.Vizinhos(transform.position, Raio, OutroLado).Where(u => EstadoDaUnidade.De(u).Assustar(transform.position, Duracao)).ToArray();
        if (fugiram.Length == 0) return false;
        EfeitoVisual.Tocar("onda", transform.position, 14f, -1)?.Pintar(new Color32(255, 170, 60, 255), 1.5f);
        Combinacoes.Avisar(this, "Buuu!", new Color32(255, 190, 80, 255));
        return true;
    }
}
