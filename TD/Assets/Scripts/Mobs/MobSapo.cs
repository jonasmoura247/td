using UnityEngine;

/// <summary>Pula o rio, bate com a língua de longe e tem chance de puxar a tropa.</summary>
public class MobSapo : MobController
{
    public override bool Voa => false; // vai reto, mas pula: a espada alcança

    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(85, 10, 8f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (!Sorte()) return;
        StartCoroutine(Levar(alvo, transform.position + (alvo.transform.position - transform.position).normalized * 1.4f, 0.25f));
        Combinacoes.Avisar(this, "Puxou!", Verde);
    }
}
