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
    public (Maestria qual, int minimo)? pede;
    public float dano, vida, passo, menosFisico, bloqueio;

    /// <summary>O que o item faz, montado dos próprios números.</summary>
    public string Texto => string.Join(" ", new[]
    {
        especial, Parte(dano, "mais dano"), Parte(vida, "mais vida"), Parte(passo, "mais velocidade"), Parte(menosFisico, "menos dano físico"), Parte(bloqueio, "de chance de bloquear um golpe")
    }.Where(t => t != ""));

    private static string Parte(float quanto, string oQue) => quanto > 0f ? $"{quanto * 100f:0}% {oQue}." : "";
}

/// <summary>Tudo o que um set soma. A batalha e a tela leem daqui.</summary>
public struct BonusDoSet
{
    public float dano, contraFeras, vida, passo, menosFisico, bloqueio, menosDosPertos;
    public bool acertaDois;
}

/// <summary>Os itens dos mercenários: o que existe, quem usa e o que cada um muda na luta.</summary>
public static class ItensDeHeroi
{
    public const string Espada = "espada_capitao", Machado = "machado_lenha", Elmo = "elmo_ferro", Mascara = "mascara_osso", Chapeu = "chapeu_mago";
    public const float DanoDoMachado = .5f, MenosComMascara = .15f, PorPontoAMais = .05f;
    private const float RaioDaEspada = 2.5f, RaioDaMascara = 5f;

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

    private const TipoDeRoupa Couro = TipoDeRoupa.Couro, Placa = TipoDeRoupa.Placa;

    // "chefe" é o símbolo da criatura (ver ComposicaoDaOnda.Chefes).
    public static readonly ItemDeHeroi[] Todos =
    {
        new ItemDeHeroi { id = "tricornio_capitao", nome = "Tricórnio do Capitão", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "JavaliGuerra", dano = .1f },
        new ItemDeHeroi { id = "casaco_capitao", nome = "Casaco do Capitão", lugar = LugarDoItem.Armadura, roupa = Couro, chefe = "SaciVelho", vida = .15f },
        new ItemDeHeroi { id = "calca_listrada", nome = "Calça Listrada", lugar = LugarDoItem.Calca, roupa = Couro, chefe = "SapoBoi", passo = .1f },
        new ItemDeHeroi { id = "bota_conves", nome = "Bota de Convés", lugar = LugarDoItem.Bota, roupa = Couro, chefe = "ReiRato", passo = .15f },
        new ItemDeHeroi { id = Espada, nome = "Espada do Capitão", lugar = LugarDoItem.Arma, pede = (Maestria.Espada, 5), chefe = "CurupiraAnciao", especial = "Cada golpe acerta 2 inimigos." },
        new ItemDeHeroi { id = "broquel_capitao", nome = "Broquel do Capitão", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 2), chefe = "Ogro", bloqueio = .15f },
        new ItemDeHeroi { id = Elmo, nome = "Elmo de Ferro", lugar = LugarDoItem.Elmo, roupa = Placa, chefe = "RainhaVespa", menosFisico = .2f },
        new ItemDeHeroi { id = "peitoral_ferro", nome = "Peitoral de Ferro", lugar = LugarDoItem.Armadura, roupa = Placa, chefe = "CentauroCapitao", vida = .25f },
        new ItemDeHeroi { id = "calca_malha", nome = "Calça de Malha", lugar = LugarDoItem.Calca, roupa = Placa, chefe = "TigreFantasma", menosFisico = .1f },
        new ItemDeHeroi { id = "greva_ferro", nome = "Greva de Ferro", lugar = LugarDoItem.Bota, roupa = Placa, chefe = "FormigaRainha", menosFisico = .1f },
        new ItemDeHeroi { id = Machado, nome = "Machado de Lenha", lugar = LugarDoItem.Arma, pede = (Maestria.Machado, 3), chefe = "Ent", especial = "50% mais dano em plantas e feras." },
        new ItemDeHeroi { id = "escudo_ferro", nome = "Escudo de Ferro", lugar = LugarDoItem.Escudo, pede = (Maestria.Escudo, 3), chefe = "RainhaAmazona", bloqueio = .25f },
        // Fora dos sets.
        new ItemDeHeroi { id = Mascara, nome = "Máscara de Osso", lugar = LugarDoItem.Elmo, roupa = Couro, chefe = "Ent", especial = "Inimigos perto causam 15% menos dano." },
        new ItemDeHeroi { id = Chapeu, nome = "Chapéu de Mago", lugar = LugarDoItem.Elmo, roupa = TipoDeRoupa.Tecido, pede = (Maestria.Magia, 3), chefe = "CurupiraAnciao", dano = .15f }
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

