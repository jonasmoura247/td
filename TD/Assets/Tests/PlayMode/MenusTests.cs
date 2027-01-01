using System.Collections;
using System.Collections.Generic;
using System.IO;
using System.Linq;
using System.Reflection;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UI;

/// <summary>Protege os menus novos clicando neles nas cenas de verdade, com um arquivo de save só do teste.</summary>
public class MenusTests
{
    private const BindingFlags Privado = BindingFlags.NonPublic | BindingFlags.Instance;
    private const string Adaga = "Adaga Enferrujada";
    private int _slotDaPessoa;
    private float _volumeDaPessoa;
    private readonly List<string> _faltas = new List<string>();

    private static SaveSlotManager Saves => SaveSlotManager.Instance;
    private static DadosSlotSave Dados => PerfilJogadorAtivo.Dados;
    private static string Arquivo => Path.Combine(Application.temporaryCachePath, "menus_teste.json");

    private void AoLogar(string texto, string _, LogType tipo) { if (tipo == LogType.Exception || (tipo == LogType.Error && texto.StartsWith("[TelaPixel]"))) _faltas.Add(texto); }

    [SetUp]
    public void Preparar()
    {
        LogAssert.ignoreFailingMessages = true;
        (_slotDaPessoa, _volumeDaPessoa) = (PlayerPrefs.GetInt("TD_UltimoSlotJogado", -1), OpcoesDoJogo.Volume);
        Application.logMessageReceived += AoLogar;
        _faltas.Clear();
        SaveSlotManager.GarantirExistencia();
        typeof(SaveSlotManager).GetField("caminhoSave", Privado).SetValue(Saves, Arquivo);
        typeof(SaveSlotManager).GetField("slots", Privado).SetValue(Saves, Enumerable.Range(0, 4).Select(i => new DadosSlotSave { indiceSlot = i }).ToArray());
        typeof(SaveSlotManager).GetField("slotAtivo", Privado).SetValue(Saves, -1);
        PerfilJogadorAtivo.LimparPerfil();
        PlayerPrefs.DeleteKey("TD_UltimoSlotJogado");
    }

    [TearDown]
    public void Limpar()
    {
        Application.logMessageReceived -= AoLogar;
        if (Saves != null) foreach (DadosSlotSave s in Saves.GetSlots()) if (!string.IsNullOrEmpty(s.uuid)) File.Delete(Path.Combine(Application.persistentDataPath, $"inventario_{s.uuid}.json"));
        File.Delete(Arquivo);
        PlayerPrefs.SetInt("TD_UltimoSlotJogado", _slotDaPessoa);
        OpcoesDoJogo.Volume = _volumeDaPessoa;
        Time.timeScale = 1f;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
        CollectionAssert.IsEmpty(_faltas);
    }

    private static IEnumerator Abrir(string cena)
    {
        SceneManager.LoadScene(cena);
        for (int i = 0; i < 4; i++) yield return null;
    }

    private static DadosSlotSave Jornada(TipoRaca raca, int slot = 0, int exp = 0)
    {
        var d = new DadosSlotSave(slot, raca, GeneroChefe.Masculino);
        d.AdicionarExpPermanenteRaca(raca, exp);
        ((DadosSlotSave[])typeof(SaveSlotManager).GetField("slots", Privado).GetValue(Saves))[slot] = d;
        typeof(SaveSlotManager).GetField("slotAtivo", Privado).SetValue(Saves, slot);
        PerfilJogadorAtivo.DefinirPerfil(d);
        return d;
    }

    private static Button Botao(string nome) => Object.FindObjectsByType<Button>(FindObjectsSortMode.None).FirstOrDefault(b => b.name == nome);
    private static bool Mostra(string trecho) => Object.FindObjectsByType<Text>(FindObjectsSortMode.None).Any(t => t.text.Contains(trecho));

    /// <summary>Clica como o mouse: o botão precisa existir, estar ligado e ser o primeiro que o ponteiro acha ali.</summary>
    private static IEnumerator Clicar(string nome)
    {
        yield return null;
        Button b = Botao(nome);
        Assert.IsNotNull(b, "sem botao " + nome);
        Assert.IsTrue(b.interactable, nome + " desligado");
        var cantos = new Vector3[4];
        ((RectTransform)b.transform).GetWorldCorners(cantos);
        var achados = new List<RaycastResult>();
        EventSystem.current.RaycastAll(new PointerEventData(EventSystem.current) { position = (cantos[0] + cantos[2]) / 2f }, achados);
        Assert.IsTrue(achados.Count > 0 && achados[0].gameObject.transform.IsChildOf(b.transform), nome + " coberto por " + achados.Select(a => a.gameObject.name).FirstOrDefault());
        b.onClick.Invoke();
        yield return null;
        while (Transicao.Ativa) yield return null;
        yield return null;
        yield return null;
    }

