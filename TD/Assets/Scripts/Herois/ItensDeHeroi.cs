using System;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

public enum LugarDoItem { Arma, Cabeca, Corpo, Amuleto }

/// <summary>Um item que o jogador tem. Sem herói, está na mochila.</summary>
[Serializable]
public class ItemGuardado
{
    public string id;
    public string heroi = "";
}

/// <summary>Os itens dos heróis: o que existe, quem usa e o que cada um muda na luta.</summary>
public static class ItensDeHeroi
{
    public const string Espada = "espada_capitao", Machado = "machado_lenha", Elmo = "elmo_ferro", Mascara = "mascara_osso";
    public const float DanoDoMachado = .5f, MenosComElmo = .2f, MenosComMascara = .15f;
    private const float RaioDaEspada = 2.5f, RaioDaMascara = 5f;

    public static readonly (string id, string nome, string texto, LugarDoItem lugar)[] Todos =
    {
        (Espada, "Espada do Capitão", "Cada golpe acerta 2 inimigos.", LugarDoItem.Arma),
        (Machado, "Machado de Lenha", "50% mais dano em plantas e feras.", LugarDoItem.Arma),
        (Elmo, "Elmo de Ferro", "O herói leva 20% menos dano físico.", LugarDoItem.Cabeca),
        (Mascara, "Máscara de Osso", "Inimigos perto do herói causam 15% menos dano.", LugarDoItem.Cabeca)
    };

    public static LugarDoItem LugarDe(string id) => Todos.First(t => t.id == id).lugar;

    // ─── Mochila ───

    /// <summary>O que este herói leva neste lugar, ou null.</summary>
    public static string De(DadosSlotSave dados, string heroi, LugarDoItem lugar) =>
        dados?.itensDeHeroi?.FirstOrDefault(i => i.heroi == heroi && LugarDe(i.id) == lugar)?.id;

    /// <summary>Põe no herói um item que está na mochila; o que estava no lugar volta para ela.</summary>
    public static bool Equipar(DadosSlotSave dados, string id, string heroi)
    {
        ItemGuardado item = dados.itensDeHeroi.FirstOrDefault(i => i.id == id && i.heroi == "");
        if (item == null || string.IsNullOrEmpty(heroi)) return false;
        Guardar(dados, heroi, LugarDe(id));
        item.heroi = heroi;
        return true;
    }

    public static void Guardar(DadosSlotSave dados, string heroi, LugarDoItem? lugar = null)
    {
        foreach (ItemGuardado i in dados.itensDeHeroi ??= new List<ItemGuardado>())
            if (i.heroi == heroi && (lugar == null || LugarDe(i.id) == lugar)) i.heroi = "";
    }

    // ─── Na luta ───

    private static bool Usa(UnidadeController u, string id) =>
        u is HeroiPirataController && u.faccao == Faccao.Jogador && PerfilJogadorAtivo.TemPerfilAtivo && De(PerfilJogadorAtivo.Dados, HeroiIds.Pirata, LugarDe(id)) == id;

    public static bool PlantaOuFera(UnidadeController u) => u is MobEnt or MobEspantalho or MobRato or MobLobo or MobLoboAlfa or MobTigre or MobJavali or MobAranha or MobFormiga or MobVespa or MobSapo
        or MobMorsa or MobMorsaAlmirante or MobMamute or MobMamuteCerco or MobSerpente or MobSerpenteAncia or MobYeti or MobCao or MobMorcego or MobSalamandra or MobTartaruga or MobEscaravelho or MobEscorpiao
        or MobVerme or MobAbutre or MobLobisomem or MobCapelobo or MobCapeloboAnciao or MobMula or MobNaga;

    /// <summary>Quanto muda o dano de um golpe, visto quem bate e quem leva.</summary>
    public static float NoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        if (autor.faccao == Faccao.Jogador) return PlantaOuFera(alvo) && Usa(autor, Machado) ? 1f + DanoDoMachado : 1f;
        return Combinacoes.Vizinhos(autor.transform.position, RaioDaMascara, Faccao.Jogador).Any(v => Usa(v, Mascara)) ? 1f - MenosComMascara : 1f;
    }

    /// <summary>Quanto passa do dano físico, de perto ou de longe.</summary>
    public static float DanoFisicoNo(UnidadeController u) => Usa(u, Elmo) ? 1f - MenosComElmo : 1f;

    /// <summary>A espada corta também o inimigo mais perto do alvo.</summary>
    public static void AoPegar(UnidadeController autor, UnidadeController alvo)
    {
        if (!Usa(autor, Espada)) return;
        UnidadeController outro = Combinacoes.Vizinhos(alvo.transform.position, RaioDaEspada, Faccao.Inimigo).Where(v => v != alvo).OrderBy(v => Vector2.Distance(v.transform.position, alvo.transform.position)).FirstOrDefault();
        if (outro == null) return;
        int dano = autor.GetDanoAtaque();
        ServicoAplicacaoDano.Aplicar(outro, outro.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico, false), dispararProcsRunaBestiario: true);
    }
}
