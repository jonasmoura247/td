using System.Collections;
using UnityEngine;

/// <summary>Chefe. Voa, arremessa a lança e mergulha em uma tropa: arranca ela do posto e a deixa tonta.</summary>
public class MobRainhaHarpia : MobAtirador
{
    private const float Alcance = 9f;

    protected override float Recarga => 7f;
    protected override float Escala => 0.7f;
    protected override float AlturaDaMao => 2.4f;

    protected override void Start()
    {
        Ser(240, 16, 8f, vaiReto: true);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Alcance);
        if (alvo == null) return false;
        StartCoroutine(Mergulhar(alvo));
        return true;
    }

    private IEnumerator Mergulhar(UnidadeController alvo)
    {
        yield return Saltar(alvo, 3f, 0.6f, 1.2f);
        if (!estaVivo || alvo == null || !alvo.EstaVivo) yield break;
        Empurrar(alvo, 4f);
        EstadoDaUnidade.De(alvo).Atordoar(1.5f);
        Combinacoes.Avisar(alvo, "Derrubada!", Gelo);
    }
}
