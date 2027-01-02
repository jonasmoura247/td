using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

public enum LugarDoItem { Elmo, Armadura, Calca, Bota, Arma, Escudo }

/// <summary>O material das roupas. Arma e escudo não têm.</summary>
public enum TipoDeRoupa { Nenhum, Couro, Placa, Tecido }

public enum Maestria { Espada, ArmaDeFogo, Machado, Escudo, Arco, Magia }

/// <summary>Um item que o jogador tem. Sem herói, está na mochila.</summary>
[Serializable]
public class ItemGuardado
{
    public string id;
    public string heroi = "";
}

/// <summary>O que um mercenário sabe usar.</summary>
public sealed class FichaDoMercenario
{
    public TipoDeRoupa[] veste;
    public Dictionary<Maestria, int> maestrias;
}

/// <summary>Uma peça de equipamento: quem consegue usar, de quem cai e o que ela muda.</summary>
public sealed class ItemDeHeroi
{
    public string id, nome, chefe, especial = "";
    public LugarDoItem lugar;
    public TipoDeRoupa roupa;
    /// <summary>Arma de fogo, espada grande e arco: não sobra mão para o escudo. O arco aceita a aljava.</summary>
    public bool duasMaos;
    public (Maestria qual, int minimo)? pede;
    public float dano, vida, passo, menosFisico, bloqueio, desvio;
    /// <summary>O que só esta peça faz; o texto está em <see cref="especial"/>.</summary>
    public Poderes poderes;

    /// <summary>O que o item faz, montado dos próprios números.</summary>
    public string Texto => string.Join(" ", new[]
    {
        especial, duasMaos ? "Usa as duas mãos." : "", Parte(dano, "mais dano"), Parte(vida, "mais vida"), Parte(passo, "mais velocidade"), Parte(menosFisico, "menos dano físico"), Parte(bloqueio, "de chance de bloquear um golpe"), Parte(desvio, "de chance de desviar")
    }.Where(t => t != ""));

    private static string Parte(float quanto, string oQue) => quanto > 0f ? $"{quanto * 100f:0}% {oQue}." : "";
}

/// <summary>O que um item faz além dos números. Porcentagens de 0 a 1; as chances valem por golpe.</summary>
public struct Poderes
{
    public float contraFeras, contraFracos, contraLentos, menosDosPertos, alcance, explodir, acender, congelar, nevasca, erguer, assustar, rouba, regenera, outraFlecha;
    public int maisAlvos, maisFogo, maisGelo, maisOuro;
    public bool emFila, brasas, semFogo, semVeneno, semGelo, esfria;

    public static Poderes operator +(Poderes a, Poderes b) => new Poderes
    {
        contraFeras = a.contraFeras + b.contraFeras, contraFracos = a.contraFracos + b.contraFracos, contraLentos = a.contraLentos + b.contraLentos, menosDosPertos = a.menosDosPertos + b.menosDosPertos,
        alcance = Mathf.Max(a.alcance, b.alcance), explodir = a.explodir + b.explodir, acender = a.acender + b.acender, congelar = a.congelar + b.congelar, nevasca = a.nevasca + b.nevasca, erguer = a.erguer + b.erguer,
        assustar = a.assustar + b.assustar, rouba = a.rouba + b.rouba, regenera = a.regenera + b.regenera, outraFlecha = a.outraFlecha + b.outraFlecha,
        maisAlvos = a.maisAlvos + b.maisAlvos, maisFogo = a.maisFogo + b.maisFogo, maisGelo = a.maisGelo + b.maisGelo, maisOuro = a.maisOuro + b.maisOuro,
        emFila = a.emFila || b.emFila, brasas = a.brasas || b.brasas, semFogo = a.semFogo || b.semFogo, semVeneno = a.semVeneno || b.semVeneno, semGelo = a.semGelo || b.semGelo, esfria = a.esfria || b.esfria
    };
}

/// <summary>Tudo o que um set soma. A batalha e a tela leem daqui.</summary>
public struct BonusDoSet
{
    public float dano, vida, passo, menosFisico, bloqueio, desvio;
    public Poderes poderes;
}

