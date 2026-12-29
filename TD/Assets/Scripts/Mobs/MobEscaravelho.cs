using UnityEngine;

/// <summary>Quando cai, tem chance de soltar dois filhotes.</summary>
public class MobEscaravelho : MobController
{
    protected override void Awake()
    {
        chance = 0.35f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(50, 8, 11f);
        base.Start();
    }

    protected override void Morrer()
    {
        if (!estaVivo) return;
        base.Morrer();
        WaveManager ondas = Ondas;
        if (Reforco || ondas == null || Prefab == null || !Sorte()) return;
        foreach (float lado in new[] { -0.6f, 0.6f }) ondas.Reforcar(this, transform.position + Vector3.right * lado, 0.4f, 0.65f);
        Combinacoes.Avisar(this, "Filhotes!", Dourado);
    }
}
