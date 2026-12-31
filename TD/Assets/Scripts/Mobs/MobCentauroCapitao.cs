using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Atira flechas e marca uma tropa: ela leva mais dano, e todos os inimigos por perto largam o que fazem e vão nela.</summary>
public class MobCentauroCapitao : MobAtirador
{
    private const float Visao = 11f, Voz = 12f, Duracao = 5f;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(540, 22, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Visao);
        if (alvo == null) return false;
        EstadoDaUnidade.De(alvo).Marcar(Duracao);
        List<UnidadeController> tropa = Aliados(Voz);
        tropa.Add(this);
        foreach (UnidadeController u in tropa)
            if (u.TryGetComponent(out SistemaIAUnidade ia)) ia.Mandar(alvo);
        ExecutarAtaqueIA(alvo);
        Combinacoes.Avisar(this, "Todos nele!", Dourado);
        return true;
    }
}
