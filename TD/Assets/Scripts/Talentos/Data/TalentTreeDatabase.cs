using UnityEngine;

[CreateAssetMenu(fileName = "TalentTreeDatabase", menuName = "TD/Talentos/Talent Tree Database")]
public class TalentTreeDatabase : ScriptableObject
{
    public int niveisPorNivelGanho = 2;
    public int pontosPorGanho = 1;
    public TalentRaceBundle[] arvoresPorRaca = new TalentRaceBundle[0];

    public TalentNodeEntry[] ObterNos(TipoRaca raca)
    {
        if (arvoresPorRaca == null)
            return null;
        for (int i = 0; i < arvoresPorRaca.Length; i++)
        {
            if (arvoresPorRaca[i] != null && arvoresPorRaca[i].raca == raca)
                return arvoresPorRaca[i].nos;
        }
        return null;
    }

    public TalentNodeEntry[] ObterPoderes(TipoRaca raca) => System.Array.Find(arvoresPorRaca, a => a != null && a.raca == raca)?.poderes ?? System.Array.Empty<TalentNodeEntry>();

    public TalentNodeEntry ObterNo(TipoRaca raca, string noId)
    {
        if (string.IsNullOrEmpty(noId))
            return null;
        var nos = ObterNos(raca);
        if (nos == null)
            return null;
        for (int i = 0; i < nos.Length; i++)
        {
            if (nos[i] != null && nos[i].id == noId)
                return nos[i];
        }
        return null;
    }

    /// <summary>Tira do save o que saiu da árvore ou perdeu a anterior do caminho; os pontos voltam.</summary>
    private void EsquecerSemBase(DadosSlotSave dados)
    {
        if (ObterNos(dados.raca) == null) return;
        var tem = dados.talentos.nosDesbloqueados;
        while (tem.RemoveAll(id => ObterNo(dados.raca, id) is not { } no || !string.IsNullOrEmpty(no.anteriorId) && !tem.Contains(no.anteriorId)) > 0) { }
    }

    public void RecalcularPontosDisponiveis(DadosSlotSave dados)
    {
        if (dados == null)
            return;
        dados.NormalizarTalentos();
        int exp = dados.ObterExpPermanenteRaca(dados.raca);
        int nivel = NivelRacaCalculadora.CalcularNivelPorExpTotal(exp);
        int intervalo = Mathf.Max(1, niveisPorNivelGanho);
        int pontosTotais = (nivel / intervalo) * Mathf.Max(0, pontosPorGanho);
        EsquecerSemBase(dados);
        int gastos = 0;
        var nos = ObterNos(dados.raca);
        if (nos != null && dados.talentos.nosDesbloqueados != null)
        {
            for (int i = 0; i < dados.talentos.nosDesbloqueados.Count; i++)
            {
                var no = ObterNo(dados.raca, dados.talentos.nosDesbloqueados[i]);
                if (no != null)
                    gastos += no.custoPontos;
            }
        }
        dados.talentos.pontosDisponiveis = Mathf.Max(0, pontosTotais - gastos);
    }
}
