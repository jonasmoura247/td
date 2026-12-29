using UnityEngine;

/// <summary>Mergulha na areia e sai embaixo de uma tropa.</summary>
public class MobVerme : MobController
{
    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(260, 20, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(9f);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= 2.5f) return false;
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(Dourado, 1.4f);
        Combinacoes.Avisar(this, "Mergulhou!", Dourado);
        StartCoroutine(Saltar(alvo, 0f, 0.9f, 1.8f, some: true));
        return true;
    }
}
