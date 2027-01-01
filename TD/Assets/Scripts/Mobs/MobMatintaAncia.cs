using UnityEngine;

/// <summary>Chefe. Abre o olho do azar: por um tempo, os golpes e tiros das tropas em volta podem falhar.</summary>
public class MobMatintaAncia : MobAtirador
{
    private const float Raio = 8f, Duracao = 5f, ChanceDeErrar = 0.45f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(340, 22, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Raio).Count == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Roxo, "Azar!", 2.4f);
            foreach (UnidadeController u in EmVolta(Raio)) EstadoDaUnidade.De(u).Azarar(ChanceDeErrar, Duracao);
        });
        return true;
    }
}
