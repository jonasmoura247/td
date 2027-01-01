using UnityEngine;

/// <summary>Chefe. Levanta uma nuvem podre onde está a tropa: quem fica dentro bate com metade da força.</summary>
public class MobZumbiGigante : MobController
{
    private const float Alcance = 6f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(430, 24, 4.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = TropaPerto(Alcance);
        if (alvo == null) return false;
        Vector3 onde = alvo.transform.position;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            NuvemPodre.Criar(onde, OutroLado);
            Combinacoes.Avisar(this, "Nuvem podre!", Verde);
        });
        return true;
    }
}
