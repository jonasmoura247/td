#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Uma prova para a habilidade de cada criatura, com os prefabs de verdade.</summary>
public class HabilidadesTests
{
    private const System.Reflection.BindingFlags Privado = System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance;

    [SetUp]
    public void Preparar() => LogAssert.ignoreFailingMessages = true;

    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        FaseIdentificacao.Limpar();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
    }

    internal static UnidadeController Mob(string caminho, float x, float y = 0f, bool ia = false)
    {
        var p = AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Sprites/Npc/{caminho}.prefab");
        var u = Object.Instantiate(p, new Vector3(x, y), Quaternion.identity).GetComponent<UnidadeController>();
        u.Prefab = p;
        if (u.TryGetComponent(out SistemaIAUnidade s)) s.enabled = ia;
        return u;
    }

    internal static UnidadeController Tropa(float x, float y = 0f, int vida = 1000)
    {
        var go = new GameObject("Tropa", typeof(Rigidbody2D), typeof(CircleCollider2D)) { layer = LayerMask.NameToLayer("Jogador") };
        go.transform.position = new Vector3(x, y);
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        var u = go.AddComponent<UnidadeController>();
        (u.faccao, u.vidaMaxima) = (Faccao.Jogador, vida);
        return u;
    }

    internal static TorreController Torre(float x) =>
        Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Torres/TorreGoblinLanceira.prefab"), new Vector3(x, 0f), Quaternion.identity).GetComponent<TorreController>();

    internal static bool Bater(UnidadeController u, bool golpe = true) =>
        ServicoAplicacaoDano.Aplicar(u, u.transform.position, 10, PedidoDanoFlutuante.Criar(10, TipoDanoCombate.Magico), false, golpe);

    internal static IEnumerator Ate(System.Func<bool> chegou, float limite)
    {
        for (float t = 0f; t < limite && !chegou(); t += Time.deltaTime) yield return null;
        Assert.IsTrue(chegou(), "nao aconteceu a tempo");
    }

    [UnityTest]
    public IEnumerator Should_DefendByChance_OnAnyHit([Values("Rato/MobRato", "Esqueleto/MobEsqueleto", "Morsa/MobMorsa", "Diabrete/MobDiabrete")] string caso)
    {
        var u = (MobController)Mob(caso, 0f);
        yield return null;
        float normal = u.chance;
        Random.InitState(7);
        Assert.AreEqual(normal, Enumerable.Range(0, 300).Count(_ => u.Defender()) / 300f, 0.08f, "defende na chance combinada");

        u.chance = 1f;
        for (int i = 0; i < 5; i++) Assert.IsFalse(Bater(u), "pode acontecer varias vezes");
        Assert.AreEqual(u.vidaMaxima, u.GetVidaAtual());
        Bater(u, golpe: false);
        int depoisDoVeneno = u.GetVidaAtual();
        Assert.Less(depoisDoVeneno, u.vidaMaxima, "do que ja queima no corpo ninguem desvia");
        u.chance = 0f;
        Assert.IsTrue(Bater(u));
        Assert.Less(u.GetVidaAtual(), depoisDoVeneno);
    }

    [UnityTest]
    public IEnumerator Should_AntsHitHarder_AndWolvesRunFaster_Together()
    {
        UnidadeController formiga = Mob("Formiga/MobFormiga", 0f), lobo = Mob("Lobo/MobLobo", 40f);
        yield return new WaitForSeconds(0.1f);
        int sozinha = formiga.GetDanoAtaque();
        Assert.AreEqual(1f, EstadoDaUnidade.De(lobo).Passo);
        for (int i = 1; i <= 4; i++) { Mob("Formiga/MobFormiga", 0f, i * 0.6f); Mob("Lobo/MobLobo", 40f, i * 0.6f); }
        yield return new WaitForSeconds(0.8f);
        Assert.Greater(formiga.GetDanoAtaque(), sozinha);
        Assert.Greater(EstadoDaUnidade.De(lobo).Passo, 1.3f);
    }

    [UnityTest]
    public IEnumerator Should_TigerLeapAgain_AndHitDouble()
    {
        var tigre = (MobController)Mob("Tigre/MobTigre", 0f);
        UnidadeController alvo = Tropa(7f);
        Assert.That(tigre.chance, Is.GreaterThan(0f).And.LessThan(1f));
        tigre.chance = 1f;
        yield return null; // a tropa só enche a vida no Start
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 2f);
        Assert.AreEqual(1000 - 28, alvo.GetVidaAtual());
        Assert.Less(Vector2.Distance(tigre.transform.position, alvo.transform.position), 2f);
        Assert.IsTrue(tigre.GetComponent<Rigidbody2D>().simulated);
        alvo.transform.position = tigre.transform.position + Vector3.left * 6f;
        yield return Ate(() => alvo.GetVidaAtual() < 1000 - 28, 4f);
        Assert.AreEqual(1000 - 56, alvo.GetVidaAtual(), "salta de novo");
    }

    [UnityTest]
    public IEnumerator Should_TigerNotLeap_WithoutLuck()
    {
        var tigre = (MobController)Mob("Tigre/MobTigre", 0f);
        tigre.chance = 0f;
        UnidadeController alvo = Tropa(7f);
        yield return new WaitForSeconds(2.6f);
        Assert.AreEqual(1000, alvo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_AmazonHitEveryoneAround()
    {
        UnidadeController amazona = Mob("Amazona/MobAmazon", 0f);
        UnidadeController[] perto = { Tropa(1.4f), Tropa(-1.6f), Tropa(0f, 1f) };
        UnidadeController longe = Tropa(6f);
        yield return new WaitForFixedUpdate();
        yield return null;
        amazona.ExecutarAtaqueIA(perto[0]);
        yield return Ate(() => perto.All(u => u.GetVidaAtual() < 1000), 2f);
        Assert.AreEqual(1000, longe.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_OgreStunTroops_ThenLetThemGo()
    {
        UnidadeController ogro = Mob("Ogro/MobOgre", 0f), tropa = Tropa(1.5f);
        yield return new WaitForFixedUpdate();
        yield return null;
        ogro.ExecutarAtaqueIA(tropa);
        yield return Ate(() => !tropa.enabled, 2f);
        Assert.IsFalse(EstadoDaUnidade.De(tropa).Atordoar(1f), "nao da para prender quem ja esta presa");
        yield return Ate(() => tropa.enabled, 2f);
        Assert.IsFalse(EstadoDaUnidade.De(tropa).Atordoar(1f), "descansa antes de outra");
    }

    [UnityTest]
    public IEnumerator Should_ScarecrowMakeTroopsRun_AndComeBack()
    {
        UnidadeController tropa = Tropa(2f);
        yield return null;
        Mob("Espantalho/MobEspantalho", 0f);
        yield return Ate(() => tropa.transform.position.x > 4f, 2f);
        yield return Ate(() => tropa.enabled, 2f);
        Assert.AreEqual(2f, tropa.transform.position.x, 0.6f, "volta para o posto");
    }

    [UnityTest]
    public IEnumerator Should_SpiderWebSlowTroops()
    {
        UnidadeController tropa = Tropa(4f);
        yield return null;
        float normal = tropa.GetIntervaloAtaque();
        UnidadeController aranha = Mob("Aranha/MobAranha", 0f);
        yield return Ate(() => tropa.GetIntervaloAtaque() > normal * 1.9f, 2f);
        Object.Destroy(aranha.gameObject);
        yield return Ate(() => Mathf.Approximately(normal, tropa.GetIntervaloAtaque()), 4f);
    }

    [UnityTest]
    public IEnumerator Should_OrcShoutRaiseAlliesDamage_NotAlone()
    {
        UnidadeController orc = Mob("Orc/MobOrc", 0f);
        yield return new WaitForSeconds(0.4f);
        Assert.AreEqual(18, orc.GetDanoAtaque(), "sozinho nao grita");
        UnidadeController outro = Mob("Orc/MobOrc", 2f);
        yield return Ate(() => outro.GetDanoAtaque() == 23, 2f);
    }

    [UnityTest]
    public IEnumerator Should_TowerStopForFairy_AndShootSlowerForHarpy([Values("Fada/MobFada", "Harpia/MobHarpia")] string quem)
    {
        TorreController torre = Torre(4f);
        yield return null;
        UnidadeController criatura = Mob(quem, 0f);
        yield return Ate(() => torre.Enfeiticada, 2f);
        Object.Destroy(criatura.gameObject);
        foreach (TiroDeTorre t in Object.FindObjectsByType<TiroDeTorre>(FindObjectsSortMode.None)) Object.Destroy(t.gameObject);
        UnidadeController alvo = Mob("GolemDePedra/MobGolemPedra", 1f);
        yield return null;
        int cheia = alvo.GetVidaAtual();
        yield return Ate(() => !torre.Enfeiticada || alvo.GetVidaAtual() < cheia, 5f);
        Assert.AreEqual(quem.StartsWith("Fada"), alvo.GetVidaAtual() == cheia, "a fada para a torre; a harpia so atrasa");
        Assert.IsFalse(torre.PodeEnfeiticar, "descansa antes de outro feitico");
        yield return Ate(() => alvo.GetVidaAtual() < cheia, 4f);
    }

    [UnityTest]
    public IEnumerator Should_MinotaurHitCastleHarder_EachTime()
    {
        UnidadeController m = Mob("Minotauro/MobMinotauro", 0f);
        yield return null;
        Assert.AreEqual(new[] { 25, 30, 35 }, new[] { m.DanoNoCastelo(), m.DanoNoCastelo(), m.DanoNoCastelo() });
        for (int i = 0; i < 30; i++) m.DanoNoCastelo();
        Assert.AreEqual(75, m.DanoNoCastelo(), "tem limite");
    }

    internal static IEnumerator Abrir(string fase)
    {
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin });
        FaseIdentificacao.FaseAtualId = fase;
        yield return UnityEditor.SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", new UnityEngine.SceneManagement.LoadSceneParameters());
        yield return null;
    }

    private static GameObject[] Lista(WaveManager o, string campo) => (GameObject[])typeof(WaveManager).GetField(campo, Privado).GetValue(o);

    [UnityTest]
    public IEnumerator Should_GolemSplitInTwo_AndZombieRaiseItsVictim_WithWaveWaiting()
    {
        yield return Abrir("magma_1");
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        ondas.enabled = false;
        var nascer = typeof(WaveManager).GetMethod("Nascer", Privado);
        UnidadeController Novo(string p) => ((GameObject)nascer.Invoke(ondas, new object[] { AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Sprites/Npc/{p}.prefab"), new Vector3(0f, 40f), 1f })).GetComponent<UnidadeController>();
        UnidadeController[] Vivos<T>() => Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None).Where(u => u is T && u.EstaVivo).ToArray();

        UnidadeController golem = Novo("GolemDePedra/MobGolemPedra");
        yield return null;
        golem.ReceberDanoSemProcs(99999);
        yield return null;
        UnidadeController[] menores = Vivos<MobGolemPedra>();
        Assert.AreEqual(2, menores.Length);
        Assert.AreEqual(Mathf.RoundToInt(150 * ComposicaoDaOnda.ForcaDaFase("magma_1")), menores[0].GetVidaAtual());
        Assert.AreEqual(0, OuroManager.Recompensa(menores[0]), "so o grande paga");
        Assert.IsTrue(menores.All(m => ondas.InimigosVivos.Contains(m.gameObject)), "a onda espera por eles");
        foreach (UnidadeController m in menores) m.ReceberDanoSemProcs(99999);
        yield return null;
        Assert.IsEmpty(Vivos<MobGolemPedra>(), "o pequeno nao se parte");

        UnidadeController zumbi = Novo("Zumbie/MobZumbie"), tropa = Tropa(1f, 40f, 5);
        yield return null;
        zumbi.GetComponent<SistemaIAUnidade>().enabled = false;
        if (tropa.EstaVivo) zumbi.ExecutarAtaqueIA(tropa);
        yield return Ate(() => Vivos<MobZumbie>().Length == 2, 2f);
        UnidadeController novo = Vivos<MobZumbie>().Single(z => z != zumbi);
        Assert.AreEqual(Faccao.Inimigo, novo.faccao);
        Assert.IsTrue(ondas.InimigosVivos.Contains(novo.gameObject));
    }

    [UnityTest]
    public IEnumerator Should_OnlyBringCreatures_FromThisWorld([Values("natural", "gelo", "magma", "deserto", "sombria")] string mundo, [Values(1, 5, 10)] int fase)
    {
        yield return Abrir(mundo + "_" + fase);
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        (string[] monstros, string[] chefes) = ComposicaoDaOnda.DaFase(mundo + "_" + fase);
        CollectionAssert.AreEqual(monstros, Lista(ondas, "monstros").Select(p => TelaPixel.SimboloDe(p.name)));
        CollectionAssert.AreEqual(chefes, Lista(ondas, "chefesMonstros").Select(p => TelaPixel.SimboloDe(p.name)));
        string[] outros = ComposicaoDaOnda.Mundos.Keys.Where(m => m != mundo).SelectMany(ComposicaoDaOnda.Moradores).ToArray();
        for (int onda = 0; onda < WaveManager.TotalOndas; onda++)
        {
            typeof(WaveManager).GetField("numeroWave", Privado).SetValue(ondas, onda);
            typeof(WaveManager).GetMethod("DefinirProximaWave", Privado).Invoke(ondas, null);
            string[] fila = ondas.ResumoDaOnda().Select(r => TelaPixel.SimboloDe(r.nome)).ToArray();
            CollectionAssert.IsEmpty(fila.Intersect(outros), "onda " + (onda + 1));
            if (onda is 2 or 5 or 7) Assert.AreEqual(chefes[chefes.Length == 1 || onda == 2 ? 0 : onda == 5 ? 1 : 2], fila[0], "chefe na frente");
        }
    }

    [UnityTest]
    public IEnumerator Should_BringNewestAsGiantBoss_BeforeSubchief([Values("natural_1", "sombria_4")] string fase)
    {
        yield return Abrir(fase);
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        typeof(WaveManager).GetField("numeroWave", Privado).SetValue(ondas, 2);
        typeof(WaveManager).GetMethod("DefinirProximaWave", Privado).Invoke(ondas, null);
        ondas.ForcarInicioWave();
        yield return new WaitForSeconds(2f);
        GameObject[] vivos = ondas.InimigosVivos.Where(g => g != null).ToArray();
        Assert.AreEqual(1.5f, vivos[0].transform.localScale.x, 0.01f);
        Assert.IsTrue(vivos.Skip(1).All(g => g.transform.localScale.x < 1.2f), "so o primeiro e gigante");
    }
}
#endif
