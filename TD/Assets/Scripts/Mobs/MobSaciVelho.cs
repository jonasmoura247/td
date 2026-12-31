using System.Linq;
using UnityEngine;

/// <summary>Chefe. Depois de apanhar, troca de lugar com o inimigo mais adiantado, e cada um segue a estrada de onde caiu.</summary>
public class MobSaciVelho : MobController
{
    private const float LongeOBastante = 4f;

    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(420, 20, 8f);
        base.Start();
    }

    private UnidadeController Parceiro() => FindObjectsByType<UnidadeController>(FindObjectsSortMode.None)
        .Where(u => u != this && u.EstaVivo && u.faccao == faccao && !u.Voa && u is not MobParado && !EstadoDaUnidade.EstaVirada(u) && Vector2.Distance(u.transform.position, transform.position) >= LongeOBastante)
        .OrderBy(u => u.GetComponent<MovimentoUnidade>().CalcularDistanciaRestanteNaRota()).FirstOrDefault();

    protected override bool UsarHabilidade()
    {
        if (vidaAtual == vidaMaxima || Parceiro() == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            UnidadeController outro = Parceiro(); // de novo: o de antes pode ter caído
            if (outro == null) return;
            foreach (UnidadeController u in new[] { this, outro })
            {
                EfeitoVisual.Tocar("poeira", u.transform.position, 12f, 2)?.Pintar(Verde, 1.3f);
                if (u.TryGetComponent(out SistemaIAUnidade ia)) ia.LimparAlvo();
            }
            movimento.TrocarCom(outro.GetComponent<MovimentoUnidade>());
            Combinacoes.Avisar(this, "Trocou!", Verde);
        });
        return true;
    }
}
