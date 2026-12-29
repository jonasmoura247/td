using UnityEngine;

/// <summary>Voa. Quando alguém morre por perto, come e se cura.</summary>
public class MobAbutre : MobController
{
    protected override void Start()
    {
        Ser(55, 9, 11f, vaiReto: true);
        base.Start();
    }

    private void OnEnable() => OnUnidadeMorreu += Comer;
    private void OnDisable() => OnUnidadeMorreu -= Comer;

    private void Comer(UnidadeController morto)
    {
        if (!estaVivo || morto == this || Vector2.Distance(morto.transform.position, transform.position) > 9f) return;
        CurarVida(vidaMaxima / 3);
        EstadoDaUnidade.De(this).Enfurecer(1.3f, 4f);
        Combinacoes.Avisar(this, "Carniça!", Dourado);
    }
}
