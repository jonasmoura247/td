using System.Linq;
using UnityEditor;
using UnityEngine;

/// <summary>Põe na árvore de cada raça as habilidades que soltam os elementos. Pode rodar de novo.</summary>
public static class PrimeirasHabilidades
{
    private const string Efeitos = "efeitos", Elementos = "elementos";

    private static readonly (TipoRaca raca, string id, string nome, string texto, int coluna, int nivel, string folha, string icone, AlvoEfeitoTalento alvo, UnidadeSubtipo quem, StatTalento stat, float chance)[] Lista =
    {
        (TipoRaca.Goblin, "gob_barril", "Barril furado", "Suas torres têm 15% de chance de sujar o alvo de óleo. O óleo deixa lento, e com fogo o chão vira um incêndio.", 1, 4, Elementos, "oleo_q02", AlvoEfeitoTalento.Torres, UnidadeSubtipo.Indefinido, StatTalento.ChanceOleo, 15),
        (TipoRaca.Goblin, "gob_boca_suja", "Boca suja", "Lanceiros têm 25% de chance de envenenar.", 2, 6, Elementos, "icone_gas", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Lanceiro, StatTalento.ChanceEnvenenar, 25),
        (TipoRaca.Humano, "hum_incendiaria", "Flecha incendiária", "Arqueiros têm 20% de chance de queimar o alvo.", 0, 2, Efeitos, "chama_q02", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Arqueiro, StatTalento.ChanceQueimar, 20),
        (TipoRaca.Humano, "hum_faisca", "Faísca", "A magia tem 25% de chance de dar choque. Com choque, o alvo leva 25% mais dano de tudo.", 0, 4, Elementos, "estalo_q01", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Feiticeira, StatTalento.ChanceChoque, 25),
        (TipoRaca.Elfo, "elf_orvalho", "Orvalho", "Suas tropas têm 15% de chance de molhar o alvo. Molhado, ele congela na hora com frio.", 0, 2, Elementos, "molhado_q01", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Indefinido, StatTalento.ChanceMolhar, 15),
        (TipoRaca.Elfo, "elf_lamina", "Lâmina fina", "Todo assassino já pode fazer sangrar. Com esta, cada golpe ganha mais uma chance, de 25%.", 1, 2, Elementos, "sangra_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Assassino, StatTalento.ChanceSangrar, 25),
        (TipoRaca.Elfo, "elf_geada", "Geada", "A magia tem 35% de chance de dar frio. O frio deixa lento, e na terceira vez congela.", 0, 4, Elementos, "gelado_q00", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Mago, StatTalento.ChanceFrio, 35),
        (TipoRaca.Elfo, "elf_redemoinho", "Redemoinho", "A magia tem 10% de chance de criar um tornado. Flechas que passam por ele se espalham.", 1, 4, Elementos, "tornado_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Mago, StatTalento.ChanceTornado, 10),
        (TipoRaca.Anao, "ana_estilhaco", "Estilhaço", "Bucaneiros têm 20% de chance de fazer sangrar quem está em volta do alvo.", 0, 2, Elementos, "sangra_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Bucaneiro, StatTalento.ChanceSangrarEmVolta, 20),
        (TipoRaca.Anao, "ana_brasa", "Balas de brasa", "Bucaneiros têm 20% de chance de queimar o alvo.", 0, 4, Elementos, "icone_queima", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Bucaneiro, StatTalento.ChanceQueimar, 20)
    };

    [MenuItem("TD/Aplicar Primeiras Habilidades")]
    public static void Aplicar()
    {
        AssetDatabase.Refresh();
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/elementos.json");
        var banco = AssetDatabase.LoadAssetAtPath<TalentTreeDatabase>("Assets/Resources/Talentos/TalentTreeDatabase.asset");
        foreach (var h in Lista)
        {
            TalentRaceBundle arvore = banco.arvoresPorRaca.FirstOrDefault(a => a.raca == h.raca);
            if (arvore == null) ArrayUtility.Add(ref banco.arvoresPorRaca, arvore = new TalentRaceBundle { raca = h.raca });
            Sprite icone = AssetDatabase.LoadAllAssetsAtPath($"Assets/Resources/Efeitos/{h.folha}.png").OfType<Sprite>().First(s => s.name == h.icone);
            var no = new TalentNodeEntry
            {
                id = h.id, nomeExibicao = h.nome, descricaoTooltip = h.texto, coluna = h.coluna, linha = h.nivel / 2 - 1, nivelMinimoRaca = h.nivel, icone = icone,
                efeitos = new[] { new TalentEffectEntry { alvo = h.alvo, subtipoFiltro = h.quem, stat = h.stat, valorPercentual = h.chance } }
            };
            arvore.nos = arvore.nos.Where(n => n.id != h.id).Append(no).ToArray();
        }
        EditorUtility.SetDirty(banco);
        AssetDatabase.SaveAssets();
        Debug.Log($"[AplicarVisual] {Lista.Length} habilidades");
    }
}
