using UnityEngine;

/// <summary>Chefe. Invisível: ninguém mira nele até ele saltar em uma tropa ou morder a muralha. Depois de um tempo sem atacar, some de novo.</summary>
public class MobTigreFantasma : MobController
{
    private const float Visao = 9f, Perto = 2.2f, TempoVisivel = 4f;

    protected override float Recarga => 5f;

    protected override void Start()
    {
        Ser(320, 24, 9f);
        EstadoDaUnidade.De(this).VirarFantasma(TempoVisivel);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Visao);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= Perto) return false;
        StartCoroutine(Saltar(alvo, 2.4f, 0.45f, 1.5f));
        Combinacoes.Avisar(this, "Apareceu!", Gelo);
        return true;
    }
}
