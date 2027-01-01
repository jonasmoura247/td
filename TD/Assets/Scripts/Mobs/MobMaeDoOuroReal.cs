using UnityEngine;

/// <summary>Chefe. Transforma uma tropa em estátua de ouro por um tempo. Ataca de longe.</summary>
public class MobMaeDoOuroReal : MobAtirador
{
    private const float Raio = 8f, DeOuro = 4.5f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(460, 26, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = TropaPerto(Raio);
        if (alvo == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            if (alvo != null && Petrificar(alvo, DeOuro, Dourado, "Virou ouro!")) EfeitoVisual.Tocar("onda", alvo.transform.position, 14f, -1)?.Pintar(Dourado);
        });
        return true;
    }
}
