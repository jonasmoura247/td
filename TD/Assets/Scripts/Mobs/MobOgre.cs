using System.Linq;
using UnityEngine;

/// <summary>De tempos em tempos o golpe bate no chão e atordoa as tropas em volta.</summary>
public class MobOgre : MobController
{
    private const float Raio = 3.6f, Duracao = 1.5f, Espera = 5f;

    private float _proximaPancada;

    protected override void Start()
    {
        vidaMaxima = 350;
        danoBase   = 22;
        movimento.velocidade = 4f;

        base.Start();
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        base.ExecutarAtaqueIA(alvo);
        if (Time.time < _proximaPancada) return;
        _proximaPancada = Time.time + Espera;
        NoMomentoDoGolpe(() =>
        {
            EfeitoVisual.Tocar("onda", transform.position, 16f, -1)?.Pintar(new Color32(232, 200, 150, 255), 1.2f);
            EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(new Color32(214, 186, 146, 255), 1.5f);
            TremorDaCamera.Tremer();
            if (Combinacoes.Vizinhos(transform.position, Raio, OutroLado).Count(u => EstadoDaUnidade.De(u).Atordoar(Duracao)) > 0)
                Combinacoes.Avisar(this, "Atordoou!", new Color32(255, 214, 90, 255));
        });
    }
}
