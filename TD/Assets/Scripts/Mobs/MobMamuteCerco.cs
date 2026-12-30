using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Não para por tropa nenhuma: passa por cima e vai direto à muralha, onde bate em dobro.</summary>
public class MobMamuteCerco : MobController
{
    protected override float Recarga => 1.5f;

    protected override void Start()
    {
        Ser(780, 32, 3.5f);
        if (TryGetComponent(out SistemaIAUnidade ia)) ia.enabled = false;
        rb.excludeLayers |= LayerMask.GetMask("Jogador");
        base.Start();
    }

    public override int DanoNoCastelo() => base.DanoNoCastelo() * 2;

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> embaixo = EmVolta(2.6f);
        if (embaixo.Count == 0) return false;
        foreach (UnidadeController u in embaixo)
        {
            Ferir(u, vezes: 0.5f);
            if (u.EstaVivo) Empurrar(u, 2f);
        }
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2);
        Combinacoes.Avisar(this, "Sai da frente!", Cinza);
        TremorDaCamera.Tremer();
        return true;
    }
}
