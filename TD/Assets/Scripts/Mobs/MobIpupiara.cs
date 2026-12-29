using UnityEngine;

/// <summary>Sai de baixo do gelo e puxa uma tropa para perto dele.</summary>
public class MobIpupiara : MobController
{
    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(130, 14, 7f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(8f);
        if (alvo == null || Vector2.Distance(alvo.transform.position, transform.position) <= 2.5f) return false;
        StartCoroutine(Levar(alvo, transform.position + (alvo.transform.position - transform.position).normalized * 1.3f, 0.4f));
        EstadoDaUnidade.De(alvo).Desacelerar(0.6f, 2f, "gelo");
        Combinacoes.Avisar(alvo, "Puxada!", Gelo);
        return true;
    }
}
