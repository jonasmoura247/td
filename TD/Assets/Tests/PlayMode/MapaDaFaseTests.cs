using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;

/// <summary>Protege o mapa próprio de cada fase e a câmera, rodando a partida de verdade no mapa de Gelo.</summary>
public class MapaDaFaseTests
{
    private CameraResponsiva _olho;
    private CasteloController _castelo;

    private IEnumerator Abrir(string fase, TipoRaca raca = TipoRaca.Goblin)
    {
        LogAssert.ignoreFailingMessages = true;
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = raca });
        FaseIdentificacao.FaseAtualId = fase;
        yield return UnityEditor.SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", new LoadSceneParameters(LoadSceneMode.Single));
        yield return null;
        yield return null;
        _olho = Object.FindFirstObjectByType<CameraResponsiva>();
        _castelo = Object.FindFirstObjectByType<CasteloController>();
    }

    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        FaseIdentificacao.Limpar();
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
    }

    private static Vector2[] Rota(int i) => Object.FindFirstObjectByType<MapaDaFase>().rotas.GetChild(i).Cast<Transform>().Select(t => (Vector2)t.position).ToArray();

    [UnityTest]
    public IEnumerator Should_SwapWholeMap_OnIcePhase([Values] TipoRaca raca)
    {
        yield return Abrir("gelo_1", raca);
        foreach (string nome in MapaDaFase.DaCena.Except(new[] { "SemConstrucao" , "Enfeites" })) Assert.IsNull(GameObject.Find(nome), nome + " do Natural saiu");
        var mapa = Object.FindFirstObjectByType<MapaDaFase>();
        Assert.AreEqual(new Vector2(120f, 67.5f), _olho.Mapa);
        Assert.AreEqual(mapa.castelo, (Vector2)_castelo.transform.position);
        Assert.AreSame(mapa.castelos[(int)raca * VisualCastelo.Estados], _castelo.GetComponent<SpriteRenderer>().sprite, "castelo na neve");
        Assert.IsTrue(mapa.castelos.Concat(mapa.sombras).All(s => s != null));

        Assert.IsEmpty(Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None).Where(u => u.faccao == Faccao.Inimigo), "nenhum boneco de teste solto no mapa");

        Vector2 v = Camera.main.WorldToViewportPoint(_castelo.transform.position);
        Assert.That(v.x, Is.InRange(0.1f, 0.9f), "comeca vendo o castelo");
        Assert.That(v.y, Is.InRange(0.1f, 0.9f));

        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        for (int r = 0; r < 2; r++)
        {
            Vector2[] p = Rota(r);
            Assert.Less(p[0].x, -60f, "nasce fora do mapa");
            Assert.That(Vector2.Distance(p[^1], mapa.castelo), Is.InRange(4f, 8f), "chega na escada");
            Assert.Less(p.Zip(p.Skip(1), Vector2.Distance).Max(), 3f);
            Assert.Greater(p.Zip(p.Skip(1), Vector2.Distance).Sum(), 100f, "caminho longo");
            foreach (Vector2 q in p) Assert.IsFalse(servico.PosicaoValida(q), "torre na estrada " + q);
        }
        Vector2 NoMapa(float x, float y) => new Vector2((x - 1920f) / 32f, (1080f - y) / 32f);
        Assert.IsFalse(servico.PosicaoValida(NoMapa(1420, 1100)), "lago");
        Assert.IsFalse(servico.PosicaoValida(NoMapa(1500, 750)), "rio");
        Assert.IsFalse(servico.PosicaoValida(NoMapa(2400, 100)), "penhasco");
        Assert.IsFalse(servico.PosicaoValida(mapa.castelo), "castelo");
        Assert.IsTrue(servico.PosicaoValida(NoMapa(2150, 660)), "dentro da curva");
        Assert.IsTrue(servico.PosicaoValida(NoMapa(1080, 830)), "entre as estradas");
        for (int i = 0; i < 20; i++) Assert.IsTrue(servico.PosicaoValida(new Vector2(Random.Range(mapa.areaDoOuro.xMin, mapa.areaDoOuro.xMax), Random.Range(mapa.areaDoOuro.yMin, mapa.areaDoOuro.yMax))), "ouro em lugar livre");
    }

    [UnityTest]
    public IEnumerator Should_KeepRoadFree_ForTowersAndTroops([Values("natural_1", "gelo_1", "magma_5", "deserto_5", "sombria_10")] string fase)
    {
        yield return Abrir(fase);
        var torre = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        var tropa = Object.FindFirstObjectByType<ServicoColocacaoUnidade>(FindObjectsInactive.Include);
        var mapa = Object.FindFirstObjectByType<MapaDaFase>();

        Physics2D.SyncTransforms();
        int livres = 0;
        for (int i = 0; i < 4000; i++)
        {
            var onde = new Vector2(Random.Range(-55f, 55f), Random.Range(-30f, 30f));
            if (!torre.PosicaoValida(onde)) continue;
            livres++;
            for (int k = 0; k < 12; k++)
            {
                Vector2 beira = onde + new Vector2(Mathf.Cos(k * Mathf.PI / 6f) * 1.25f, Mathf.Sin(k * Mathf.PI / 6f) * 0.7f);
                Assert.IsNull(Physics2D.OverlapPoint(beira, 1 << 4), "a base da torre invade a estrada em " + onde);
            }
        }
        Assert.Greater(livres, 400, "sobra lugar para construir");

        OuroManager.Instance.AdicionarOuro(1000);
        yield return null;
        var slot = Object.FindObjectsByType<UnityEngine.UI.Button>(FindObjectsSortMode.None).First(b => b.name == "Slot4");
        for (int r = 0; r < mapa.rotas.childCount; r++)
            foreach (Vector2 q in Rota(r)) Assert.IsFalse(tropa.PosicaoValida(q), "tropa na estrada " + q);

        // Mandar a tropa para a estrada pode; para dentro da água e do castelo, não.
        for (int r = 0; r < mapa.rotas.childCount; r++)
            foreach (Vector2 q in Rota(r).SkipLast(1)) Assert.IsTrue(PatrulhaUnidade.PodeFicar(q), "posto na estrada " + q);
        Assert.IsFalse(PatrulhaUnidade.PodeFicar(mapa.castelo), "posto dentro do castelo");
        Assert.IsTrue(PatrulhaUnidade.PodeFicar(mapa.areaDoOuro.center), "posto no campo");
        foreach (Lago lago in Object.FindObjectsByType<Lago>(FindObjectsSortMode.None))
        {
            var meio = (Vector2)typeof(Lago).GetField("centro", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).GetValue(lago);
            if (!Enumerable.Range(0, mapa.rotas.childCount).SelectMany(Rota).Any(q => Vector2.Distance(q, meio) < 6f)) Assert.IsFalse(PatrulhaUnidade.PodeFicar(meio), "posto na agua " + meio);
        }

        slot.onClick.Invoke();
        int ouro = OuroManager.Instance.GetOuro(), antes = Aliados();
        Vector2 naEstrada = Rota(0)[Rota(0).Length / 2];
        tropa.TentarConfirmarColocacao(naEstrada);
        Assert.AreEqual(ouro, OuroManager.Instance.GetOuro(), "nao cobra");
        Assert.AreEqual(antes, Aliados(), "nao nasce");
        Assert.IsTrue(tropa.ModoColocacaoAtivo, "continua na mao");

        tropa.TentarConfirmarColocacao(mapa.areaDoOuro.center);
        Assert.Less(OuroManager.Instance.GetOuro(), ouro);
        Assert.AreEqual(antes + 1, Aliados());
    }

    // Mina e arvores de corte: dentro do mapa, fora da estrada e da agua, sem uma em cima da outra e bloqueando torre.
    private static void ConferirColeta(MapaDaFase mapa)
    {
        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        MinaDeOuro mina = Object.FindObjectsByType<MinaDeOuro>(FindObjectsSortMode.None).Single();
        ArvoreDeCorte[] arvores = Object.FindObjectsByType<ArvoreDeCorte>(FindObjectsSortMode.None);
        Assert.AreEqual(SpawnOuro.Arvores, arvores.Length);
        Transform[] todos = arvores.Select(a => a.transform).Append(mina.transform).ToArray();
        foreach (Transform t in todos)
        {
            Assert.IsNotNull(t.GetComponent<SpriteRenderer>().sprite, t.name);
            Assert.Less(Mathf.Abs(t.position.x), mapa.tamanho.x / 2f - 4f);
            Assert.Less(Mathf.Abs(t.position.y), mapa.tamanho.y / 2f - 3f);
            Assert.IsFalse(servico.PosicaoValida(t.position), "nao constroi em cima: " + t.name);
            Assert.IsFalse(SpawnOuro.Escondido(t.position, 0f, mapa.castelo), t.name + " atras do castelo");
            Assert.Less(Vector2.Distance(t.position, mapa.castelo), 45f, t.name + " longe demais do castelo");
            foreach (Transform outro in todos) if (outro != t) Assert.Greater(Vector2.Distance(t.position, outro.position), 2.5f);
            for (int r = 0; r < mapa.rotas.childCount; r++)
                foreach (Vector2 q in mapa.rotas.GetChild(r).Cast<Transform>().Select(p => (Vector2)p.position)) Assert.Greater(Vector2.Distance(q, t.position), 1.6f, t.name + " na estrada");
        }
    }

    // Comprado no botão de verdade: sai do castelo, colhe, dá a volta no que tiver no caminho e entrega.
    [UnityTest, Timeout(120000)]
    public IEnumerator Should_BringGoldAndWood_ToCastle([ValueSource(nameof(NomesDasFases))] string fase)
    {
        yield return Abrir(fase);
        Object.FindFirstObjectByType<WaveManager>().enabled = false;
        OuroManager.Instance.SetOuro(140);
        var botao = Object.FindFirstObjectByType<BotaoUnidadesMineiroHumanoController>(FindObjectsInactive.Include);
        botao.TentarSpawnarMineiro();
        MineiroAliadoController mineiro = Object.FindFirstObjectByType<MineiroAliadoController>();
        yield return null;
        botao.TentarSpawnarLenhador();
        MineiroAliadoController lenhador = Object.FindObjectsByType<MineiroAliadoController>(FindObjectsSortMode.None).Single(m => m != mineiro);
        yield return null;
        int madeira = OuroManager.Instance.Madeira.GetOuro();
        Assert.AreEqual(0, OuroManager.Instance.GetOuro());

        Time.timeScale = 6f;
        bool Falta() => OuroManager.Instance.GetOuro() == 0 || OuroManager.Instance.Madeira.GetOuro() == madeira;
        for (float t = 0f; t < 120f && Falta(); t += Time.deltaTime) yield return null;
        Assert.IsFalse(Falta(), $"ouro {OuroManager.Instance.GetOuro()} em {mineiro.transform.position}, madeira {OuroManager.Instance.Madeira.GetOuro()} em {lenhador.transform.position}");
    }

    [UnityTest]
    public IEnumerator Should_TurnWindmill([Values("natural_1", "natural_3", "natural_6", "natural_7", "natural_8")] string fase)
    {
        yield return Abrir(fase);
        SpriteRenderer pas = Object.FindObjectsByType<FogoAnimado>(FindObjectsSortMode.None).Select(f => f.GetComponent<SpriteRenderer>()).Single(s => s.sprite.name.StartsWith("pas_"));
        var vistos = new System.Collections.Generic.HashSet<string>();
        for (float t = 0f; t < 1.5f; t += Time.deltaTime)
        {
            vistos.Add(pas.sprite.name);
            yield return null;
        }
        Assert.AreEqual(12, vistos.Count, "as pas passam por todos os quadros");
    }

    // Acabou a partida: quem é do jogador para onde está e comemora; ninguém mais traz ouro.
    [UnityTest]
    public IEnumerator Should_StopWork_AndDance_WhenPlayerWins()
    {
        yield return Abrir("natural_1");
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        OuroManager.Instance.SetOuro(140);
        var botao = Object.FindFirstObjectByType<BotaoUnidadesMineiroHumanoController>(FindObjectsInactive.Include);
        botao.TentarSpawnarMineiro();
        yield return null;
        botao.TentarSpawnarLenhador();
        yield return new WaitForSeconds(1f);
        ondas.Vencer();
        yield return null;
        var trabalhadores = Object.FindObjectsByType<MineiroAliadoController>(FindObjectsSortMode.None);
        Assert.AreEqual(2, trabalhadores.Length);
        int ouro = OuroManager.Instance.GetOuro(), madeira = OuroManager.Instance.Madeira.GetOuro();
        Vector3[] onde = trabalhadores.Select(t => t.transform.position).ToArray();
        Time.timeScale = 6f;
        yield return new WaitForSeconds(20f);
        for (int i = 0; i < onde.Length; i++)
        {
            Assert.AreEqual(AcaoCriatura.Dancar, trabalhadores[i].GetComponent<AnimadorCriatura>().Acao);
            Assert.Less(Vector2.Distance(onde[i], trabalhadores[i].transform.position), 0.1f);
        }
        Assert.AreEqual(ouro, OuroManager.Instance.GetOuro());
        Assert.AreEqual(madeira, OuroManager.Instance.Madeira.GetOuro());
    }

    private static int Aliados() => Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None).Count(u => u.faccao == Faccao.Jogador);

    [UnityTest]
    public IEnumerator Should_CrossRiver_OnlyByBridge_OnFirstPhase()
    {
        yield return Abrir("natural_1");
        var mapa = Object.FindFirstObjectByType<MapaDaFase>();
        Assert.AreEqual(new Vector2(120f, 67.5f), _olho.Mapa);
        Assert.AreEqual(1, mapa.rotas.childCount, "uma entrada so");
        Assert.AreEqual(1, Object.FindObjectsByType<Rio>(FindObjectsSortMode.None).Length, "o rio do mapa pequeno saiu");
        Assert.AreEqual(4, Object.FindObjectsByType<CenarioAnimado>(FindObjectsSortMode.None).Length, "tochas, dois trechos de agua e o moinho");

        Vector2[] p = Rota(0);
        Assert.That(Vector2.Distance(p[^1], mapa.castelo), Is.InRange(4f, 8f), "chega na escada");
        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        foreach (Vector2 q in p) Assert.IsFalse(servico.PosicaoValida(q), "torre na estrada " + q);
        Vector2 NoMapa(float x, float y) => new Vector2((x - 1920f) / 32f, (1080f - y) / 32f);
        Assert.IsFalse(servico.PosicaoValida(NoMapa(2400, 850)), "rio");
        Assert.IsTrue(servico.PosicaoValida(NoMapa(1500, 900)), "dentro da curva");

        Vector2 ponte = NoMapa(2565, 1462), desvio = Rio.Caminho(NoMapa(2150, 850), NoMapa(2700, 850));
        Assert.Less(Vector2.Distance(desvio, ponte), 6f, "de uma margem para a outra, vai pela ponte");

        // De verdade: um orc anda a estrada toda e chega no castelo sem agarrar na ponte.
        var orc = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Npc/Orc/MobOrc.prefab"), p[0], Quaternion.identity);
        orc.GetComponent<MovimentoUnidade>().DefinirRota(mapa.rotas.GetChild(0));
        orc.GetComponent<UnidadeController>().DefinirFaccaoParaSpawn(Faccao.Inimigo);
        Time.timeScale = 4f;
        for (float t = 0f; t < 90f && Vector2.Distance(orc.transform.position, mapa.castelo) > 10f; t += Time.deltaTime) yield return null;
        Assert.Less(Vector2.Distance(orc.transform.position, mapa.castelo), 10.1f, "chegou");
    }

    // Lados das entradas, pontes e lagos de cada fase que tem mapa próprio.
    private static readonly System.Collections.Generic.Dictionary<string, (string lados, int pontes, int lagos)> Fases = new()
    {
        ["natural_2"] = ("Cima", 0, 0), ["natural_3"] = ("Esquerda", 0, 1), ["natural_4"] = ("Esquerda", 0, 1),
        ["natural_5"] = ("Esquerda,Esquerda", 0, 0), ["natural_6"] = ("Cima,Baixo", 0, 0), ["natural_7"] = ("Cima,Baixo", 2, 0),
        ["natural_8"] = ("Esquerda,Direita", 0, 0), ["natural_9"] = ("Cima,Esquerda,Baixo", 0, 0), ["natural_10"] = ("Cima,Direita,Baixo", 0, 0),
        ["gelo_2"] = ("Direita,Direita", 0, 0), ["gelo_3"] = ("Direita,Esquerda", 0, 0), ["gelo_4"] = ("Cima,Baixo", 0, 0),
        ["gelo_5"] = ("Baixo,Baixo", 0, 0), ["gelo_6"] = ("Cima,Cima", 0, 0), ["gelo_7"] = ("Cima,Cima", 0, 0),
        ["gelo_8"] = ("Baixo,Baixo,Direita", 0, 0), ["gelo_9"] = ("Cima,Esquerda,Baixo,Direita", 0, 0), ["gelo_10"] = ("Direita,Direita,Baixo,Esquerda", 0, 0),
        ["magma_1"] = ("Esquerda,Esquerda", 2, 0), ["magma_2"] = ("Baixo,Baixo", 0, 1), ["magma_3"] = ("Direita,Direita,Direita", 2, 0),
        ["magma_4"] = ("Direita,Direita", 2, 0), ["magma_5"] = ("Baixo,Baixo,Baixo", 1, 0), ["magma_6"] = ("Direita,Direita,Direita", 2, 0),
        ["magma_7"] = ("Esquerda,Esquerda", 3, 0), ["magma_8"] = ("Cima,Direita,Cima,Direita", 0, 1), ["magma_9"] = ("Esquerda,Cima,Baixo", 0, 1),
        ["magma_10"] = ("Cima,Direita,Baixo,Baixo", 2, 0), ["deserto_1"] = ("Esquerda,Direita", 0, 1), ["deserto_2"] = ("Cima,Esquerda", 0, 1),
        ["deserto_3"] = ("Direita,Cima", 0, 0), ["deserto_4"] = ("Cima,Baixo", 0, 0), ["deserto_5"] = ("Esquerda,Direita", 0, 1),
        ["deserto_6"] = ("Cima,Esquerda", 0, 0), ["deserto_7"] = ("Direita,Direita,Direita", 0, 1), ["deserto_8"] = ("Direita,Cima,Direita,Baixo", 0, 0),
        ["deserto_9"] = ("Esquerda,Cima,Esquerda,Baixo,Direita", 0, 0), ["deserto_10"] = ("Esquerda,Cima,Baixo,Baixo,Direita", 0, 0), ["sombria_1"] = ("Direita,Direita,Direita", 0, 0),
        ["sombria_2"] = ("Direita,Direita", 0, 1), ["sombria_3"] = ("Cima,Direita,Direita", 0, 0), ["sombria_4"] = ("Cima,Cima,Esquerda", 0, 0),
        ["sombria_5"] = ("Esquerda,Cima,Direita,Baixo", 0, 0), ["sombria_6"] = ("Esquerda,Baixo,Cima,Baixo", 0, 0), ["sombria_7"] = ("Cima,Cima,Esquerda,Direita", 0, 0),
        ["sombria_8"] = ("Direita,Direita,Direita,Baixo", 0, 0), ["sombria_9"] = ("Cima,Baixo,Baixo,Baixo,Baixo", 0, 0), ["sombria_10"] = ("Cima,Esquerda,Baixo,Cima,Direita,Baixo", 0, 0)
    };
    private static System.Collections.Generic.IEnumerable<string> NomesDasFases => Fases.Keys;

    [UnityTest, Timeout(120000)]
    public IEnumerator Should_LetEnemiesReachCastle_ByEveryRoad([ValueSource(nameof(NomesDasFases))] string fase)
    {
        var (lados, pontes, lagos) = Fases[fase];
        yield return Abrir(fase);
        var mapa = Object.FindFirstObjectByType<MapaDaFase>();
        Assert.IsNotNull(mapa, "mapa proprio");
        Assert.AreEqual(mapa.castelo, (Vector2)_castelo.transform.position);
        Assert.IsTrue(mapa.castelos.Concat(mapa.sombras).All(s => s != null));
        Assert.AreEqual(lados, string.Join(",", mapa.rotas.Cast<Transform>().Select(WaveManager.LadoDaRota)));
        var rios = Object.FindObjectsByType<Rio>(FindObjectsSortMode.None);
        Assert.AreEqual(pontes > 0 ? 1 : 0, rios.Length);
        if (pontes > 0) Assert.AreEqual(pontes + 1, rios[0].GetComponents<EdgeCollider2D>().Length, "um vao por ponte");
        Assert.AreEqual(lagos, Object.FindObjectsByType<Lago>(FindObjectsSortMode.None).Length);

        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        Assert.IsFalse(servico.PosicaoValida(mapa.castelo), "castelo");
        for (int i = 0; i < 20; i++) Assert.IsTrue(servico.PosicaoValida(new Vector2(Random.Range(mapa.areaDoOuro.xMin, mapa.areaDoOuro.xMax), Random.Range(mapa.areaDoOuro.yMin, mapa.areaDoOuro.yMax))), "ouro em lugar livre");

        ConferirColeta(mapa);

        Object.FindFirstObjectByType<WaveManager>().enabled = false; // aqui só a estrada: a onda de verdade derrubaria o castelo antes do último orc
        var orc = UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Npc/Orc/MobOrc.prefab");
        var andando = new System.Collections.Generic.List<GameObject>();
        for (int r = 0; r < mapa.rotas.childCount; r++)
        {
            Vector2[] p = Rota(r);
            Assert.IsTrue(Mathf.Abs(p[0].x) > 60f || Mathf.Abs(p[0].y) > 33.75f, "nasce fora do mapa");
            Assert.That(Vector2.Distance(p[^1], mapa.castelo), Is.InRange(4f, 8f), "chega na escada");
            Assert.Less(p.Zip(p.Skip(1), Vector2.Distance).Max(), 3f);
            foreach (Vector2 q in p) Assert.IsFalse(servico.PosicaoValida(q), "torre na estrada " + q);
            foreach (var (a, b) in p.Zip(p.Skip(1), (a, b) => (a, b))) Assert.AreEqual(b, Rio.Caminho(a, b), "a estrada nao desvia");
            var novo = Object.Instantiate(orc, p[0], Quaternion.identity);
            novo.GetComponent<MovimentoUnidade>().DefinirRota(mapa.rotas.GetChild(r));
            novo.GetComponent<UnidadeController>().DefinirFaccaoParaSpawn(Faccao.Inimigo);
            andando.Add(novo);
        }
        Time.timeScale = 5f;
        var chegou = new bool[andando.Count];
        for (float t = 0f; t < 40f && chegou.Contains(false); t += Time.unscaledDeltaTime)
        {
            for (int i = 0; i < chegou.Length; i++)
                if (andando[i] != null && Vector2.Distance(andando[i].transform.position, mapa.castelo) < 10f)
                {
                    chegou[i] = true;
                    Object.Destroy(andando[i]); // senão quem chega primeiro derruba o castelo e a partida para antes do último
                }
            yield return null;
        }
        Assert.IsFalse(chegou.Contains(false), "parados em " + string.Join(" ", andando.Select(a => a == null ? "morto" : a.transform.position.ToString())) + " tempo " + Time.timeScale);
    }

    [Test]
    public void Should_HaveOwnMap_OnAllFiftyPhases([Values("natural", "gelo", "magma", "deserto", "sombria")] string mundo, [NUnit.Framework.Range(1, 10)] int fase)
        => Assert.IsNotNull(Resources.Load<GameObject>($"Mapas/{mundo}_{fase}"));

    // Centro do lago na imagem do mapa e raio; a fase pode ter até três.
    [UnityTest]
    public IEnumerator Should_BlockTowers_OnEveryFrozenLake([Values("gelo_6", "gelo_8", "gelo_9", "gelo_10")] string fase)
    {
        yield return Abrir(fase);
        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        foreach (var (x, y, raio) in fase switch
        {
            "gelo_6" => new[] { (840f, 880f, 5.5f), (3080f, 1500f, 6f) },
            "gelo_8" => new[] { (840f, 1800f, 4.5f), (2720f, 1750f, 5f) },
            "gelo_9" => new[] { (1480f, 660f, 4f), (660f, 1180f, 5f), (2560f, 1760f, 5f) },
            _ => new[] { (2500f, 1120f, 5.5f), (2200f, 1790f, 5f) }
        })
            for (int i = 0; i < 16; i++)
            {
                Vector2 q = new Vector2((x - 1920f) / 32f, (1080f - y) / 32f) + new Vector2(Mathf.Cos(i * Mathf.PI / 8f) * 2f, Mathf.Sin(i * Mathf.PI / 8f)) * raio * 0.85f;
                Assert.IsFalse(servico.PosicaoValida(q), "torre no gelo " + q);
            }
    }

    [UnityTest]
    public IEnumerator Should_WalkAroundLake_NeverOverWater()
    {
        yield return Abrir("natural_3");
        Vector2 NoMapa(float x, float y) => new Vector2((x - 1920f) / 32f, (1080f - y) / 32f);
        Vector2 lago = NoMapa(1430, 1110), pos = NoMapa(980, 1130), alvo = NoMapa(1900, 1090);
        var servico = Object.FindFirstObjectByType<ServicoColocacaoTorre>(FindObjectsInactive.Include);
        Assert.IsFalse(servico.PosicaoValida(lago), "torre na agua");
        for (int i = 0; i < 1000 && Vector2.Distance(pos, alvo) > 0.2f; i++)
        {
            pos = Vector2.MoveTowards(pos, Rio.Caminho(pos, alvo), 0.1f);
            Vector2 d = pos - lago;
            Assert.Greater(new Vector2(d.x / 11f, d.y / 5.5f).magnitude, 1f, "pisou na agua em " + pos);
        }
        Assert.Less(Vector2.Distance(pos, alvo), 0.21f, "deu a volta e chegou");
    }

    [UnityTest]
    public IEnumerator Should_UseNearestBridge_WhenThereAreTwo()
    {
        yield return Abrir("natural_7");
        Vector2 NoMapa(float x, float y) => new Vector2((x - 1920f) / 32f, (1080f - y) / 32f);
        Assert.Less(Vector2.Distance(Rio.Caminho(NoMapa(700, 700), NoMapa(1500, 800)), NoMapa(1200, 730)), 6f, "perto da ponte de cima");
        Assert.Less(Vector2.Distance(Rio.Caminho(NoMapa(700, 1500), NoMapa(1500, 1650)), NoMapa(1090, 1705)), 6f, "perto da ponte de baixo");
    }

    [UnityTest]
    public IEnumerator Should_KeepSceneMap_WhenPhaseHasNoOwnMap()
    {
        yield return Abrir("fase_sem_mapa");
        Assert.IsNull(Object.FindFirstObjectByType<MapaDaFase>());
        Assert.IsNotNull(GameObject.Find("SpriteChao"));
        Assert.AreEqual(new Vector2(60f, 33.75f), _olho.Mapa);
    }

    [UnityTest]
    public IEnumerator Should_ZoomOutToWholeMap_AndComeBack()
    {
        yield return Abrir("gelo_1");
        float perto = Camera.main.orthographicSize;
        _olho.Afastar(true);
        for (float t = 0f; t < 0.6f; t += Time.unscaledDeltaTime) yield return null;
        yield return null;
        Assert.AreEqual(CameraResponsiva.Tamanhos(_olho.Mapa, Camera.main.aspect).longe, Camera.main.orthographicSize, 1e-3f);
        _olho.Afastar(false);
        for (float t = 0f; t < 0.6f; t += Time.unscaledDeltaTime) yield return null;
        yield return null;
        Assert.AreEqual(perto, Camera.main.orthographicSize, 1e-3f);
    }

    [UnityTest]
    public IEnumerator Should_WarnAtEdge_OnlyWhileEnemiesAreOutOfSight()
    {
        yield return Abrir("gelo_1");
        var hud = Object.FindFirstObjectByType<HudPartida>();
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        yield return null;
        Assert.AreEqual(0, hud.AvisosNaBorda, "sem inimigo, sem aviso");
        ondas.ForcarInicioWave();
        for (float t = 0f; t < 8f && hud.AvisosNaBorda == 0; t += Time.deltaTime) yield return null;
        Assert.Greater(hud.AvisosNaBorda, 0, "a camera esta no castelo e a onda entrou pela esquerda");
        hud.GetComponentsInChildren<UnityEngine.UI.Button>().First(b => b.name.StartsWith("IrAteAviso")).onClick.Invoke();
        yield return null;
        yield return null;
        GameObject primeiro = ondas.InimigosVivos.First(g => g != null);
        Assert.That(Camera.main.WorldToViewportPoint(primeiro.transform.position).x, Is.InRange(-0.05f, 1f), "o clique leva ate la");
    }

    [UnityTest]
    public IEnumerator Should_WarnCastle_WhenHitOutOfSight()
    {
        yield return Abrir("gelo_1");
        var hud = Object.FindFirstObjectByType<HudPartida>();
        _castelo.AplicarDanoSomenteVida(1);
        yield return null;
        yield return null;
        Assert.AreEqual(0, hud.AvisosNaBorda, "vendo o castelo nao precisa avisar");
        _olho.Olhar(new Vector2(-50f, 0f));
        yield return null;
        Assert.AreEqual(1, hud.AvisosNaBorda);
    }

    [UnityTest]
    public IEnumerator Should_KeepTroops_InsideMap_NotInsideScreen()
    {
        yield return Abrir("gelo_1");
        _olho.Olhar(new Vector2(-40f, 0f));
        var tropa = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab"), new Vector3(20f, -20f), Quaternion.identity);
        tropa.GetComponent<UnidadeController>().DefinirFaccaoParaSpawn(Faccao.Jogador);
        for (int i = 0; i < 10; i++) yield return null;
        Assert.Less(Vector2.Distance(tropa.transform.position, new Vector2(20f, -20f)), 5f, "fora da tela, a tropa fica onde foi colocada");
    }
}
