using UnityEngine;

/// <summary>Tem chance de deslizar no gelo e disparar na frente.</summary>
public class MobSerpente : MobController
{
    protected override float Recarga => 4f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(85, 12, 9f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (!Sorte()) return true;
        StartCoroutine(Arrancar(2f, 1.6f));
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(Gelo);
        return true;
    }
}
