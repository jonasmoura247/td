using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Voa e sopra gelo de longe: pega quem está junto do alvo. De tempos em tempos congela as tropas em volta e uma torre.</summary>
public class MobDragao : MobAtirador
{
    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(850, 30, 6f, vaiReto: true);
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        EfeitoVisual.Tocar("onda", alvo.transform.position, 18f, -1)?.Pintar(Gelo, 0.8f);
        foreach (UnidadeController u in Combinacoes.Vizinhos(alvo.transform.position, 2.5f, OutroLado))
        {
            if (u != alvo) ServicoAplicacaoDano.Aplicar(u, u.transform.position, GetDanoAtaque() / 2, PedidoDanoFlutuante.Criar(GetDanoAtaque() / 2, TipoDanoCombate.Magico), true);
            if (u.EstaVivo) EstadoDaUnidade.De(u).Desacelerar(0.6f, 2f, "gelo");
        }
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> perto = EmVolta(8f);
        TorreController torre = TorreParaEnfeiticar(11f);
        if (perto.Count == 0 && torre == null) return false;
        foreach (UnidadeController u in perto) EstadoDaUnidade.De(u).Atordoar(1.6f, "gelo");
        if (torre != null) torre.Enfeiticar(0f, 2f, "neve");
        Onda(Gelo, "Sopro gelado!", 2f);
        return true;
    }
}
