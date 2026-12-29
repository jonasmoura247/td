using UnityEngine;

/// <summary>Tem chance de virar redemoinho: passa pela defesa e reaparece mais à frente.</summary>
public class MobSaci : MobController
{
    protected override float Recarga => 5f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(70, 11, 10f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(6f).Count == 0) return false;
        if (!Sorte()) return true;
        StartCoroutine(Passar(2.4f, 1.3f));
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(Verde, 1.3f);
        Combinacoes.Avisar(this, "Redemoinho!", Verde);
        return true;
    }
}
