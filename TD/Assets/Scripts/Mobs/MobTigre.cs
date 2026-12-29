using UnityEngine;

/// <summary>Ao ver uma tropa de longe, tem chance de saltar em cima dela e cair batendo dobrado.</summary>
public class MobTigre : MobController
{
    private const float Visao = 9f, Perto = 2.2f, TempoNoAr = 0.45f, Altura = 2.4f;

    protected override void Awake()
    {
        chance = 0.5f;
        base.Awake();
    }

    protected override void Start()
    {
        vidaMaxima = 80;
        danoBase   = 14;
        movimento.velocidade = 11f;
        base.Start();
    }

    protected override float Recarga => 2f;

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Visao);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= Perto) return false;
        if (Sorte()) StartCoroutine(Saltar(alvo, Altura, TempoNoAr, 2f));
        return true; // sem sorte, vai andando e tenta de novo depois da recarga
    }
}