/// <summary>Os itens dos mercenários: o que existe, quem usa e o que cada um muda na luta.</summary>
public static class ItensDeHeroi
{
    public const string Espada = "espada_capitao", Machado = "machado_lenha", Elmo = "elmo_ferro", Mascara = "mascara_osso", Chapeu = "chapeu_mago", Pistola = "pistola_deserto", Espadao = "espadao_lich", Arco = "arco_presa";
    public const float PorPontoAMais = .05f, PoucaVida = .3f;
    private const float RaioDaEspada = 2.5f, RaioDaMascara = 5f, TempoDoSusto = 1.5f, RaioDaFila = 6f, LarguraDaFila = 1f, RaioDaNevasca = 2.5f, RitmoNoGelo = .6f, TempoNoGelo = 2f;

    /// <summary>Para equilibrar, as maestrias de todo mercenário somam isto.</summary>
    public const int SomaDasMaestrias = 25;

    public static readonly Dictionary<string, FichaDoMercenario> Fichas = new Dictionary<string, FichaDoMercenario>
    {
        [HeroiIds.Pirata] = new FichaDoMercenario
        {
            veste = new[] { TipoDeRoupa.Couro, TipoDeRoupa.Placa },
            maestrias = new Dictionary<Maestria, int> { [Maestria.Espada] = 8, [Maestria.ArmaDeFogo] = 6, [Maestria.Machado] = 5, [Maestria.Escudo] = 4, [Maestria.Arco] = 2, [Maestria.Magia] = 0 }
        }
    };

    private const TipoDeRoupa Couro = TipoDeRoupa.Couro, Placa = TipoDeRoupa.Placa, Tecido = TipoDeRoupa.Tecido;

