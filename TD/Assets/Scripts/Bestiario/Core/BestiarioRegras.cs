using System.Collections.Generic;
using UnityEngine;

public static class BestiarioRegras
{
    public const int OuroRemocaoRunaPorNivelJogador = 100;

    public static void RegistrarMorte(string criaturaId, BestiarioDatabase database, DadosSlotSave dados)
    {
        database = BestiarioCatalogoUtil.CarregarOuNull(database);
        if (database == null || dados == null || string.IsNullOrEmpty(criaturaId))
            return;
        if (database.ObterCriatura(criaturaId) == null)
            return;

        dados.NormalizarBestiario();
        var prog = ObterOuCriarProgresso(dados.bestiario, criaturaId);
        prog.mortes = Mathf.Max(0, prog.mortes + 1);
    }

    public static BestiarioCriaturaProgresso ObterOuCriarProgresso(DadosBestiario b, string criaturaId)
    {
        if (b.progressoPorCriatura == null)
            b.progressoPorCriatura = new List<BestiarioCriaturaProgresso>();
        for (int i = 0; i < b.progressoPorCriatura.Count; i++)
        {
            if (b.progressoPorCriatura[i] != null && b.progressoPorCriatura[i].criaturaId == criaturaId)
                return b.progressoPorCriatura[i];
        }
        var novo = new BestiarioCriaturaProgresso { criaturaId = criaturaId, mortes = 0 };
        b.progressoPorCriatura.Add(novo);
        return novo;
    }

    public static int ObterMortes(DadosSlotSave dados, string criaturaId)
    {
        if (dados == null || string.IsNullOrEmpty(criaturaId))
            return 0;
        dados.NormalizarBestiario();
        for (int i = 0; i < dados.bestiario.progressoPorCriatura.Count; i++)
        {
            var p = dados.bestiario.progressoPorCriatura[i];
            if (p != null && p.criaturaId == criaturaId)
                return p.mortes;
        }
        return 0;
    }

    public static int ObterEstagiosCompletos(BestiarioCriaturaDef def, int mortes)
    {
        if (def?.marcosMortes == null || def.marcosMortes.Length == 0)
            return 0;
        int c = 0;
        for (int i = 0; i < def.marcosMortes.Length; i++)
        {
            if (mortes >= def.marcosMortes[i])
                c++;
            else
                break;
        }
        return c;
    }

    /// <summary>Runas que estão nesta criatura.</summary>
    public static List<string> RunasNaCriatura(DadosBestiario b, string criaturaId)
    {
        var lista = new List<string>();
        if (b?.runasEquipadas != null)
            foreach (BestiarioRunaEquipada e in b.runasEquipadas)
                if (e != null && e.criaturaId == criaturaId) lista.Add(e.runaId);
        return lista;
    }

    /// <summary>Quantas runas cabem na criatura: uma por marco de mortes.</summary>
    public static int Espacos(BestiarioCriaturaDef criatura, DadosSlotSave dados) =>
        BestiarioModoTeste.Ativo ? criatura.QuantidadeEstagios : ObterEstagiosCompletos(criatura, ObterMortes(dados, criatura.id));

    public static int CalcularCustoOuroRemocaoRuna(DadosSlotSave dados)
    {
        if (dados == null)
            return 0;
        int nv = dados.ObterNivelRaca(dados.raca);
        return Mathf.Max(0, OuroRemocaoRunaPorNivelJogador * nv);
    }

    public static bool PodeEquiparRuna(
        string criaturaId,
        string runaId,
        BestiarioDatabase database,
        DadosSlotSave dados,
        out string motivoFalha)
    {
        motivoFalha = "";
        database = BestiarioCatalogoUtil.CarregarOuNull(database);
        if (database == null || dados == null)
        {
            motivoFalha = "Dados invalidos.";
            return false;
        }
        dados.NormalizarBestiario();
        var runa = database.ObterRuna(runaId);
        var criatura = database.ObterCriatura(criaturaId);
        if (runa == null || criatura == null)
        {
            motivoFalha = "Runa ou criatura desconhecida.";
            return false;
        }
        List<string> postas = RunasNaCriatura(dados.bestiario, criaturaId);
        if (postas.Contains(runaId))
        {
            motivoFalha = "Esta runa já está aqui.";
            return false;
        }
        if (postas.Count >= Espacos(criatura, dados))
        {
            motivoFalha = "Não há espaço livre nesta criatura.";
            return false;
        }
        if (!BestiarioModoTeste.Ativo && !dados.bestiario.runasGuardadas.Contains(runaId))
        {
            motivoFalha = "Você não tem esta runa guardada.";
            return false;
        }
        return true;
    }

    public static bool TentarEquiparRuna(string criaturaId, string runaId, BestiarioDatabase database, DadosSlotSave dados)
    {
        if (!PodeEquiparRuna(criaturaId, runaId, database, dados, out _))
            return false;

        dados.bestiario.runasGuardadas.Remove(runaId);
        dados.bestiario.runasEquipadas.Add(new BestiarioRunaEquipada { runaId = runaId, criaturaId = criaturaId });
        return true;
    }

    public static bool PodeRemoverRunaComOuro(
        string criaturaId,
        string runaId,
        BestiarioDatabase database,
        DadosSlotSave dados,
        out string motivoFalha)
    {
        motivoFalha = "";
        database = BestiarioCatalogoUtil.CarregarOuNull(database);
        if (database == null || dados == null || string.IsNullOrEmpty(runaId))
        {
            motivoFalha = "Dados invalidos.";
            return false;
        }
        dados.NormalizarBestiario();
        if (database.ObterRuna(runaId) == null)
        {
            motivoFalha = "Runa desconhecida.";
            return false;
        }
        if (!RunasNaCriatura(dados.bestiario, criaturaId).Contains(runaId))
        {
            motivoFalha = "Runa nao esta equipada nesta criatura.";
            return false;
        }
        int custo = CalcularCustoOuroRemocaoRuna(dados);
        if (!BestiarioModoTeste.Ativo && dados.ouro < custo)
        {
            motivoFalha = $"Ouro insuficiente (precisa {custo}).";
            return false;
        }
        return true;
    }

    public static bool TentarRemoverRunaComOuro(string criaturaId, string runaId, BestiarioDatabase database, DadosSlotSave dados)
    {
        if (!PodeRemoverRunaComOuro(criaturaId, runaId, database, dados, out _))
            return false;

        dados.NormalizarBestiario();
        if (!BestiarioModoTeste.Ativo)
        {
            int custo = CalcularCustoOuroRemocaoRuna(dados);
            dados.ouro -= custo;
            dados.ouro = Mathf.Max(0, dados.ouro);
        }

        for (int i = dados.bestiario.runasEquipadas.Count - 1; i >= 0; i--)
        {
            var e = dados.bestiario.runasEquipadas[i];
            if (e != null && e.runaId == runaId && e.criaturaId == criaturaId)
            {
                dados.bestiario.runasEquipadas.RemoveAt(i);
                dados.bestiario.runasGuardadas.Add(runaId);
                break;
            }
        }

        OuroPerfilUtil.AplicarOuroDoPerfilAoManager(dados);
        return true;
    }
}
