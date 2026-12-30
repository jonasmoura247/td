using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UI;

/// <summary>Protege a HUD da batalha rodando no Mapa_1 de verdade, com as 4 raças.</summary>
public class HudPartidaTests
{
    private HudPartida _hud;
    private WaveManager _ondas;

    private IEnumerator Abrir(TipoRaca raca, int ouro = 100, DadosSlotSave perfil = null)
    {
        LogAssert.ignoreFailingMessages = true; // avisos antigos do mapa não são assunto destes testes
        PerfilJogadorAtivo.DefinirPerfil(perfil ?? new DadosSlotSave { ocupado = true, raca = raca });
        yield return UnityEditor.SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", new LoadSceneParameters(LoadSceneMode.Single));
        yield return null;
        yield return null;
        _hud = Object.FindFirstObjectByType<HudPartida>();
        _ondas = Object.FindFirstObjectByType<WaveManager>();
        OuroManager.Instance.SetOuro(ouro);
        yield return null;
    }

    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private Button Botao(string nome) => _hud.GetComponentsInChildren<Button>(true).First(b => b.name == nome);
    private bool Mostra(string texto) => _hud.GetComponentsInChildren<Text>().Any(t => t.text == texto);
    private static int Ouro => OuroManager.Instance.GetOuro();

    [UnityTest]
    public IEnumerator Should_ShowNotice_BelowTopBar()
    {
        yield return Abrir(TipoRaca.Goblin);
        NotificacaoToastUI.Instance.Mostrar("Você descobriu a criatura: Duende Ladrão-Mor!");
        yield return new WaitForSecondsRealtime(0.5f);
        var aviso = new Vector3[4];
        var barra = new Vector3[4];
        ((RectTransform)NotificacaoToastUI.Instance.transform).GetWorldCorners(aviso);
        ((RectTransform)Botao("BotaoPausa").transform).GetWorldCorners(barra);
        Assert.Less(aviso[1].y, barra[0].y, "nao cobre a barra de cima");
        Assert.Greater(aviso[0].y, Screen.height * 0.6f, "e fica longe do meio da tela");
        var texto = NotificacaoToastUI.Instance.GetComponentsInChildren<ILayoutElement>().First(l => l is Component c && c.name != NotificacaoToastUI.Instance.name);
        Assert.LessOrEqual(texto.preferredWidth, ((RectTransform)NotificacaoToastUI.Instance.transform).rect.width, "a frase cabe na placa");
    }

    [UnityTest]
    public IEnumerator Should_OfferOnlyTroopsThatExist([Values] TipoRaca raca)
    {
        yield return Abrir(raca);
        int tropas = raca == TipoRaca.Elfo ? 2 : 3;
        for (int i = 0; i < 8; i++)
        {
            bool existe = i < 3 + tropas || i >= 6; // 3 torres, as tropas, o mineiro e o lenhador
            Assert.AreEqual(!existe, _hud.Bloqueado(i), "quadrinho " + (i + 1));
        }
        Assert.IsTrue(_hud.GetComponentsInChildren<Image>(true).All(i => i.sprite == null || i.sprite.name.EndsWith("_" + raca.ToString().ToLowerInvariant()) || !i.sprite.name.StartsWith("obra_")), "moldura da raca");
        bool Icone(string nome) => _hud.GetComponentsInChildren<Image>(true).Any(i => i.sprite != null && i.sprite.name == nome + "_46");
        Assert.AreEqual(raca == TipoRaca.Anao, Icone("torre_canhao"), "so o anao tem canhao duplo");
        Assert.AreEqual(raca != TipoRaca.Anao, Icone("torre_besta"));
        foreach (var (dona, simbolo) in new[] { (TipoRaca.Goblin, "torre_veneno"), (TipoRaca.Humano, "torre_raio"), (TipoRaca.Elfo, "torre_gelo"), (TipoRaca.Elfo, "torre_vento"), (TipoRaca.Anao, "torre_oleo") })
            Assert.AreEqual(raca == dona, Icone(simbolo), simbolo + " so da raca dela");
        Botao("Slot3").onClick.Invoke();
        Assert.IsTrue(ServicoColocacaoTorre.Instancia.ModoColocacaoAtivo, "a terceira torre pode ser posta");
        ServicoColocacaoTorre.Instancia.CancelarColocacao();
        Assert.IsTrue(Mostra("Onda 1/8"));
        Assert.IsTrue(Mostra("100"), "ouro");
    }

