using UnityEngine;

/// <summary>Quase nada segura nele: só a magia acerta em cheio. Tem chance de atravessar a defesa.</summary>
public class MobFantasma : MobController
{
    protected override float Recarga => 6f;

    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(70, 11, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(5f).Count == 0) return false;
        if (!Sorte()) return true;
        StartCoroutine(Passar(1.5f, 1.8f));
        Combinacoes.Avisar(this, "Atravessou!", Gelo);
        return true;
    }
}