    [UnityTest]
    public IEnumerator Should_CreateJourney_FromTitleToLobby([Values] TipoRaca raca)
    {
        yield return Abrir("SelecaoSlots");
        Assert.IsNull(Botao("Continuar"), "sem jornada nao ha o que continuar");
        yield return Clicar("Jogar");
        yield return Clicar("Jornada3");
        if (raca != TipoRaca.Goblin) yield return Clicar("Raca" + raca);
        Assert.AreEqual(raca == TipoRaca.Elfo ? 3 : 4, RacasDoMenu.De(raca).tropas.Length);
        Assert.IsTrue(Mostra(RacasDoMenu.De(raca).descricao));
        Assert.IsNull(Botao("Chefe homem"), "homem ou mulher sai por sorteio, nao se escolhe");
        Assert.IsNull(Botao("Chefe mulher"));
        foreach (var t in RacasDoMenu.De(raca).tropas)
        {
            string[] vistos = Enumerable.Range(0, 6).Select(v => MenuInicio.QuemAparece(t.criatura, v * 3.1f + 1f)).ToArray();
            CollectionAssert.AreEqual(new[] { t.criatura, t.criatura + "Feminina" }, vistos.Take(2));
            CollectionAssert.AreEqual(vistos.Take(2), vistos.Skip(4));
            foreach (string v in vistos) Assert.IsTrue(Folha.Abrir("cria").Achar(v + "_0", out _, out _), v + " sem desenho");
        }
        yield return Clicar("Começar com os " + RacasDoMenu.De(raca).nome.ToLowerInvariant());
        Assert.AreEqual(Saves.ObterCenaLobby(raca), SceneManager.GetActiveScene().name);
        Assert.IsFalse(Saves.SlotVazio(2));
        Assert.AreEqual(raca, Dados.raca);

        foreach (string janela in new[] { "Talentos", "Mercenários", "Relíquias", "Inventário", "Bestiário", "Estatísticas" })
        {
            yield return Clicar(janela);
            Assert.IsTrue(Object.FindFirstObjectByType<MenuLobby>().JanelaAberta, janela);
            Assert.IsNotNull(EventSystem.current.currentSelectedGameObject, "teclado sem foco em " + janela);
            yield return Clicar("Fechar");
            Assert.AreEqual(janela, EventSystem.current.currentSelectedGameObject.name, "o foco volta para o menu");
        }
        yield return Clicar("Trocar jornada");
        Assert.IsTrue(Mostra("Escolha uma jornada"), "pula o titulo");
        Assert.IsFalse(PerfilJogadorAtivo.TemPerfilAtivo);
    }

    [UnityTest]
    public IEnumerator Should_ContinueLastJourney_AndDeleteOnlyAfterConfirming()
    {
        Jornada(TipoRaca.Humano, 1);
        yield return Abrir("SelecaoSlots");
        yield return Clicar("Jogar");
        Assert.IsNull(Botao("Excluir"), "so aparece com uma jornada escolhida");
        yield return Clicar("Jornada2");
        yield return Clicar("Excluir");
        yield return Clicar("Cancelar");
        Assert.IsFalse(Saves.SlotVazio(1));
        yield return Clicar("Voltar");
        yield return Clicar("Continuar");
        Assert.AreEqual("LobbyHumano", SceneManager.GetActiveScene().name);
        yield return Clicar("Trocar jornada");
        yield return Clicar("Jornada2");
        yield return Clicar("Excluir");
        yield return Clicar("Excluir de vez");
        Assert.IsTrue(Saves.SlotVazio(1));
        Assert.IsNull(Botao("Excluir"));
    }

    [UnityTest]
    public IEnumerator Should_ChangeVolume_AndRememberIt()
    {
        OpcoesDoJogo.Volume = .1f;
        yield return Abrir("SelecaoSlots");
        yield return Clicar("Opções");
        yield return Clicar("-");
        Assert.AreEqual(0f, AudioListener.volume, .001f);
        Assert.IsFalse(Botao("-").interactable, "no zero nao desce mais");
        yield return Clicar("+");
        Assert.AreEqual(.1f, PlayerPrefs.GetFloat("TD_Volume"), .001f);
    }