    /// <summary>Põe no herói um item que está na mochila; o que estava no lugar volta para ela. Falso se ele não consegue usar.</summary>
    public static bool Equipar(DadosSlotSave dados, string id, string heroi)
    {
        ItemGuardado item = dados.itensDeHeroi.FirstOrDefault(i => i.id == id && i.heroi == "");
        if (item == null || !PodeUsar(heroi, id)) return false;
        Guardar(dados, heroi, Do(id).lugar);
        item.heroi = heroi;
        return true;
    }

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
            if (i.id == Machado) b.contraFeras += DanoDoMachado;
            if (i.id == Mascara) b.menosDosPertos += MenosComMascara;
            if (i.id == Espada) b.acertaDois = true;
        }
        return b;
    }

    /// <summary>5% a mais por ponto de maestria acima do que o item pede.</summary>
    public static float Sobra(string heroi, ItemDeHeroi item) => item.pede is { } p ? PorPontoAMais * Mathf.Max(0, Fichas[heroi].maestrias[p.qual] - p.minimo) : 0f;

    public static bool PlantaOuFera(UnidadeController u) => u is MobEnt or MobEspantalho or MobRato or MobLobo or MobLoboAlfa or MobTigre or MobJavali or MobAranha or MobFormiga or MobVespa or MobSapo
        or MobMorsa or MobMorsaAlmirante or MobMamute or MobMamuteCerco or MobSerpente or MobSerpenteAncia or MobYeti or MobCao or MobMorcego or MobSalamandra or MobTartaruga or MobEscaravelho or MobEscorpiao
        or MobVerme or MobAbutre or MobLobisomem or MobCapelobo or MobCapeloboAnciao or MobMula or MobNaga or MobReiRato or MobFormigaRainha
        or MobJavaliGuerra or MobRainhaVespa or MobSapoBoi or MobTigreFantasma;

    /// <summary>Quanto muda o dano de um golpe, visto quem bate e quem leva.</summary>
    public static float NoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        if (autor.faccao == Faccao.Jogador)
        {
            BonusDoSet b = Bonus(autor);
            return 1f + b.dano + (PlantaOuFera(alvo) ? b.contraFeras : 0f);
        }
        return 1f - Combinacoes.Vizinhos(autor.transform.position, RaioDaMascara, Faccao.Jogador).Select(v => Bonus(v).menosDosPertos).DefaultIfEmpty(0f).Max();
    }

    /// <summary>Quanto passa do dano físico, de perto ou de longe.</summary>
    public static float DanoFisicoNo(UnidadeController u) => 1f - Bonus(u).menosFisico;

    /// <summary>A chance de o escudo parar um golpe ou tiro.</summary>
    public static float ChanceDeBloquear(UnidadeController u) => Bonus(u).bloqueio;

    /// <summary>Vida e passo a mais, uma vez só, quando ele entra na batalha.</summary>
    public static void Vestir(UnidadeController u)
    {
        u.vidaMaxima = Mathf.RoundToInt(u.vidaMaxima * (1f + Bonus(u).vida));
        u.GetComponent<MovimentoUnidade>().velocidade *= 1f + Bonus(u).passo;
    }

    /// <summary>A espada corta também o inimigo mais perto do alvo.</summary>
    public static void AoPegar(UnidadeController autor, UnidadeController alvo)
    {
        if (!Bonus(autor).acertaDois) return;
        UnidadeController outro = Combinacoes.Vizinhos(alvo.transform.position, RaioDaEspada, Faccao.Inimigo).Where(v => v != alvo && autor.Alcanca(v)).OrderBy(v => Vector2.Distance(v.transform.position, alvo.transform.position)).FirstOrDefault();
        if (outro == null) return;
        int dano = autor.GetDanoAtaque();
        ServicoAplicacaoDano.Aplicar(outro, outro.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico, false), dispararProcsRunaBestiario: true);
    }
}
