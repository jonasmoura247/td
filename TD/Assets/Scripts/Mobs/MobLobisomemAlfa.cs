using System.Collections;
using UnityEngine;

/// <summary>Chefe. Com tropa por perto, uiva e vira fera por um tempo: maior, corre e bate mais rápido. Depois volta ao normal, e pode virar de novo.</summary>
public class MobLobisomemAlfa : MobController
{
    private const float Raio = 9f, Duracao = 6f, Tamanho = 1.25f, Passo = 1.7f, Forca = 1.2f, Golpe = 1.7f;
    private static readonly Color Lua = new Color32(255, 90, 70, 255);

    public bool Fera { get; private set; }

    protected override float Recarga => 13f;

    protected override void Start()
    {
        Ser(460, 26, 6.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Raio).Count == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() => StartCoroutine(VirarFera()));
        return true;
    }

    private IEnumerator VirarFera()
    {
        Fera = true;
        transform.localScale *= Tamanho;
        EstadoDaUnidade.De(this).Enfurecer(Forca, Duracao, Golpe);
        Onda(Lua, "Virou fera!", 1.8f);
        yield return Arrancar(Passo, Duracao);
        transform.localScale /= Tamanho;
        Fera = false;
    }
}