    [UnityTest]
    public IEnumerator Should_LearnSwapAndUndoTalents()
    {
        Jornada(TipoRaca.Goblin, 0, 100000);
        yield return Abrir("LobbyGoblin");
        int total = Dados.ObterNivelRaca(TipoRaca.Goblin) / 2;
        yield return Clicar("Talentos");
        foreach (Image casa in Object.FindObjectsByType<Image>(FindObjectsSortMode.None).Where(x => x.name.StartsWith("Talento_")))
        {
            var icone = (RectTransform)casa.transform.Find("Icone");
            Assert.Less(Vector2.Distance(icone.TransformPoint(icone.rect.center), casa.rectTransform.TransformPoint(casa.rectTransform.rect.center)), .01f, casa.name + " torto");
        }
        yield return Clicar("Talento_gob_empurra");
        Assert.IsFalse(Botao("Aprender").interactable);
        Assert.IsTrue(Mostra("Falta aprender Bando"));
        yield return Clicar("Talento_gob_bando");
        yield return Clicar("Aprender");
        yield return Clicar("Talento_gob_empurra");
        yield return Clicar("Aprender");
        CollectionAssert.AreEqual(new[] { "gob_bando", "gob_empurra" }, Dados.talentos.nosDesbloqueados);
        Assert.AreEqual(total - 2, Dados.talentos.pontosDisponiveis);
        yield return Clicar("Talento_gob_p_bombas");
        Assert.IsNull(Botao("Aprender"), "poder nao se aprende com ponto");
        Assert.IsTrue(Mostra("Na batalha"));
        yield return Clicar("Talento_gob_bando");
        yield return Clicar("Desfazer");
        Assert.IsEmpty(Dados.talentos.nosDesbloqueados);
        Assert.AreEqual(total, Dados.talentos.pontosDisponiveis);
    }

    [UnityTest]
    public IEnumerator Should_BlockTalents_WhenLevelIsTooLow()
    {
        Jornada(TipoRaca.Goblin);
        yield return Abrir("LobbyGoblin");
        yield return Clicar("Talentos");
        Assert.IsFalse(Botao("Aprender").interactable);
        Assert.IsTrue(Mostra("Precisa do nível 2"));
        Assert.IsTrue(Mostra("Nível 3") && Mostra("Nível 9"), "os poderes dizem em que nivel abrem");
        Assert.IsFalse(Mostra("Na batalha"));
    }

    [UnityTest]
    public IEnumerator Should_EquipAndStoreRelics()
    {
        DadosSlotSave d = Jornada(TipoRaca.Elfo);
        d.reliquiasPossuidas.Add(ReliquiaIds.OlhoQueNadaVe);
        yield return Abrir("LobbyElfo");
        yield return Clicar("Relíquias");
        Assert.IsTrue(Mostra("Vença uma fase com ela"), "a descricao so abre depois de vencer com a reliquia");
        yield return Clicar("Levar para a partida");
        Assert.AreEqual(ReliquiaIds.OlhoQueNadaVe, Dados.reliquiasPorSlot[0]);
        yield return Clicar("Guardar");
        Assert.AreEqual("", Dados.reliquiasPorSlot[0]);
    }

    [UnityTest]
    public IEnumerator Should_ShowEveryRelic_AndWhereMissingOnesComeFrom()
    {
        DadosSlotSave d = Jornada(TipoRaca.Goblin);
        d.reliquiasPossuidas.Add("reliquia_uivo");
        yield return Abrir("LobbyGoblin");
        yield return Clicar("Relíquias");
        Assert.IsTrue(Mostra("de 72"));
        Rect Lugar(Component c) { var q = new Vector3[4]; ((RectTransform)c.transform).GetWorldCorners(q); return new Rect(q[0], q[2] - q[0]); }
        Rect conta = Lugar(Object.FindObjectsByType<Text>(FindObjectsSortMode.None).First(t => t.text.Contains("de 72")).transform.parent);
        foreach (string aba in new[] { "Tendas", "Natural", "Gelo", "Magma", "Deserto", "Sombria" })
            Assert.IsFalse(Lugar(Object.FindObjectsByType<Button>(FindObjectsSortMode.None).First(b => b.name == aba)).Overlaps(conta), "a conta cobre a aba " + aba);
        foreach (string aba in new[] { "Tendas", "Natural", "Magma", "Deserto", "Sombria", "Gelo" })
        {
            if (aba != "Tendas") yield return Clicar(aba);
            Assert.AreEqual(12, Object.FindObjectsByType<Button>(FindObjectsSortMode.None).Count(b => b.name.StartsWith("Reliquia_")), aba);
        }
        Assert.IsTrue(Mostra("Uivo preso"), "comeca pela que ele tem");
        yield return Clicar("Reliquia_reliquia_sopro");
        Assert.IsTrue(Mostra("???") && Mostra("Dragão de Gelo"));
        Assert.IsFalse(Mostra("Sopro engarrafado"), "o nome so depois de achar");
        Assert.IsNull(Botao("Levar para a partida"));
        yield return Clicar("Natural");
        yield return Clicar("Reliquia_reliquia_coroa");
        Assert.IsTrue(Mostra("Rei Rato"));
        yield return Clicar("Reliquia_reliquia_clava");
        Assert.IsTrue(Mostra("Ogro"));
        Assert.IsFalse(Mostra("ainda não chegou"));
        yield return Clicar("Tendas");
        yield return Clicar("Reliquia_reliquia_moeda");
        Assert.IsTrue(Mostra("Vendida nas tendas"));
    }

