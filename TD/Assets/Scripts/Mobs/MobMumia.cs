using UnityEngine;

/// <summary>Quando cai, tem chance de se levantar de novo. Queimando, não levanta.</summary>
public class MobMumia : MobController
{
    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(120, 13, 5f);
        base.Start();
    }

    protected override void Morrer()
    {
        if (!estaVivo) return;
        if (Queima(this) || !Sorte())
        {
            base.Morrer();
            return;
        }
        vidaAtual = vidaMaxima / 2;
        if (TryGetComponent(out ClaraoDeDano clarao)) clarao.enabled = true;
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(Dourado);
        Combinacoes.Avisar(this, "Levantou!", Dourado);
    }
}
