using UnityEngine;

/// <summary>Subchefe. Joga blocos de gelo de longe e congela uma torre, que para de atirar.</summary>
public class MobYeti : MobAtirador
{
    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(550, 26, 4f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController torre = TorreParaEnfeiticar(11f);
        if (torre == null || !torre.Enfeiticar(0f, 2.5f, "neve")) return false;
        TextoDanoFlutuante.Criar(torre.transform.position + Vector3.up * 6f, "Congelada!", Gelo, 40, 1.4f);
        return true;
    }
}
