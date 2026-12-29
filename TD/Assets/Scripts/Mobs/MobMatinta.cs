using UnityEngine;

/// <summary>Tem chance de virar pássaro e passar voando pela defesa.</summary>
public class MobMatinta : MobController
{
    protected override float Recarga => 6f;

    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(100, 13, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(6f).Count == 0) return false;
        if (!Sorte()) return true;
        StartCoroutine(Passar(2f, 2f));
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(new Color32(90, 80, 110, 255), 1.3f);
        Combinacoes.Avisar(this, "Virou pássaro!", Roxo);
        return true;
    }
}
