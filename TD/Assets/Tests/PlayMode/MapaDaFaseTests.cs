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
    public IEnumerator Should_CrossRiver_OnlyByBridge_OnFirstPhase()
    {
        yield return Abrir("natural_1");
        var mapa = Object.FindFirstObjectByType<MapaDaFase>();
        Assert.AreEqual(new Vector2(120f, 67.5f), _olho.Mapa);
        Assert.AreEqual(1, mapa.rotas.childCount, "uma entrada so");
        Assert.AreEqual(1, Object.FindObjectsByType<Rio>(FindObjectsSortMode.None).Length, "o rio do mapa pequeno saiu");
        Assert.AreEqual(3, Object.FindObjectsByType<CenarioAnimado>(FindObjectsSortMode.None).Length, "tochas e dois trechos de agua");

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

    [UnityTest]
    public IEnumerator Should_KeepSceneMap_WhenPhaseHasNoOwnMap()
    {
        yield return Abrir("natural_2");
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