    [UnityTest]
    public IEnumerator Should_NotTakeSixthRelic()
    {
        DadosSlotSave d = Jornada(TipoRaca.Goblin);
        string[] cinco = { "uivo", "saco", "pena", "escama", "veu" };
        d.reliquiasPossuidas.AddRange(cinco.Append("marfim").Select(i => "reliquia_" + i));
        d.reliquiasPorSlot = cinco.Select(i => "reliquia_" + i).ToArray();
        yield return Abrir("LobbyGoblin");
        yield return Clicar("Relíquias");
        yield return Clicar("Gelo");
        yield return Clicar("Reliquia_reliquia_marfim");
        Assert.IsFalse(Botao("Já leva cinco").interactable);
        yield return Clicar("Posta_reliquia_veu");
        yield return Clicar("Guardar");
        yield return Clicar("Reliquia_reliquia_marfim");
        yield return Clicar("Levar para a partida");
        Assert.AreEqual("reliquia_marfim", Dados.reliquiasPorSlot[4]);
    }

    [UnityTest]
    public IEnumerator Should_ThrowItemAway_OnlyOnSecondClick()
    {
        Jornada(TipoRaca.Goblin);
        yield return Abrir("LobbyGoblin");
        LootManager.Instance.AdicionarItem(Adaga, null, 2);
        yield return Clicar("Inventário");
        yield return Clicar("Jogar fora");
        Assert.IsTrue(LootManager.Instance.PossuiItem(Adaga, 2));
        yield return Clicar("Jogar fora mesmo");
        Assert.IsFalse(LootManager.Instance.PossuiItem(Adaga, 2));
        Assert.IsTrue(LootManager.Instance.PossuiItem(Adaga, 1));
        Assert.IsNotNull(Botao("Jogar fora"), "pede certeza de novo");
    }

    [UnityTest]
    public IEnumerator Should_EquipAndRemoveRune()
    {
        const string runa = "toque_venenoso", lobo = "mob_lobo";
        DadosSlotSave d = Jornada(TipoRaca.Goblin);
        d.bestiario.runasGuardadas.Add(runa);
        d.ouro = 1000;
        BestiarioRegras.ObterOuCriarProgresso(d.bestiario, lobo).mortes = 900;
        yield return Abrir("LobbyGoblin");
        yield return Clicar("Bestiário");
        Assert.IsTrue(Botao("Runa_" + runa).interactable);
        Assert.IsFalse(Botao("Runa_runa_eco_guerreiro").interactable, "essa ainda nao caiu de nenhum chefe");
        yield return Clicar("Runas");
        Assert.IsTrue(Mostra("Guardadas: 1"));
        yield return Clicar("Criaturas");
        foreach (var (aba, quantas) in new[] { ("Natural", 22), ("Deserto", 22), ("Sombria", 22), ("Magma", 22) })
        {
            yield return Clicar(aba);
            Assert.AreEqual(quantas, Object.FindObjectsByType<UnityEngine.UI.Button>(FindObjectsSortMode.None).Count(b => b.name.StartsWith("Bicho_")), aba);
        }
        yield return Clicar("Bicho_mob_orc");
        Assert.IsTrue(Mostra("Desconhecida"), "nunca derrotado");
        yield return Clicar("Gelo");
        yield return Clicar("Bicho_" + lobo);
        yield return Clicar("Runa_" + runa);
        Assert.IsEmpty(BestiarioRegras.RunasNaCriatura(Dados.bestiario, lobo), "o primeiro clique so explica");
        Assert.IsTrue(Mostra("envenenar"));
        yield return Clicar("Runa_" + runa);
        CollectionAssert.AreEqual(new[] { runa }, BestiarioRegras.RunasNaCriatura(Dados.bestiario, lobo));
        yield return Clicar("Runa_" + runa);
        Assert.AreEqual(1000, Dados.ouro, "o primeiro clique so avisa o preco");
        yield return Clicar("Runa_" + runa);
        Assert.IsEmpty(BestiarioRegras.RunasNaCriatura(Dados.bestiario, lobo));
        Assert.AreEqual(900, Dados.ouro);
    }