    [UnityTest]
    public IEnumerator Should_PlaceTroopOnMap_AndMinerSpendsGold()
    {
        yield return Abrir(TipoRaca.Goblin);
        Botao("Slot4").onClick.Invoke();
        Assert.IsTrue(ServicoColocacaoUnidade.Instancia.ModoColocacaoAtivo);
        Assert.AreEqual(3, ServicoColocacaoUnidade.Instancia.IndiceSlotSelecionado);
        Assert.AreEqual(100, Ouro, "so paga ao colocar");
        ServicoColocacaoUnidade.Instancia.CancelarColocacao();

        Botao("Slot7").onClick.Invoke();
        Assert.AreEqual(30, Ouro);
        Assert.IsNotNull(Object.FindFirstObjectByType<MineiroAliadoController>());
        Botao("Slot7").onClick.Invoke();
        Assert.AreEqual(30, Ouro, "sem ouro nao compra nem fica negativo");
        yield return null;
        Assert.IsTrue(Mostra("30"));
    }

    [UnityTest]
    public IEnumerator Should_BuyLumberjack_AndUpgradeWorkers_OnTheirMenu()
    {
        yield return Abrir(TipoRaca.Elfo, 220);
        Botao("Slot7").onClick.Invoke();
        yield return null;
        var elfo = Object.FindFirstObjectByType<MineiroAliadoController>();
        Assert.AreEqual(elfo, HudPartida.MineiroEm(elfo.transform.position));
        _hud.Escolher(elfo);
        Assert.IsTrue(Mostra("Mineiro 1"));
        Assert.IsTrue(Mostra("Traz de 1 a 10 de ouro"));
        Botao("Slot8").onClick.Invoke();
        yield return null;
        MineiroAliadoController lenhador = Object.FindObjectsByType<MineiroAliadoController>(FindObjectsSortMode.None).Single(m => m != elfo);
        Assert.AreEqual(MineiroAliadoController.Trabalho.Madeira, lenhador.Fazendo);
        _hud.Escolher(lenhador);
        Assert.IsTrue(Mostra("Lenhador 1"));
        Assert.IsTrue(Mostra("Traz de 1 a 10 de madeira"));
        _hud.Escolher(elfo);

        int antes = Ouro;
        Botao("MelhorarMineiro").onClick.Invoke();
        Assert.AreEqual((2, antes - ColetaRegras.CustoDaMelhoria), (elfo.Nivel, Ouro));
        Assert.IsTrue(Mostra("Traz de 5 a 15 de ouro"));
        Assert.IsTrue(Mostra("Nível máximo"));
        Assert.IsFalse(elfo.Melhorar(), "nao passa do maximo");
        Assert.AreEqual(antes - ColetaRegras.CustoDaMelhoria, Ouro);
    }

    [UnityTest]
    public IEnumerator Should_ChargeWood_ForSpearAndBow()
    {
        yield return Abrir(TipoRaca.Goblin, 1000);
        OuroLogica madeira = OuroManager.Instance.Madeira;
        Assert.AreEqual(ColetaRegras.MadeiraInicial, madeira.GetOuro());
        var tropas = Object.FindObjectsByType<ControladorHUDColocacaoUnidades>(FindObjectsInactive.Include, FindObjectsSortMode.None).First(c => c.name.EndsWith("Goblin"));
        GameObject[] tipos = tropas.Definicoes.Where(d => d.prefabUnidade != null).Select(d => d.prefabUnidade).Distinct().Take(3).ToArray();
        int lanceiro = System.Array.FindIndex(tipos, t => ColetaRegras.MadeiraPara(t) > 0), outro = System.Array.FindIndex(tipos, t => ColetaRegras.MadeiraPara(t) == 0);
        Assert.GreaterOrEqual(lanceiro, 0, "o lanceiro custa madeira");

        yield return Colocar(4 + outro, Clareira);
        Assert.AreEqual(20, madeira.GetOuro(), "quem nao usa lanca nem arco so custa ouro");
        for (int i = 1; i <= 4; i++)
        {
            yield return Colocar(4 + lanceiro, Clareira + Vector2.right * i);
            Assert.AreEqual(20 - 5 * i, madeira.GetOuro());
        }
        int ouro = Ouro;
        yield return Colocar(4 + lanceiro, Clareira + Vector2.up);
        Assert.AreEqual((ouro, 0), (Ouro, madeira.GetOuro()), "sem madeira nao compra, nao cobra e nao fica negativa");
    }

