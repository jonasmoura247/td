using UnityEngine;

/// <summary>Sopra sono de longe: uma torre dorme e a tropa atingida tem chance de dormir.</summary>
public class MobCuca : MobAtirador
{
    protected override float Recarga => 8f;

    protected override void Awake()
    {
        chance = 0.3f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(210, 17, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController torre = TorreParaEnfeiticar(10f);
        if (torre == null || !torre.Enfeiticar(0f, 3f, "sono")) return false;
        TextoDanoFlutuante.Criar(torre.transform.position + Vector3.up * 6f, "Dormiu!", Roxo, 40, 1.4f);
        return true;
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte() && EstadoDaUnidade.De(alvo).Atordoar(2f, "sono")) Combinacoes.Avisar(alvo, "Dormiu!", Roxo);
    }
}
