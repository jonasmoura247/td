using System.Linq;
using UnityEditor;
using UnityEngine;

/// <summary>Põe na árvore de cada raça as habilidades que soltam os elementos. Pode rodar de novo.</summary>
public static class PrimeirasHabilidades
{
    private const string Efeitos = "efeitos", Elementos = "elementos";

    private static readonly (TipoRaca raca, string id, string nome, string texto, int coluna, int nivel, string folha, string icone, AlvoEfeitoTalento alvo, UnidadeSubtipo quem, StatTalento stat, float chance)[] Lista =
    {
        (TipoRaca.Elfo, "elf_orvalho", "Orvalho", "Suas tropas têm 15% de chance de molhar o alvo. Molhado, ele congela na hora com frio.", 0, 2, Elementos, "molhado_q01", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Indefinido, StatTalento.ChanceMolhar, 15),
        (TipoRaca.Elfo, "elf_lamina", "Lâmina fina", "Todo assassino já pode fazer sangrar. Com esta, cada golpe ganha mais uma chance, de 25%.", 1, 2, Elementos, "sangra_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Assassino, StatTalento.ChanceSangrar, 25),
        (TipoRaca.Elfo, "elf_geada", "Geada", "A magia tem 35% de chance de dar frio. O frio deixa lento, e na terceira vez congela.", 0, 4, Elementos, "gelado_q00", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Mago, StatTalento.ChanceFrio, 35),
        (TipoRaca.Elfo, "elf_redemoinho", "Redemoinho", "A magia tem 10% de chance de criar um tornado. Flechas que passam por ele se espalham.", 1, 4, Elementos, "tornado_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Mago, StatTalento.ChanceTornado, 10),
        (TipoRaca.Anao, "ana_estilhaco", "Estilhaço", "Bucaneiros têm 20% de chance de fazer sangrar quem está em volta do alvo.", 0, 2, Elementos, "sangra_q03", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Bucaneiro, StatTalento.ChanceSangrarEmVolta, 20),
        (TipoRaca.Anao, "ana_brasa", "Balas de brasa", "Bucaneiros têm 20% de chance de queimar o alvo.", 0, 4, Elementos, "icone_queima", AlvoEfeitoTalento.MesmaRacaPerfil, UnidadeSubtipo.Bucaneiro, StatTalento.ChanceQueimar, 20)
    };

    private const string Tropas = "tropa", Torres = "torre";

    private static string P(float parte) => Mathf.RoundToInt(parte * 100f) + "%";

    /// <summary>Um caminho por linha, na ordem de aprender. Chance = a que vem do banco; as outras valem em HabilidadeDoJogador.</summary>
    private static (string caminho, (string id, string nome, string texto, string onde, UnidadeSubtipo quem, StatTalento stat, float chance)[] nos)[] Goblin() => new[]
    {
        ("Matilha", new[]
        {
            Regra("gob_bando", "Bando", $"Goblins custam {P(HabilidadeDoJogador.Desconto)} menos ouro."),
            Regra("gob_empurra", "Empurra-empurra", $"Cada goblin perto dá {P(HabilidadeDoJogador.DanoPorPerto)} mais dano, até {P(HabilidadeDoJogador.DanoPorPerto * HabilidadeDoJogador.MaximoPerto)}."),
            Regra("gob_correria", "Correria", $"Goblins andam {P(HabilidadeDoJogador.Correria)} mais rápido."),
            Regra("gob_mais_um", "Mais um", $"{P(HabilidadeDoJogador.ChanceMaisUm)} de chance de vir outro goblin de graça na compra de uma tropa."),
            Regra("gob_raiva", "Raiva", $"Quando um goblin morre, os que estão perto batem {P(HabilidadeDoJogador.PressaDaRaiva)} mais rápido por {HabilidadeDoJogador.TempoDaRaiva:0} segundos."),
            Regra("gob_horda", "Horda", $"Cada compra traz o dobro de tropas, mas elas têm {P(HabilidadeDoJogador.VidaPerdidaNaHorda)} menos vida.")
        }),
        ("Veneno e fogo", new[]
        {
            Regra("gob_gosma", "Gosma grossa", $"O veneno dura {P(HabilidadeDoJogador.VenenoMaisLongo)} mais."),
            Regra("gob_pavio", "Pavio curto", $"O fogo queima {P(HabilidadeDoJogador.FogoMaisForte)} mais forte."),
            ("gob_barril", "Barril furado", "Torres têm 15% de chance de sujar o alvo de óleo. O óleo deixa lento, e com fogo o chão vira um incêndio.", Torres, UnidadeSubtipo.Indefinido, StatTalento.ChanceOleo, 15f),
            ("gob_boca_suja", "Boca suja", "Lanceiros ganham mais 25% de chance de envenenar.", Tropas, UnidadeSubtipo.Lanceiro, StatTalento.ChanceEnvenenar, 25f),
            Regra("gob_estouro", "Estouro maior", $"A explosão de veneno com fogo alcança {P(HabilidadeDoJogador.ExplosaoMaior)} mais longe."),
            Regra("gob_tudo_explode", "Tudo explode", $"Inimigos com veneno explodem ao morrer, mas o veneno sozinho dá {P(HabilidadeDoJogador.VenenoMaisFraco)} menos dano.")
        }),
        ("Trapaça", new[]
        {
            Regra("gob_mao_leve", "Mão leve", $"{P(HabilidadeDoJogador.ChanceMaoLeve)} de chance de o inimigo deixar o dobro de ouro."),
            Regra("gob_sucata", "Sucata", $"Vender torre devolve {P(HabilidadeDoJogador.VendaComSucata)} do ouro gasto, em vez de {P(TorreEconomia.ParteDaVenda)}."),
            ("gob_armadilha", "Armadilha", "Golpes das tropas têm 10% de chance de prender o alvo no lugar.", Tropas, UnidadeSubtipo.Indefinido, StatTalento.ChancePrender, 10f),
            Regra("gob_fuga", "Fuga", $"Com menos de {P(HabilidadeDoJogador.PoucaVida)} da vida, goblins têm {P(HabilidadeDoJogador.ChanceDeFugir)} de chance de escapar do golpe."),
            Regra("gob_suborno", "Suborno", $"Golpe em inimigo com menos de {P(HabilidadeDoJogador.PoucaVida)} da vida tem {P(HabilidadeDoJogador.ChanceDeSuborno)} de chance de ele desistir e ir embora, sem pagar ouro. Chefes e voadores não aceitam."),
            Regra("gob_saqueador", "Saqueador", "Inimigos deixam o dobro de ouro, mas a mina não rende nada entre as ondas.")
        })
    };

    private static (string id, string nome, string texto)[] PoderesDoGoblin() => new[]
    {
        ("gob_p_bombas", "Chuva de bombas", $"{PoderDoJogador.Bombas} bombas caem onde você escolher. Cada uma dá {PoderDoJogador.DanoDaBomba} de dano. Espera {PoderDoJogador.De("gob_p_bombas").espera:0} segundos."),
        ("gob_p_gosma", "Poça de gosma", $"Uma poça que envenena e deixa lento quem pisa, por {PoderDoJogador.TempoDaGosma:0} segundos. Com fogo, explode. Espera {PoderDoJogador.De("gob_p_gosma").espera:0} segundos."),
        ("gob_p_grito", "Grito da horda", $"Todas as suas tropas batem {P(PoderDoJogador.PressaDoGrito)} mais rápido por {PoderDoJogador.TempoDoGrito:0} segundos. Espera {PoderDoJogador.De("gob_p_grito").espera:0} segundos."),
        ("gob_p_tunel", "Túnel", $"Leva até {PoderDoJogador.MaximoNoTunel} tropas para outro ponto do mapa na hora. Espera {PoderDoJogador.De("gob_p_tunel").espera:0} segundos.")
    };

    private static (string caminho, (string id, string nome, string texto, string onde, UnidadeSubtipo quem, StatTalento stat, float chance)[] nos)[] Humano() => new[]
    {
        ("Muralha", new[]
        {
            Regra("hum_escudo", "Escudo firme", $"Guerreiros levam {P(HabilidadeDoJogador.MenosDeFrente)} menos dano de quem está na frente deles."),
            Regra("hum_lado", "Lado a lado", $"Cada guerreiro perto de outro leva {P(HabilidadeDoJogador.ArmaduraPorIrmao)} menos dano, até {P(HabilidadeDoJogador.ArmaduraPorIrmao * HabilidadeDoJogador.MaximoDeIrmaos)}."),
            Regra("hum_pedra", "Pedra boa", $"O castelo tem {P(HabilidadeDoJogador.CasteloMaior)} mais vida."),
            Regra("hum_segura", "Segura", $"Inimigos por perto preferem atacar os guerreiros, em vez dos arqueiros e magos."),
            Regra("hum_revide", "Revide", $"{P(HabilidadeDoJogador.ChanceDeRevide)} de chance de o guerreiro devolver o golpe na hora."),
            Regra("hum_parede", "Parede viva", $"Guerreiros parados levam {P(HabilidadeDoJogador.MenosParado)} menos dano, mas andam {P(HabilidadeDoJogador.PassoPerdidoNaParede)} mais devagar.")
        }),
        ("Arqueiros", new[]
        {
            Regra("hum_mira", "Mira", $"Arqueiros têm {P(HabilidadeDoJogador.ChanceDeMira)} de chance de acerto crítico, que fere mais."),
            Regra("hum_corda", "Corda nova", $"Arqueiros atiram {P(HabilidadeDoJogador.CordaMaior)} mais longe."),
            Regra("hum_ponta", "Ponta de ferro", $"As flechas ignoram {P(HabilidadeDoJogador.ArmaduraFurada)} da armadura."),
            Regra("hum_dupla", "Flecha dupla", $"{P(HabilidadeDoJogador.ChanceDeDupla)} de chance de o arqueiro atirar duas flechas."),
            ("hum_incendiaria", "Flecha incendiária", "Arqueiros ganham mais 20% de chance de queimar o alvo.", Tropas, UnidadeSubtipo.Arqueiro, StatTalento.ChanceQueimar, 20f),
            Regra("hum_elite", "Atirador de elite", $"O crítico dos arqueiros vale {HabilidadeDoJogador.CriticoDaElite:0} vezes o dano, mas eles atacam {P(HabilidadeDoJogador.RitmoPerdidoNaElite)} mais devagar.")
        }),
        ("Fé e magia", new[]
        {
            Regra("hum_bencao", "Bênção", $"Suas tropas recuperam {P(HabilidadeDoJogador.CuraPorSegundo)} da vida por segundo."),
            ("hum_faisca", "Faísca", "Magos ganham mais 25% de chance de dar choque. Com choque, o alvo leva 25% mais dano de tudo.", Tropas, UnidadeSubtipo.Feiticeira, StatTalento.ChanceChoque, 25f),
            Regra("hum_luz", "Luz", $"Suas tropas ferem {P(HabilidadeDoJogador.DanoDaLuz)} mais os mortos-vivos."),
            Regra("hum_eco", "Eco", $"{P(HabilidadeDoJogador.ChanceDeEco)} de chance de o mago repetir a magia."),
            Regra("hum_coragem", "Coragem", $"Tropas perto do herói batem {P(HabilidadeDoJogador.DanoDaCoragem)} mais forte."),
            Regra("hum_milagre", "Milagre", $"Quando uma tropa vai cair, tem {P(HabilidadeDoJogador.ChanceDeMilagre)} de chance de voltar com metade da vida. As outras curas ficam {P(HabilidadeDoJogador.CuraPerdidaNoMilagre)} mais fracas.")
        })
    };

    private static (string id, string nome, string texto)[] PoderesDoHumano() => new[]
    {
        ("hum_p_reforcos", "Reforços", $"{PoderDoJogador.QuantosReforcos} guerreiros chegam onde você escolher e lutam por {PoderDoJogador.TempoDosReforcos:0} segundos. Espera {PoderDoJogador.De("hum_p_reforcos").espera:0} segundos."),
        ("hum_p_flechas", "Chuva de flechas", $"{PoderDoJogador.Rajadas} rajadas caem onde você escolher. Cada uma dá {PoderDoJogador.DanoDaRajada} de dano em todos lá dentro. Espera {PoderDoJogador.De("hum_p_flechas").espera:0} segundos."),
        ("hum_p_cura", "Cura em área", $"As tropas no círculo recuperam {P(PoderDoJogador.ParteDaCura)} da vida. Espera {PoderDoJogador.De("hum_p_cura").espera:0} segundos."),
        ("hum_p_muro", "Muro de escudos", $"Fecha a estrada por {PoderDoJogador.TempoDoMuro:0} segundos. Voadores passam por cima e chefes derrubam. Espera {PoderDoJogador.De("hum_p_muro").espera:0} segundos.")
    };

    private static (string, string, string, string, UnidadeSubtipo, StatTalento, float) Regra(string id, string nome, string texto) => (id, nome, texto, null, UnidadeSubtipo.Indefinido, StatTalento.Dano, 0f);

    /// <summary>Três caminhos de seis: níveis 2 a 12, cada uma pede a anterior, a última custa 2. Poderes nos níveis 3, 6, 9 e 12.</summary>
    private static void Plantar(TalentTreeDatabase banco, TipoRaca raca, (string caminho, (string id, string nome, string texto, string onde, UnidadeSubtipo quem, StatTalento stat, float chance)[] nos)[] caminhos, (string id, string nome, string texto)[] poderes)
    {
        Sprite[] icones = AssetDatabase.LoadAllAssetsAtPath("Assets/Resources/Talentos/icones.png").OfType<Sprite>().ToArray();
        Sprite Icone(int c, int k) => icones.First(s => s.name == $"{raca.ToString().ToLowerInvariant()}_{c}_{k}");
        TalentRaceBundle arvore = banco.arvoresPorRaca.First(a => a.raca == raca);
        arvore.nos = caminhos.SelectMany((c, i) => c.nos.Select((n, k) => new TalentNodeEntry
        {
            id = n.id, nomeExibicao = n.nome, descricaoTooltip = n.texto, caminho = c.caminho, anteriorId = k == 0 ? "" : c.nos[k - 1].id,
            coluna = i, linha = k, nivelMinimoRaca = 2 * k + 2, custoPontos = k == c.nos.Length - 1 ? 2 : 1, icone = Icone(i, k),
            efeitos = n.onde == null ? new TalentEffectEntry[0] : new[] { new TalentEffectEntry { alvo = n.onde == Torres ? AlvoEfeitoTalento.Torres : AlvoEfeitoTalento.MesmaRacaPerfil, subtipoFiltro = n.quem, stat = n.stat, valorPercentual = n.chance } }
        })).ToArray();
        arvore.poderes = poderes.Select((p, k) => new TalentNodeEntry { id = p.id, nomeExibicao = p.nome, descricaoTooltip = p.texto, caminho = "Poderes", linha = k, nivelMinimoRaca = 3 * k + 3, custoPontos = 0, icone = Icone(3, k) }).ToArray();
    }

    [MenuItem("TD/Aplicar Primeiras Habilidades")]
    public static void Aplicar()
    {
        AssetDatabase.Refresh();
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/elementos.json");
        ImportadorFolhaBlender.Importar("Assets/Resources/Talentos/icones.json");
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/poderes.json");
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
        Plantar(banco, TipoRaca.Goblin, Goblin(), PoderesDoGoblin());
        Plantar(banco, TipoRaca.Humano, Humano(), PoderesDoHumano());
        EditorUtility.SetDirty(banco);
        AssetDatabase.SaveAssets();
        Debug.Log($"[AplicarVisual] {banco.arvoresPorRaca.Sum(a => a.nos.Length)} habilidades");
    }
}
