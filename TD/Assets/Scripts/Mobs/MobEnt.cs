using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Se cura aos poucos e, de tempos em tempos, prende com raízes todas as tropas em volta.</summary>
public class MobEnt : MobController
{
    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(900, 38, 3f);
        gameObject.AddComponent<RegeneracaoVida>().vidaPorSegundo = 8f;
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> presas = EmVolta(5f);
        if (presas.Count == 0) return false;
        foreach (UnidadeController u in presas)
        {
            EstadoDaUnidade.De(u).Atordoar(2f, "raiz");
            Ferir(u, vezes: 0.4f);
        }
        Onda(Verde, "Raízes!", 1.6f);
        TremorDaCamera.Tremer();
        return true;
    }
}
