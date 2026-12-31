using UnityEngine;

/// <summary>Chefe. Enfeitiça uma tropa, que luta do lado dele por um tempo. Se ele cai, o feitiço acaba.</summary>
public class MobCurupiraAnciao : MobController
{
    private const float Raio = 7f, Duracao = 6f;

    protected override float Recarga => 10f;

    protected override void Start()
    {
        Ser(600, 24, 5.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = TropaPerto(Raio);
        if (alvo == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            if (alvo == null || !alvo.EstaVivo || alvo.faccao == faccao) return;
            EstadoDaUnidade.De(alvo).Virar(this, Duracao);
            Combinacoes.Avisar(alvo, "Enfeitiçada!", Verde);
        });
        return true;
    }
}