    [UnityTest]
    public IEnumerator Should_OpenOnlyReachedPhases_AndStartBattle()
    {
        DadosSlotSave d = Jornada(TipoRaca.Humano);
        d.progressaoFases.RegistrarVitoria("natural_1");
        yield return Abrir("LobbyHumano");
        yield return Clicar("Batalhar");
        Assert.AreEqual("Mapa_Natural", SceneManager.GetActiveScene().name);
        Assert.IsTrue(Mostra("1 vencida"));
        Assert.IsNotNull(Botao("Fase1"), "da para repetir a vencida");
        for (int i = 3; i <= 10; i++) Assert.IsNull(Botao("Fase" + i), "fase " + i + " trancada");
        yield return Clicar("Fase2");
        yield return Clicar("Começar a batalha");
        Assert.AreEqual("Mapa_1", SceneManager.GetActiveScene().name);
        Assert.AreEqual("natural_2", FaseIdentificacao.FaseAtualId);
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        string[] Simbolos(string campo) => ((GameObject[])typeof(WaveManager).GetField(campo, Privado).GetValue(ondas)).Select(p => TelaPixel.SimboloDe(p.name)).ToArray();
        CollectionAssert.AreEqual(new[] { "Rato", "Formiga", "Vespa", "Javali" }, Simbolos("monstros"), "so quem mora no mundo natural");
        CollectionAssert.AreEqual(new[] { "FormigaRainha", "JavaliGuerra", "RainhaVespa" }, Simbolos("chefesMonstros"), "tres por fase, com um novo em cada uma");
    }

    [UnityTest]
    public IEnumerator Should_OpenNextWorld_OnlyAfterBeatingPhase10([Values(1, 2, 3, 4)] int mundo)
    {
        string[] abas = { "Natural", "Gelo", "Magma", "Deserto", "Floresta Sombria" };
        DadosSlotSave d = Jornada(TipoRaca.Elfo);
        for (int m = 0; m < mundo; m++)
            for (int i = 1; i <= (m == mundo - 1 ? 9 : 10); i++) d.progressaoFases.RegistrarVitoria($"{MenuMapa.Ids[m]}_{i}");
        yield return Abrir("Mapa_Natural");
        Assert.IsNull(Botao(abas[mundo]), "trancado enquanto falta a fase 10 do mundo anterior");
        d.progressaoFases.RegistrarVitoria($"{MenuMapa.Ids[mundo - 1]}_10");
        yield return Abrir("Mapa_Natural");
        Assert.IsFalse(Botao(abas[mundo]).enabled, "abre direto no mundo novo");
        Assert.AreEqual(mundo + 1, Object.FindFirstObjectByType<BandeiraFaseController>().MundoId, "a tenda e deste mundo");
        for (int i = mundo + 1; i < 5; i++) Assert.IsNull(Botao(abas[i]), abas[i] + " trancado");
        for (int i = 2; i <= 10; i++) Assert.IsNull(Botao("Fase" + i), "fase " + i + " trancada");
        yield return Clicar("Natural");
        Assert.IsTrue(Mostra("10 vencida"), "da para voltar ao primeiro mundo");
        yield return Clicar(abas[mundo]);
        yield return Clicar("Fase1");
        Assert.IsTrue(Mostra("Fase 1: " + abas[mundo]));
        yield return Clicar("Começar a batalha");
        Assert.AreEqual(MenuMapa.Ids[mundo] + "_1", FaseIdentificacao.FaseAtualId);
        Assert.AreEqual(MenuMapa.Ids[mundo] + "_1(Clone)", Object.FindFirstObjectByType<MapaDaFase>().name.Replace(" (Clone)", "(Clone)"), "entra no mapa certo");
    }

