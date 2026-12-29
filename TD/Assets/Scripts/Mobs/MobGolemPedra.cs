using UnityEngine;

/// <summary>Ao cair, vira dois golens menores.</summary>
public class MobGolemPedra : MobController
{
    private const float ForcaDoMenor = 0.3f, TamanhoDoMenor = 0.6f;

    protected override void Start()
    {
        vidaMaxima = 500;
        danoBase   = 30;
        movimento.velocidade = 3f;

        base.Start();
    }

    protected override void Morrer()
    {
        if (!estaVivo) return;
        base.Morrer();
        WaveManager ondas = FindFirstObjectByType<WaveManager>();
        if (Reforco || ondas == null || Prefab == null) return;
        EfeitoVisual.Tocar("poeira", transform.position, 10f, 4)?.Pintar(new Color32(190, 180, 170, 255), 2f);
        foreach (float lado in new[] { -0.9f, 0.9f }) ondas.Reforcar(this, transform.position + Vector3.right * lado, ForcaDoMenor, TamanhoDoMenor);
        Combinacoes.Avisar(this, "Partiu em dois!", new Color32(220, 214, 204, 255));
    }
}