    // "chefe" é o símbolo da criatura (ver ComposicaoDaOnda.Chefes).
    public static readonly ItemDeHeroi[] Todos =
    {
        new ItemDeHeroi { id = "tricornio_capitao", nome = "Tricórnio do Capitão", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "JavaliGuerra", dano = .1f },
        new ItemDeHeroi { id = "casaco_capitao", nome = "Casaco do Capitão", lugar = LugarDoItem.Armadura, roupa = Couro, chefe = "SaciVelho", vida = .15f },
        new ItemDeHeroi { id = "calca_listrada", nome = "Calça Listrada", lugar = LugarDoItem.Calca, roupa = Couro, chefe = "SapoBoi", passo = .1f },
        new ItemDeHeroi { id = "bota_conves", nome = "Bota de Convés", lugar = LugarDoItem.Bota, roupa = Couro, chefe = "ReiRato", passo = .15f },
        new ItemDeHeroi { id = Espada, nome = "Espada do Capitão", lugar = LugarDoItem.Arma, pede = (Maestria.Espada, 5), chefe = "CurupiraAnciao", especial = "Cada golpe acerta 2 inimigos.", poderes = new Poderes { maisAlvos = 1 } },
        new ItemDeHeroi { id = "broquel_capitao", nome = "Broquel do Capitão", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 2), chefe = "Ogro", bloqueio = .15f },
        new ItemDeHeroi { id = Elmo, nome = "Elmo de Ferro", lugar = LugarDoItem.Elmo, roupa = Placa, chefe = "RainhaVespa", menosFisico = .2f },
        new ItemDeHeroi { id = "peitoral_ferro", nome = "Peitoral de Ferro", lugar = LugarDoItem.Armadura, roupa = Placa, chefe = "CentauroCapitao", vida = .25f },
        new ItemDeHeroi { id = "calca_malha", nome = "Calça de Malha", lugar = LugarDoItem.Calca, roupa = Placa, chefe = "TigreFantasma", menosFisico = .1f },
        new ItemDeHeroi { id = "greva_ferro", nome = "Greva de Ferro", lugar = LugarDoItem.Bota, roupa = Placa, chefe = "FormigaRainha", menosFisico = .1f },
        new ItemDeHeroi { id = Machado, nome = "Machado de Lenha", lugar = LugarDoItem.Arma, pede = (Maestria.Machado, 3), chefe = "Ent", especial = "50% mais dano em plantas e feras.", poderes = new Poderes { contraFeras = .5f } },
        new ItemDeHeroi { id = "escudo_ferro", nome = "Escudo de Ferro", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 3), chefe = "RainhaAmazona", bloqueio = .25f },
        // Forja
        new ItemDeHeroi { id = "elmo_obsidiana", nome = "Elmo de Obsidiana", lugar = LugarDoItem.Elmo, roupa = Placa, chefe = "OrcSenhor", menosFisico = .25f },
        new ItemDeHeroi { id = "couraca_forja", nome = "Couraça da Forja", lugar = LugarDoItem.Armadura, roupa = Placa, chefe = "ElementalAzul", vida = .3f },
        new ItemDeHeroi { id = "calca_escoria", nome = "Calça de Escória", lugar = LugarDoItem.Calca, roupa = Placa, chefe = "SalamandraRainha", menosFisico = .15f },
        new ItemDeHeroi { id = "bota_lava", nome = "Bota de Lava", lugar = LugarDoItem.Bota, roupa = Placa, chefe = "DiabreteMor", especial = "Andando, deixa brasas no chão que queimam quem pisa.", poderes = new Poderes { brasas = true } },
        new ItemDeHeroi { id = "martelo_vulcao", nome = "Martelo do Vulcão", lugar = LugarDoItem.Arma, pede = (Maestria.Machado, 5), chefe = "BoitataAncestral", especial = "20% de chance de explodir em volta.", poderes = new Poderes { explodir = .2f } },
        new ItemDeHeroi { id = "escudo_casco", nome = "Escudo de Casco", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 4), chefe = "Golem", bloqueio = .3f },
        // Cinza
        new ItemDeHeroi { id = "capuz_cultista", nome = "Capuz do Cultista", lugar = LugarDoItem.Elmo, roupa = Tecido, chefe = "Cerbero", dano = .15f },
        new ItemDeHeroi { id = "manto_cinza", nome = "Manto de Cinza", lugar = LugarDoItem.Armadura, roupa = Tecido, chefe = "TartarugaVulcao", vida = .2f },
        new ItemDeHeroi { id = "calca_chamuscada", nome = "Calça Chamuscada", lugar = LugarDoItem.Calca, roupa = Tecido, chefe = "SumoCultista", especial = "Não pega fogo.", poderes = new Poderes { semFogo = true } },
        new ItemDeHeroi { id = "sandalia_brasa", nome = "Sandália de Brasa", lugar = LugarDoItem.Bota, roupa = Tecido, chefe = "MorcegoRei", passo = .15f },
        new ItemDeHeroi { id = "cajado_brasa", nome = "Cajado de Brasa", lugar = LugarDoItem.Arma, pede = (Maestria.Magia, 5), chefe = "Senhor", especial = "30% de chance de pôr fogo.", poderes = new Poderes { acender = .3f } },
        new ItemDeHeroi { id = "livro_chamas", nome = "Livro das Chamas", lugar = LugarDoItem.Escudo, pede = (Maestria.Magia, 3), chefe = "MulaInfernal", especial = "A queimadura dura 2 segundos a mais.", poderes = new Poderes { maisFogo = 2 } },
        // Dunas
        new ItemDeHeroi { id = "turbante_dunas", nome = "Turbante das Dunas", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "AbutreRei", dano = .15f },
        new ItemDeHeroi { id = "colete_bandoleiro", nome = "Colete do Bandoleiro", lugar = LugarDoItem.Armadura, roupa = Couro, chefe = "GenioMaior", vida = .2f },
        new ItemDeHeroi { id = "calca_areia", nome = "Calça de Areia", lugar = LugarDoItem.Calca, roupa = Couro, chefe = "MumiaSacerdotisa", desvio = .1f },
        new ItemDeHeroi { id = "bota_escorpiao", nome = "Bota de Escorpião", lugar = LugarDoItem.Bota, roupa = Couro, chefe = "EsqueletoRei", passo = .15f, especial = "Imune a veneno.", poderes = new Poderes { semVeneno = true } },
        new ItemDeHeroi { id = Pistola, nome = "Pistola do Deserto", lugar = LugarDoItem.Arma, duasMaos = true, pede = (Maestria.ArmaDeFogo, 5), chefe = "VermeColossal", especial = "Atira de longe e acerta quem voa.", poderes = new Poderes { alcance = 12f } },
        new ItemDeHeroi { id = "broquel_escaravelho", nome = "Broquel de Escaravelho", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 3), chefe = "Minotauro", bloqueio = .2f },
        // Faraó
        new ItemDeHeroi { id = "nemes_farao", nome = "Nemes do Faraó", lugar = LugarDoItem.Elmo, roupa = Tecido, chefe = "EscorpiaoImperador", dano = .2f },
        new ItemDeHeroi { id = "faixas_mumia", nome = "Faixas da Múmia", lugar = LugarDoItem.Armadura, roupa = Tecido, chefe = "MaeDoOuroReal", especial = "Recupera 1% da vida por segundo.", poderes = new Poderes { regenera = .01f } },
        new ItemDeHeroi { id = "saiote_real", nome = "Saiote Real", lugar = LugarDoItem.Calca, roupa = Tecido, chefe = "NagaRainha", vida = .15f },
        new ItemDeHeroi { id = "sandalia_dourada", nome = "Sandália Dourada", lugar = LugarDoItem.Bota, roupa = Tecido, chefe = "EscaravelhoDourado", especial = "Cada inimigo que cai dá 1 de ouro a mais.", poderes = new Poderes { maisOuro = 1 } },
        new ItemDeHeroi { id = "cetro_sol", nome = "Cetro do Sol", lugar = LugarDoItem.Arma, pede = (Maestria.Magia, 6), chefe = "Farao", especial = "O raio atravessa 3 inimigos.", poderes = new Poderes { maisAlvos = 2, emFila = true } },
        new ItemDeHeroi { id = "livro_mortos", nome = "Livro dos Mortos", lugar = LugarDoItem.Escudo, pede = (Maestria.Magia, 4), chefe = "CorpoSecoAnciao", especial = "Quem ele derruba tem 15% de chance de virar um esqueleto aliado.", poderes = new Poderes { erguer = .15f } },
        // Corsário Fantasma
        new ItemDeHeroi { id = "bandana_rasgada", nome = "Bandana Rasgada", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "ZumbiGigante", dano = .2f },
        new ItemDeHeroi { id = "casaco_assombrado", nome = "Casaco Assombrado", lugar = LugarDoItem.Armadura, roupa = Couro, chefe = "GargulaGuardia", vida = .25f },
        new ItemDeHeroi { id = "calca_nevoa", nome = "Calça da Névoa", lugar = LugarDoItem.Calca, roupa = Couro, chefe = "Banshee", desvio = .15f },
        new ItemDeHeroi { id = "bota_silenciosa", nome = "Bota Silenciosa", lugar = LugarDoItem.Bota, roupa = Couro, chefe = "ViuvaNegra", passo = .2f },
        new ItemDeHeroi { id = "sabre_maldito", nome = "Sabre Maldito", lugar = LugarDoItem.Arma, pede = (Maestria.Espada, 7), chefe = "CucaRainha", especial = "Cura 10% do dano que causa.", poderes = new Poderes { rouba = .1f } },
        new ItemDeHeroi { id = "broquel_osso", nome = "Broquel de Osso", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 3), chefe = "SemCabeca", bloqueio = .25f },
        // Cavaleiro Negro
        new ItemDeHeroi { id = "elmo_abobora", nome = "Elmo de Abóbora", lugar = LugarDoItem.Elmo, roupa = Placa, chefe = "ReiEspantalho", especial = "15% de chance de assustar quem bate nele.", poderes = new Poderes { assustar = .15f } },
        new ItemDeHeroi { id = "armadura_negra", nome = "Armadura do Cavaleiro Negro", lugar = LugarDoItem.Armadura, roupa = Placa, chefe = "LobisomemAlfa", vida = .35f },
        new ItemDeHeroi { id = "calca_ossos", nome = "Calça de Ossos", lugar = LugarDoItem.Calca, roupa = Placa, chefe = "MatintaAncia", menosFisico = .2f },
        new ItemDeHeroi { id = "greva_meia_noite", nome = "Greva da Meia-Noite", lugar = LugarDoItem.Bota, roupa = Placa, chefe = "RainhaFada", menosFisico = .15f },
        new ItemDeHeroi { id = Espadao, nome = "Espadão do Lich", lugar = LugarDoItem.Arma, duasMaos = true, pede = (Maestria.Espada, 8), chefe = "Lich", especial = "40% mais dano em quem tem menos de 30% da vida.", poderes = new Poderes { contraFracos = .4f } },
        new ItemDeHeroi { id = "escudo_gargula", nome = "Escudo da Gárgula", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 4), chefe = "BruxaMestra", bloqueio = .35f },
        // Caçador do Norte
        new ItemDeHeroi { id = "capuz_lobo", nome = "Capuz de Lobo", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "RainhaHarpia", especial = "25% mais dano em quem está lento ou congelado.", poderes = new Poderes { contraLentos = .25f } },
        new ItemDeHeroi { id = "casaco_pele", nome = "Casaco de Pele", lugar = LugarDoItem.Armadura, roupa = Couro, chefe = "CapeloboAnciao", vida = .25f },
        new ItemDeHeroi { id = "calca_foca", nome = "Calça de Foca", lugar = LugarDoItem.Calca, roupa = Couro, chefe = "DamaNevasca", especial = "Não fica lento nem congelado.", poderes = new Poderes { semGelo = true } },
        new ItemDeHeroi { id = "bota_neve", nome = "Bota de Neve", lugar = LugarDoItem.Bota, roupa = Couro, chefe = "LoboAlfa", passo = .15f },
        new ItemDeHeroi { id = Arco, nome = "Arco de Presa", lugar = LugarDoItem.Arma, duasMaos = true, pede = (Maestria.Arco, 5), chefe = "MamuteCerco", especial = "Atira de longe. 20% de chance de congelar.", poderes = new Poderes { alcance = 12f, congelar = .2f } },
        new ItemDeHeroi { id = "aljava_gelo", nome = "Aljava de Gelo", lugar = LugarDoItem.Escudo, pede = (Maestria.Arco, 3), chefe = "Yeti", especial = "20% de chance de atirar duas flechas.", poderes = new Poderes { outraFlecha = .2f } },
        // Nevasca
        new ItemDeHeroi { id = "coroa_geada", nome = "Coroa de Geada", lugar = LugarDoItem.Elmo, roupa = Tecido, chefe = "SerpenteAncia", dano = .2f },
        new ItemDeHeroi { id = "manto_nevasca", nome = "Manto da Nevasca", lugar = LugarDoItem.Armadura, roupa = Tecido, chefe = "GeneralCongelado", especial = "Quem bate nele fica lento.", poderes = new Poderes { esfria = true } },
        new ItemDeHeroi { id = "saia_cristal", nome = "Saia de Cristal", lugar = LugarDoItem.Calca, roupa = Tecido, chefe = "MorsaAlmirante", desvio = .1f },
        new ItemDeHeroi { id = "sandalia_gelada", nome = "Sandália Gelada", lugar = LugarDoItem.Bota, roupa = Tecido, chefe = "LadraoMor", passo = .15f },
        new ItemDeHeroi { id = "cajado_inverno", nome = "Cajado do Inverno", lugar = LugarDoItem.Arma, pede = (Maestria.Magia, 6), chefe = "Dragao", especial = "15% de chance de congelar em volta.", poderes = new Poderes { nevasca = .15f } },
        new ItemDeHeroi { id = "livro_congelado", nome = "Livro Congelado", lugar = LugarDoItem.Escudo, pede = (Maestria.Magia, 4), chefe = "IpupiaraRei", especial = "O gelo dura 2 segundos a mais.", poderes = new Poderes { maisGelo = 2 } },
        // Fora dos sets.
        new ItemDeHeroi { id = Mascara, nome = "Máscara de Osso", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "Ent", especial = "Inimigos perto causam 15% menos dano.", poderes = new Poderes { menosDosPertos = .15f } },
        new ItemDeHeroi { id = Chapeu, nome = "Chapéu de Mago", lugar = LugarDoItem.Elmo, roupa = Tecido, pede = (Maestria.Magia, 3), chefe = "CurupiraAnciao", dano = .15f }
    };

    public static ItemDeHeroi Do(string id) => Todos.First(t => t.id == id);

    public static string Nome(Maestria m) => m == Maestria.ArmaDeFogo ? "Arma de fogo" : m.ToString();

    public static string Nome(LugarDoItem l) => l == LugarDoItem.Calca ? "Calça" : l.ToString();

    /// <summary>Para quem o item é: "Couro", "Tecido, com Magia 3" ou "Espada 5".</summary>
    public static string Exigencia(ItemDeHeroi item)
    {
        string maestria = item.pede is { } p ? $"{Nome(p.qual)} {p.minimo}" : "";
        return item.roupa == TipoDeRoupa.Nenhum ? "Precisa de " + maestria + "." : "Só para quem veste " + item.roupa.ToString().ToLowerInvariant() + (maestria == "" ? "." : " e tem " + maestria + ".");
    }

    public static bool PodeUsar(string heroi, string id)
    {
        if (string.IsNullOrEmpty(heroi) || !Fichas.TryGetValue(heroi, out FichaDoMercenario f)) return false;
        ItemDeHeroi item = Do(id);
        return (item.roupa == TipoDeRoupa.Nenhum || f.veste.Contains(item.roupa)) && (item.pede is not { } p || f.maestrias[p.qual] >= p.minimo);
    }

    // ─── Mochila ───

    /// <summary>O que este herói leva neste lugar, ou null.</summary>
    public static string De(DadosSlotSave dados, string heroi, LugarDoItem lugar) =>
        dados?.itensDeHeroi?.FirstOrDefault(i => i.heroi == heroi && Do(i.id).lugar == lugar)?.id;

    /// <summary>Os seis lugares, na ordem de <see cref="LugarDoItem"/>; null onde não há nada.</summary>
    public static string[] Set(DadosSlotSave dados, string heroi) => ((LugarDoItem[])Enum.GetValues(typeof(LugarDoItem))).Select(l => De(dados, heroi, l)).ToArray();

    /// <summary>Põe no herói um item que está na mochila; o que estava no lugar, ou na mão que ele precisa, volta para ela. Falso se ele não consegue usar.</summary>
    public static bool Equipar(DadosSlotSave dados, string id, string heroi)
    {
        ItemGuardado item = dados.itensDeHeroi.FirstOrDefault(i => i.id == id && i.heroi == "");
        if (item == null || !PodeUsar(heroi, id)) return false;
        string[] fica = Com(Set(dados, heroi), id);
        foreach (ItemGuardado i in dados.itensDeHeroi)
            if (i.heroi == heroi && !fica.Contains(i.id)) i.heroi = "";
        item.heroi = heroi;
        return true;
    }

    /// <summary>Como o set fica com esta peça: arma de duas mãos tira o escudo, e o escudo tira a arma de duas mãos. Arco e aljava vão juntos.</summary>
    public static string[] Com(string[] set, string id)
    {
        ItemDeHeroi item = Do(id);
        string[] novo = set.ToArray();
        novo[(int)item.lugar] = id;
        if (ArmaDeDuasMaos(novo) && novo[(int)LugarDoItem.Escudo] is { } escudo && Do(escudo).pede?.qual != Do(novo[(int)LugarDoItem.Arma]).pede?.qual)
            novo[(int)(item.lugar == LugarDoItem.Escudo ? LugarDoItem.Arma : LugarDoItem.Escudo)] = null;
        return novo;
    }

    public static bool ArmaDeDuasMaos(string[] set) => set[(int)LugarDoItem.Arma] is { } arma && Do(arma).duasMaos;

    public static void Guardar(DadosSlotSave dados, string heroi, LugarDoItem? lugar = null)
    {
        foreach (ItemGuardado i in dados.itensDeHeroi ??= new List<ItemGuardado>())
            if (i.heroi == heroi && (lugar == null || Do(i.id).lugar == lugar)) i.heroi = "";
    }

    // ─── Na luta ───

    // ponytail: só existe o Pirata; com o segundo mercenário, o id passa a morar na própria unidade.
    private static string Quem(UnidadeController u) => u is HeroiPirataController && u.faccao == Faccao.Jogador && PerfilJogadorAtivo.TemPerfilAtivo ? HeroiIds.Pirata : null;

    private static IEnumerable<ItemDeHeroi> Leva(UnidadeController u) =>
        Quem(u) is { } heroi && PerfilJogadorAtivo.Dados?.itensDeHeroi is { } todos ? todos.Where(i => i.heroi == heroi).Select(i => Do(i.id)) : Enumerable.Empty<ItemDeHeroi>();

    private static BonusDoSet Bonus(UnidadeController u) => Quem(u) is { } heroi ? Somar(heroi, Leva(u)) : default;

    /// <summary>O que estas peças somam neste mercenário, já com a maestria que sobra.</summary>
    public static BonusDoSet Somar(string heroi, IEnumerable<ItemDeHeroi> pecas)
    {
        var b = new BonusDoSet();
        foreach (ItemDeHeroi i in pecas)
        {
            float sobra = Sobra(heroi, i);
            b.dano += i.dano + (i.lugar == LugarDoItem.Arma ? sobra : 0f);
            b.vida += i.vida;
            b.passo += i.passo;
            b.menosFisico += i.menosFisico;
            b.bloqueio += i.bloqueio * (1f + sobra);
            b.desvio += i.desvio;
            b.poderes += i.poderes;
        }
        return b;
    }

    /// <summary>5% a mais por ponto de maestria acima do que o item pede.</summary>
    public static float Sobra(string heroi, ItemDeHeroi item) => item.pede is { } p ? PorPontoAMais * Mathf.Max(0, Fichas[heroi].maestrias[p.qual] - p.minimo) : 0f;

    public static bool PlantaOuFera(UnidadeController u) => u is MobEnt or MobEspantalho or MobRato or MobLobo or MobLoboAlfa or MobTigre or MobJavali or MobAranha or MobFormiga or MobVespa or MobSapo
        or MobMorsa or MobMorsaAlmirante or MobMamute or MobMamuteCerco or MobSerpente or MobSerpenteAncia or MobYeti or MobCao or MobMorcego or MobSalamandra or MobTartaruga or MobEscaravelho or MobEscorpiao
        or MobVerme or MobAbutre or MobLobisomem or MobCapelobo or MobCapeloboAnciao or MobMula or MobNaga or MobReiRato or MobFormigaRainha
        or MobJavaliGuerra or MobRainhaVespa or MobSapoBoi or MobTigreFantasma
        or MobCerbero or MobMorcegoRei or MobSalamandraRainha or MobMulaInfernal or MobTartarugaVulcao or MobEscaravelhoDourado or MobAbutreRei or MobEscorpiaoImperador or MobNagaRainha or MobVermeColossal
        or MobViuvaNegra or MobLobisomemAlfa or MobReiEspantalho;

    /// <summary>Quanto muda o dano de um golpe, visto quem bate e quem leva.</summary>
    public static float NoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        if (autor.faccao == Faccao.Jogador)
        {
            BonusDoSet b = Bonus(autor);
            return 1f + b.dano + (PlantaOuFera(alvo) ? b.poderes.contraFeras : 0f) + (alvo.GetVidaAtual() < alvo.vidaMaxima * PoucaVida ? b.poderes.contraFracos : 0f) + (Gelado(alvo) ? b.poderes.contraLentos : 0f);
        }
        return 1f - Combinacoes.Vizinhos(autor.transform.position, RaioDaMascara, Faccao.Jogador).Select(v => Bonus(v).poderes.menosDosPertos).DefaultIfEmpty(0f).Max();
    }

    /// <summary>Lento, por qualquer motivo, ou congelado.</summary>
    private static bool Gelado(UnidadeController u) => u.TryGetComponent(out EstadoDaUnidade e) && e.Ritmo < 1f || u.TryGetComponent(out ElementosDaUnidade x) && x.Congelada;

    /// <summary>Quanto passa do dano físico, de perto ou de longe.</summary>
    public static float DanoFisicoNo(UnidadeController u) => 1f - Bonus(u).menosFisico;

    /// <summary>A chance de o escudo parar um golpe ou tiro.</summary>
    public static float ChanceDeBloquear(UnidadeController u) => Bonus(u).bloqueio;

    public static float ChanceDeDesviar(UnidadeController u) => Bonus(u).desvio;

    /// <summary>Até onde a arma dele atira; 0 = corpo a corpo.</summary>
    public static float AlcanceDe(UnidadeController u) => Bonus(u).poderes.alcance;

    public static bool Imune(UnidadeController u, TipoEfeitoStatusDot mal) => mal == TipoEfeitoStatusDot.Veneno ? Bonus(u).poderes.semVeneno : Bonus(u).poderes.semFogo;

    /// <summary>Nem teia, nem óleo, nem frio o seguram.</summary>
    public static bool ImuneAoGelo(UnidadeController u) => Bonus(u).poderes.semGelo;

    /// <summary>A chance de o tiro dele sair em dobro.</summary>
    public static float ChanceDeOutraFlecha(UnidadeController u) => Bonus(u).poderes.outraFlecha;

    /// <summary>Segundos a mais da queimadura em um inimigo, com o mercenário do livro na batalha.</summary>
    public static int MaisFogo(UnidadeController u) => u.faccao == Faccao.Inimigo ? NaBatalha().Sum(p => p.maisFogo) : 0;

    /// <summary>O mesmo para o frio e o congelamento.</summary>
    public static int MaisGelo(UnidadeController u) => u.faccao == Faccao.Inimigo ? NaBatalha().Sum(p => p.maisGelo) : 0;

    public static int OuroAMais => NaBatalha().Sum(p => p.maisOuro);

    private static IEnumerable<Poderes> NaBatalha() => UnityEngine.Object.FindObjectsByType<HeroiPirataController>(FindObjectsSortMode.None).Where(h => h.EstaVivo).Select(h => Bonus(h).poderes);

    /// <summary>O que vale desde a entrada, uma vez só: vida, passo, arma de longe, cura e rastro.</summary>
    public static void Vestir(UnidadeController u)
    {
        BonusDoSet b = Bonus(u);
        u.vidaMaxima = Mathf.RoundToInt(u.vidaMaxima * (1f + b.vida));
        u.GetComponent<MovimentoUnidade>().velocidade *= 1f + b.passo;
        if (b.poderes.alcance > 0f && u.TryGetComponent(out SistemaIAUnidade ia)) PatrulhaUnidade.AtirarParada(ia, b.poderes.alcance);
        if (b.poderes.regenera > 0f) u.gameObject.AddComponent<RegeneracaoVida>().vidaPorSegundo = u.vidaMaxima * b.poderes.regenera;
        if (b.poderes.brasas) u.gameObject.AddComponent<RastroDeBrasas>();
    }

    /// <summary>Um inimigo bateu no mercenário.</summary>
    public static void AoApanhar(UnidadeController u, UnidadeController autor)
    {
        if (autor.EstaVivo && Bonus(u).poderes.esfria) EstadoDaUnidade.De(autor).Desacelerar(RitmoNoGelo, TempoNoGelo, "gelo");
        if (autor.EstaVivo && HabilidadeDoJogador.Sorte(Bonus(u).poderes.assustar) && EstadoDaUnidade.De(autor).Assustar(u.transform.position, TempoDoSusto)) Combinacoes.Avisar(autor, "Assustou!", new Color32(255, 154, 52, 255));
    }

    /// <summary>O golpe ou tiro do mercenário pegou, tenha ou não matado.</summary>
    public static void AoPegar(UnidadeController autor, UnidadeController alvo)
    {
        Poderes p = Bonus(autor).poderes;
        int dano = autor.GetDanoAtaque();
        if (p.maisAlvos > 0)
            foreach (UnidadeController outro in Outros(autor, alvo, p.emFila).Where(v => v != alvo && autor.Alcanca(v)).OrderBy(v => Vector2.Distance(v.transform.position, alvo.transform.position)).Take(p.maisAlvos).ToArray())
            {
                if (p.emFila) Combinacoes.Ligar(alvo.transform.position, outro.transform.position, new Color32(255, 214, 110, 255));
                ServicoAplicacaoDano.Aplicar(outro, outro.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico, false), dispararProcsRunaBestiario: true);
            }
        if (p.rouba > 0f) autor.CurarVida(Mathf.CeilToInt(dano * NoGolpe(autor, alvo) * p.rouba));
        if (HabilidadeDoJogador.Sorte(p.explodir)) HabilidadeDoJogador.Estourar(alvo, dano);
        if (HabilidadeDoJogador.Sorte(p.acender)) ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TipoEfeitoStatusDot.Queimadura));
        if (HabilidadeDoJogador.Sorte(p.congelar)) ElementosDaUnidade.De(alvo).Congelar();
        if (HabilidadeDoJogador.Sorte(p.nevasca))
            foreach (UnidadeController v in Combinacoes.Vizinhos(alvo.transform.position, RaioDaNevasca, Faccao.Inimigo)) ElementosDaUnidade.De(v).Congelar();
        if (!alvo.EstaVivo && HabilidadeDoJogador.Sorte(p.erguer)) ReliquiaDoJogador.ErguerEsqueleto(alvo);
    }

    /// <summary>Quem mais o golpe alcança: em volta do alvo ou, no raio, na mesma linha atrás dele.</summary>
    private static IEnumerable<UnidadeController> Outros(UnidadeController autor, UnidadeController alvo, bool emFila)
    {
        if (!emFila) return Combinacoes.Vizinhos(alvo.transform.position, RaioDaEspada, Faccao.Inimigo);
        Vector2 rumo = ((Vector2)(alvo.transform.position - autor.transform.position)).normalized;
        return Combinacoes.Vizinhos(alvo.transform.position, RaioDaFila, Faccao.Inimigo).Where(v =>
        {
            Vector2 d = v.transform.position - alvo.transform.position;
            return Vector2.Dot(d, rumo) > 0f && Mathf.Abs(d.x * rumo.y - d.y * rumo.x) <= LarguraDaFila;
        });
    }
}