    [UnityTest]
    public IEnumerator Should_HireHeroAndBuyRelic_InTent()
    {
        Jornada(TipoRaca.Goblin).uuid = "tenda_mista_1"; // o tipo da tenda sai deste código: fixo, a tenda tem sempre herói e relíquia
        yield return Abrir("LobbyGoblin");
        yield return Clicar("Batalhar");
        yield return Clicar("Tenda");
        int antes = Dados.reliquiasPossuidas.Count;
        yield return Clicar("Contratar_" + HeroiIds.Pirata);
        Assert.AreEqual(3, HeroisManager.Instance.GetContrato(HeroiIds.Pirata).fasesRestantes);
        Assert.IsNull(Botao("Contratar_" + HeroiIds.Pirata), "um contrato por tenda");
        Button Reliquia() => Object.FindObjectsByType<Button>(FindObjectsSortMode.None).First(b => b.name.StartsWith("Comprar_"));
        Assert.IsFalse(Reliquia().interactable, "sem ouro nao compra");
        Dados.ouro = 5000;
        yield return Clicar("Sair da tenda");
        yield return Clicar("Tenda");
        int preco = int.Parse(Reliquia().GetComponentInChildren<Text>().text.Split(' ')[^1]);
        yield return Clicar(Reliquia().name);
        Assert.AreEqual(5000 - preco, Dados.ouro);
        Assert.AreEqual(antes + 1, Dados.reliquiasPossuidas.Count);
        yield return Clicar("Sair da tenda");
        yield return null;
        Assert.IsNull(Botao("Tenda"), "tenda resolvida some");
        yield return Clicar("Voltar ao lobby");
        Dados.itensDeHeroi = new[] { ItensDeHeroi.Espada, ItensDeHeroi.Chapeu, ItensDeHeroi.Elmo }.Select(i => new ItemGuardado { id = i }).ToList();
        yield return Clicar("Mercenários");
        Assert.IsTrue(Mostra(">1 de 3<"));
        string Status(string nome) => System.Text.RegularExpressions.Regex.Replace(GameObject.Find("Status_" + nome).GetComponent<Text>().text, "<.*?>", "");
        Assert.AreEqual("20", Status("Dano"));
        yield return Clicar("Item_" + ItensDeHeroi.Espada);
        Assert.AreEqual("20 > 23", Status("Dano"), "mostra antes de usar");
        yield return Clicar("Usar");
        Assert.AreEqual("20 > 23", Status("Dano"), "sem nada > com o set");
        Assert.AreEqual(ItensDeHeroi.Espada, ItensDeHeroi.De(Dados, HeroiIds.Pirata, LugarDoItem.Arma));
        Assert.IsNull(Botao("Item_" + ItensDeHeroi.Espada), "saiu da mochila");
        yield return Clicar("Item_" + ItensDeHeroi.Chapeu);
        Assert.IsNull(Botao("Usar"), "o Pirata nao usa chapeu de mago");
        Assert.IsTrue(Mostra("O Pirata não consegue usar isto."));
        yield return Clicar("Leva_Arma");
        yield return Clicar("Tirar");
        Assert.IsNotNull(Botao("Item_" + ItensDeHeroi.Espada), "voltou para a mochila");
    }

    [UnityTest]
    public IEnumerator Should_CountStatistics_InTheRightJourney()
    {
        Jornada(TipoRaca.Goblin, 0).estatisticas.globais.totalVitorias = 1234;
        yield return Abrir("LobbyGoblin");
        Assert.AreEqual(1234, EstatisticasManager.Instance.ObterDados().globais.totalVitorias, "o contador existe ja no lobby");
        yield return Clicar("Estatísticas");
        Assert.IsTrue(Mostra("1.234"));
        Jornada(TipoRaca.Goblin, 1);
        yield return Abrir("LobbyGoblin");
        Assert.AreNotEqual(1234, EstatisticasManager.Instance.ObterDados().globais.totalVitorias, "trocar de jornada nao leva os numeros da outra");
    }

    [UnityTest]
    public IEnumerator Should_KeepChiefMoving([Values] TipoRaca raca)
    {
        Jornada(raca);
        yield return Abrir(Saves.ObterCenaLobby(raca));
        var salao = Object.FindFirstObjectByType<SalaoVivo>();
        var vistos = new HashSet<string>();
        for (float t = Time.time + 3f; Time.time < t;) { vistos.Add(salao.QuadroAtual); yield return null; }
        Assert.GreaterOrEqual(vistos.Count, 3, string.Join(",", vistos));
    }
}
