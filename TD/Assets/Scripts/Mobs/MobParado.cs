using UnityEngine;

/// <summary>Coisa que um chefe larga na estrada: não anda, não luta, não barra os inimigos e dá para quebrar. A onda espera por ela.</summary>
public abstract class MobParado : MobController
{
    protected override void Start()
    {
        rb.constraints = RigidbodyConstraints2D.FreezeAll;
        rb.excludeLayers = LayerMask.GetMask("Inimigo");
        base.Start();
        movimento.PararMovimento();
    }

    /// <summary>Acabou sozinho: some deixando a casca aberta, sem contar como derrubado.</summary>
    protected void Abrir()
    {
        if (TryGetComponent(out AnimadorCriatura animador)) animador.OnMorte(this);
        Destroy(gameObject);
    }
}