    [UnityTest]
    public IEnumerator Should_BuyWithDiscountAndExtraTroops_WhenLearned([Values] bool sim)
    {
        var perfil = new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin };
        perfil.NormalizarTalentos();
        if (sim) perfil.talentos.nosDesbloqueados.AddRange(new[] { "gob_bando", "gob_empurra", "gob_correria", "gob_mais_um", "gob_raiva", "gob_horda" });
        try
        {
            HabilidadeDoJogador.SorteFixa = 0f;
            yield return Abrir(TipoRaca.Goblin, 1000, perfil);
            _ondas.enabled = false;
            int cheio = Object.FindObjectsByType<ControladorHUDColocacaoUnidades>(FindObjectsInactive.Include, FindObjectsSortMode.None).First(c => c.name.EndsWith("Goblin")).Definicoes[0].custoOuro;
            int custo = sim ? Mathf.RoundToInt(cheio * .92f) : cheio;
            Assert.IsTrue(Mostra(custo.ToString()), "o quadrinho mostra o preco que cobra");
            PatrulhaUnidade[] antes = Object.FindObjectsByType<PatrulhaUnidade>(FindObjectsSortMode.None);
            yield return Colocar(4, Clareira);
            Assert.AreEqual(1000 - custo, Ouro, "as que vem junto sao de graca");
            UnidadeController[] tropas = Object.FindObjectsByType<PatrulhaUnidade>(FindObjectsSortMode.None).Except(antes).Select(t => t.GetComponent<UnidadeController>()).ToArray();
            Assert.AreEqual(sim ? 3 : 1, tropas.Length);
            Assert.IsTrue(tropas.All(t => t.faccao == Faccao.Jogador && t.GetVidaAtual() == t.vidaMaxima));
            Assert.AreEqual(tropas.Length, tropas.Select(t => (Vector2)t.transform.position).Distinct().Count(), "nenhuma em cima da outra");
        }
        finally { HabilidadeDoJogador.SorteFixa = null; }
    }

    private IEnumerator Colocar(int slot, Vector2 onde)
    {
        Botao("Slot" + slot).onClick.Invoke();
        ServicoColocacaoUnidade.Instancia.TentarConfirmarColocacao(onde);
        ServicoColocacaoUnidade.Instancia.CancelarColocacao();
        yield return null;
        yield return null;
    }

    [UnityTest]
    public IEnumerator Should_PlaceTower_NeverTogetherWithTroop()
    {
        yield return Abrir(TipoRaca.Humano);
        Botao("Slot4").onClick.Invoke();
        Botao("Slot2").onClick.Invoke();
        Assert.IsFalse(ServicoColocacaoUnidade.Instancia.ModoColocacaoAtivo);
        Assert.IsTrue(ServicoColocacaoTorre.Instancia.ModoColocacaoAtivo);
        Assert.AreEqual(1, ServicoColocacaoTorre.Instancia.IndiceSlotSelecionado);
        Botao("Slot4").onClick.Invoke();
        Assert.IsFalse(ServicoColocacaoTorre.Instancia.ModoColocacaoAtivo);
        Assert.IsNull(GameObject.Find("BotaoSeta_HUDSlide"), "aba antiga");
    }

    private static readonly Vector2 Clareira = new Vector2((420f - 960f) / 32f, (540f - 420f) / 32f);

    private IEnumerator Construir(int slot, Vector2 onde)
    {
        Botao("Slot" + slot).onClick.Invoke();
        ServicoColocacaoTorre.Instancia.TentarConfirmarColocacao(onde);
        ServicoColocacaoTorre.Instancia.CancelarColocacao();
        yield return null;
        yield return null;
    }

    [UnityTest]
    public IEnumerator Should_PayForTower_AndRefuseWithoutGoldOrOnTopOfAnother()
    {
        yield return Abrir(TipoRaca.Anao, 130);
        yield return Construir(1, Clareira);
        Assert.AreEqual(70, Ouro);
        yield return Construir(1, Clareira + Vector2.right);
        Assert.AreEqual(70, Ouro, "em cima de outra");
        yield return Construir(2, Clareira + Vector2.right * 4f);
        Assert.AreEqual(70, Ouro, "falta ouro");
        Assert.AreEqual(1, TorresManager.Instancia.TorresRegistadas.Count);
    }

    [UnityTest]
    public IEnumerator Should_UpgradeThreeTimes_ThenSell([Values(1, 2, 3)] int slot)
    {
        yield return Abrir(TipoRaca.Elfo, 1000);
        yield return Construir(slot, Clareira);
        TorreController torre = TorresManager.Instancia.TorresRegistadas[0];
        Assert.AreEqual(torre, HudPartida.TorreEm(Clareira + Vector2.up), "clicar no desenho acha a torre");
        Assert.IsNull(HudPartida.TorreEm(Clareira + Vector2.right * 6f));
        _hud.Escolher(torre);
        float alcance = torre.Alcance;
        for (int n = 0; n < 3; n++)
        {
            int antes = Ouro, custo = torre.CustoDaMelhoria;
            Assert.IsTrue(Mostra(custo.ToString()));
            Botao("MelhorarTorre").onClick.Invoke();
            Assert.AreEqual(antes - custo, Ouro);
            Assert.AreEqual(n + 1, torre.Nivel);
        }
        Assert.Greater(torre.Alcance, alcance);
        Assert.IsFalse(Botao("MelhorarTorre").gameObject.activeInHierarchy, "no maximo o botao some");
        Assert.IsTrue(Mostra("Nível máximo"));
        int ouro = Ouro, venda = torre.ValorDeVenda;
        torre.Vender();
        Botao("VenderTorre").onClick.Invoke();
        Assert.AreEqual(ouro + venda, Ouro, "vende uma vez so");
        yield return null;
        yield return null;
        Assert.IsTrue(torre == null);
        Assert.IsNull(_hud.TorreEscolhida);
    }

    [UnityTest]
    public IEnumerator Should_AimAndHitEnemy_WithEveryTower([Values(1, 2, 3)] int slot)
    {
        yield return Abrir(TipoRaca.Humano, 1000);
        _ondas.enabled = false;
        yield return Construir(slot, Clareira);
        var orc = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Npc/Orc/MobOrc.prefab"), Clareira + new Vector2(-4f, -3f), Quaternion.identity).GetComponent<UnidadeController>();
        orc.DefinirFaccaoParaSpawn(Faccao.Inimigo);
        yield return null;
        int vida = orc.GetVidaAtual();
        for (float t = 0f; t < 4f && orc.GetVidaAtual() == vida; t += Time.deltaTime) yield return null;
        Assert.Less(orc.GetVidaAtual(), vida);
        Assert.AreEqual(slot == 2, orc.TryGetComponent(out ControladorEfeitosStatusUnidade a) && a.Tem(TipoEfeitoStatusDot.Queimadura));
        Assert.AreEqual(slot == 3, ElementosDaUnidade.Tem(orc, Elemento.Choque), "a terceira torre do humano e a de raio");
    }

    [UnityTest]
    public IEnumerator Should_ShowHiredHero_AndKeepFogUnderHud()
    {
        var perfil = new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin };
        perfil.heroisContratados.Add(HeroiIds.Pirata);
        perfil.reliquiasPossuidas.Add(ReliquiaIds.OlhoQueNadaVe);
        perfil.reliquiasPorSlot = new[] { ReliquiaIds.OlhoQueNadaVe, "", "", "", "" };
        yield return Abrir(TipoRaca.Goblin, 100, perfil);
        Assert.AreEqual(1, _hud.GetComponentsInChildren<Image>().Count(i => i.name == "Pirata_46"));
        Assert.AreEqual(1, _hud.GetComponentsInChildren<Image>().Count(i => i.name == "reliq_olho_41"));
        Assert.Less(GameObject.Find("FogGuerra_OlhoQueNadaVe").GetComponent<Canvas>().sortingOrder, _hud.GetComponent<Canvas>().sortingOrder);
    }

    [UnityTest]
    public IEnumerator Should_SpawnExactlyTheAnnouncedWave()
    {
        yield return Abrir(TipoRaca.Humano);
        var anunciada = _ondas.ResumoDaOnda();
        int total = anunciada.Sum(t => t.quantidade);
        Assert.Greater(total, 0);
        typeof(WaveManager).GetField("intervaloEntreSpawns", Privado).SetValue(_ondas, 0f);

        Botao("BotaoOnda").onClick.Invoke();
        Assert.IsTrue(_ondas.OndaAtiva);
        Assert.AreEqual(total, _ondas.InimigosRestantes);
        for (int i = 0; i < total + 2; i++) yield return null;
        var vivos = (System.Collections.Generic.List<GameObject>)typeof(WaveManager).GetField("inimigosVivos", Privado).GetValue(_ondas);
        string Nome(string n) => n.Replace("Feminina", "").Replace("_Prefab", "").Replace("(Clone)", ""); // a mulher é outro prefab
        CollectionAssert.AreEquivalent(anunciada.SelectMany(t => Enumerable.Repeat(Nome(t.nome), t.quantidade)), vivos.Select(v => Nome(v.name)));
        Assert.IsFalse(Botao("BotaoOnda").interactable, "nao chama outra no meio");
    }

    private const System.Reflection.BindingFlags Privado = System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance;

    [UnityTest]
    public IEnumerator Should_FollowWaveTable_AndNeverBringPlayersRace([Values] TipoRaca raca)
    {
        yield return Abrir(raca);
        int[] esperado = { 5, 7, 11, 15, 15, 21, 25, 31 }; // chefe nas ondas 3, 6 e 8
        var unidades = AssetDatabaseUnidades();
        for (int vez = 0; vez < 10; vez++)
            for (int onda = 0; onda < 8; onda++)
            {
                typeof(WaveManager).GetField("numeroWave", Privado).SetValue(_ondas, onda);
                typeof(WaveManager).GetMethod("DefinirProximaWave", Privado).Invoke(_ondas, null);
                var resumo = _ondas.ResumoDaOnda();
                Assert.AreEqual(esperado[onda], resumo.Sum(t => t.quantidade), "onda " + (onda + 1));
                foreach ((string nome, int _) in resumo)
                {
                    Assert.IsNotNull(HudPartida.SimboloDe(nome), nome);
                    Assert.AreNotEqual(raca, TabelaDeArmaduras.RacaDe(unidades[nome]), nome);
                }
            }
    }

    private static System.Collections.Generic.Dictionary<string, UnidadeController> AssetDatabaseUnidades() =>
        UnityEditor.AssetDatabase.FindAssets("t:Prefab", new[] { "Assets/Prefabs/Characters", "Assets/Sprites/Racas", "Assets/Sprites/Npc" })
            .Select(g => UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>(UnityEditor.AssetDatabase.GUIDToAssetPath(g)).GetComponent<UnidadeController>())
            .Where(u => u != null).GroupBy(u => u.name).ToDictionary(g => g.Key, g => g.First());

    [UnityTest]
    public IEnumerator Should_PauseBlockBuying_AndResume()
    {
        yield return Abrir(TipoRaca.Anao);
        Botao("BotaoPausa").onClick.Invoke();
        Assert.AreEqual(0f, Time.timeScale);
        Assert.IsTrue(Botao("Continuar").gameObject.activeInHierarchy);
        _hud.Usar(6);
        Assert.AreEqual(100, Ouro);
        Botao("Continuar").onClick.Invoke();
        Assert.AreEqual(1f, Time.timeScale);
        Assert.IsFalse(Botao("Continuar").gameObject.activeInHierarchy);
        yield return null;
    }

    [UnityTest]
    public IEnumerator Should_ShowCastleDamage()
    {
        yield return Abrir(TipoRaca.Elfo);
        var castelo = Object.FindFirstObjectByType<CasteloController>();
        castelo.AplicarDanoSomenteVida(1);
        yield return null;
        Assert.IsTrue(Mostra($"{castelo.vidaMaxima - 1}/{castelo.vidaMaxima}"));
    }

    private PatrulhaUnidade ColocarTropa(int slot, Vector2 onde)
    {
        Botao("Slot" + slot).onClick.Invoke();
        ServicoColocacaoUnidade.Instancia.TentarConfirmarColocacao(onde);
        PatrulhaUnidade tropa = HudPartida.TropaEm(onde + Vector2.up);
        Assert.IsNotNull(tropa, "a tropa do quadrinho " + slot + " aceita ordens");
        return tropa;
    }

    [UnityTest]
    public IEnumerator Should_CommandTroop_FromItsMenu([Values] TipoRaca raca)
    {
        yield return Abrir(raca, 5000);
        _ondas.enabled = false;
        Vector2 naEstrada = _ondas.Rotas.GetChild(0).GetChild(2).position;
        Vector2 castelo = Object.FindFirstObjectByType<CasteloController>().transform.position;
        for (int slot = 4; slot <= 6; slot++)
        {
            if (_hud.Bloqueado(slot - 1)) continue;
            PatrulhaUnidade tropa = ColocarTropa(slot, Clareira);
            yield return null;
            Assert.AreEqual(EstadoIA.Patrulhando, tropa.GetComponent<SistemaIAUnidade>().Estado, "defende onde nasceu");
            float tiro = tropa.GetComponent<UnidadeController>().AlcanceDeTiro;
            if (raca != TipoRaca.Elfo && tiro > 0f) Assert.AreEqual(tiro, tropa.GetComponent<SistemaIAUnidade>().alcanceAtaque, "atira tao longe quanto antes");
            _hud.Escolher(tropa);
            Assert.IsFalse(_hud.MarcarPonto(naEstrada), "sem escolher posto ou rota, o toque nao marca");

            Botao("PostoTropa").onClick.Invoke();
            Assert.IsFalse(Botao("PostoTropa").gameObject.activeInHierarchy, "o menu sai da frente do mapa");
            Assert.IsFalse(_hud.MarcarPonto(castelo), "dentro do castelo nao");
            Assert.IsTrue(_hud.MarcarPonto(naEstrada), "na estrada pode");
            CollectionAssert.AreEqual(new[] { naEstrada }, tropa.Pontos);
            Time.timeScale = 6f;
            for (float t = 0f; t < 60f && tropa.Indo; t += Time.deltaTime) yield return null;
            Time.timeScale = 1f;
            Assert.LessOrEqual(Vector2.Distance(tropa.transform.position, naEstrada), 2.5f, "chega ao posto");

            Botao("RotaTropa").onClick.Invoke();
            Assert.IsFalse(Botao("ProntoOrdem").gameObject.activeInHierarchy, "rota precisa de 2 pontos");
            _hud.MarcarPonto(naEstrada);
            _hud.MarcarPonto(Clareira);
            yield return null;
            Botao("ProntoOrdem").onClick.Invoke();
            Assert.AreEqual(2, tropa.Pontos.Count);

            Botao("RotaTropa").onClick.Invoke();
            Botao("CancelarOrdem").onClick.Invoke();
            Assert.AreEqual(2, tropa.Pontos.Count, "cancelar mantem a ordem antiga");

            var ia = tropa.GetComponent<SistemaIAUnidade>();
            var vistos = new System.Collections.Generic.HashSet<TipoPrioridadeAlvo>();
            for (int i = 0; i < 6; i++)
            {
                Botao("AlvoTropa").onClick.Invoke();
                vistos.Add(ia.prioridade);
                Assert.AreEqual(ia.prioridade == TipoPrioridadeAlvo.Voadores && !ia.ehRanged, Mostra("De perto não alcança quem voa"));
            }
            Assert.AreEqual(6, vistos.Count, "passa por todos os alvos");
            Object.Destroy(tropa.gameObject);
            yield return null;
            yield return null;
            Assert.IsFalse(Botao("PostoTropa").gameObject.activeInHierarchy, "tropa caiu, menu fecha");
        }
    }

    [UnityTest]
    public IEnumerator Should_ShootFirstAtChosenTarget()
    {
        yield return Abrir(TipoRaca.Goblin, 1000);
        _ondas.enabled = false;
        yield return Construir(1, Clareira);
        TorreController torre = TorresManager.Instancia.TorresRegistadas[0];
        _hud.Escolher(torre);
        Assert.IsTrue(Mostra("Primeiro"));
        for (int i = 0; i < 4; i++) Botao("AlvoTorre").onClick.Invoke();
        Assert.IsTrue(Mostra("Voadores"));
        Assert.AreEqual(PrioridadeAlvoTorre.Voadores, torre.Prioridade);
        for (int i = 0; i < 3; i++) Botao("AlvoTorre").onClick.Invoke();
        Assert.AreEqual(PrioridadeAlvoTorre.Primeiro, torre.Prioridade, "da a volta");
        _hud.Escolher(ColocarTropa(4, Clareira + Vector2.right * 4f));
        Assert.IsNull(_hud.TorreEscolhida, "um menu por vez");
    }
}
