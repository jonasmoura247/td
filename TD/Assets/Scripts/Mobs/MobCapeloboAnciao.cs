using UnityEngine;

/// <summary>Chefe. A cada tropa que cai por perto, se cura e fica mais forte e maior, até um limite.</summary>
public class MobCapeloboAnciao : MobController
{
    private const int Maximo = 8;
    private const float Raio = 12f;

    public int Almas { get; private set; }

    protected override void Start()
    {
        Ser(560, 24, 5f);
        base.Start();
    }

    private void OnEnable() => OnUnidadeMorreu += Crescer;
    private void OnDisable() => OnUnidadeMorreu -= Crescer;

    private void Crescer(UnidadeController morto)
    {
        if (!estaVivo || morto.faccao == faccao || Vector2.Distance(morto.transform.position, transform.position) > Raio) return;
        CurarVida(vidaMaxima / 10);
        if (Almas >= Maximo) return;
        Almas++;
        bonusDanoFixo += Mathf.RoundToInt(danoBase * 0.15f);
        transform.localScale *= 1.03f;
        EfeitoVisual.Tocar("furia", transform.position, 4f, 40, 1f, 0f, transform);
        Combinacoes.Avisar(this, "Mais forte!", Roxo);
    }
}
