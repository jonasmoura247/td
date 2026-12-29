using UnityEngine;

/// <summary>Ataca de longe e puxa o ouro do jogador. Devolve tudo quando cai.</summary>
public class MobMaeDoOuro : MobAtirador
{
    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(130, 14, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (!Roubar(8)) return false;
        EfeitoVisual.Tocar("onda", transform.position, 14f, -1)?.Pintar(Dourado);
        return true;
    }
}
