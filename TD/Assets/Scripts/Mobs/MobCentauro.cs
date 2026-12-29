using System.Collections;
using UnityEngine;

/// <summary>Atira flechas de longe e tem chance de soltar outra logo em seguida.</summary>
public class MobCentauro : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.3f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(95, 12, 8f);
        base.Start();
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        base.ExecutarAtaqueIA(alvo);
        if (Sorte()) StartCoroutine(OutraFlecha(alvo));
    }

    private IEnumerator OutraFlecha(UnidadeController alvo)
    {
        yield return new WaitForSeconds(0.35f);
        if (!estaVivo) yield break;
        base.ExecutarAtaqueIA(alvo);
        Combinacoes.Avisar(this, "Flecha dupla!", Dourado);
    }
}
