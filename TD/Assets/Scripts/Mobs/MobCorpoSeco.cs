using UnityEngine;

/// <summary>Suga a vida de quem ele acerta.</summary>
public class MobCorpoSeco : MobController
{
    protected override void Start()
    {
        Ser(140, 14, 7f);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        CurarVida(GetDanoAtaque());
        EfeitoVisual.Tocar("poeira", alvo.transform.position, 14f, 2)?.Pintar(Verde, 0.6f);
    }
}
