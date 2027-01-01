#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using static HabilidadesTests;

/// <summary>Uma prova para a mecânica de cada chefe, com os prefabs de verdade.</summary>
public class HabilidadesChefesTests
{
    [SetUp]
    public void Preparar() => LogAssert.ignoreFailingMessages = true;

    [TearDown]
    public void Limpar() => new HabilidadesTests().Limpar();

    private static T Chefe<T>(float x = 0f, float y = 0f) where T : MobController => (T)Mob($"{typeof(T).Name[3..]}/{typeof(T).Name}", x, y);

    [UnityTest]
    public IEnumerator Should_AlphaWolfHowl_MakeEveryoneRun_ForAWhile()
    {
        UnidadeController perto = Mob("Morsa/MobMorsa", 4f), longe = Mob("Morsa/MobMorsa", 30f);
        yield return null;
        Chefe<MobLoboAlfa>();
        yield return Ate(() => EstadoDaUnidade.De(perto).Pressa > 1.4f, 1f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(longe).Pressa);
        yield return Ate(() => EstadoDaUnidade.De(perto).Pressa == 1f, 5f);
    }

    [UnityTest]
    public IEnumerator Should_ThiefFlee_WithFullBag([Values] bool pego)
    {
        yield return Abrir("gelo_1");
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        ondas.enabled = false;
        OuroManager.Instance.SetOuro(100);
        var rota = new GameObject("Rota").transform;
        foreach (float x in new[] { 0f, 3f, 6f })
        {
            var p = new GameObject("Ponto").transform;
            p.SetParent(rota);
            p.position = new Vector3(x, 60f);
        }
        var m = Chefe<MobLadraoMor>(0f, 60f);
        m.Reforco = true; // sem o pagamento da morte
        m.GetComponent<MovimentoUnidade>().DefinirRota(rota);
        yield return new WaitForSeconds(0.5f);
        for (int i = 0; i < 3; i++) m.DanoNoCastelo();
        Assert.IsFalse(m.Fugindo, "saco ainda cabe mais");
        m.DanoNoCastelo();
        Assert.IsTrue(m.Fugindo);
        m.DanoNoCastelo();
        Assert.AreEqual(52, OuroManager.Instance.GetOuro(), "fugindo nao rouba mais");
        if (pego) m.ReceberDanoSemProcs(99999);
        yield return Ate(() => m == null, 4f);
        Assert.AreEqual(pego ? 100 : 52, OuroManager.Instance.GetOuro());
    }

    [UnityTest]
    public IEnumerator Should_HarpyQueenThrowTroop_OutOfItsPost()
    {
        UnidadeController alvo = Tropa(6f);
        yield return null;
        Chefe<MobRainhaHarpia>();
        yield return Ate(() => alvo.transform.position.x > 9f && !alvo.enabled, 3f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
    }

    [UnityTest]
    public IEnumerator Should_SerpentTrail_SpeedUpAllies_ButNotItself()
    {
        var m = Chefe<MobSerpenteAncia>();
        UnidadeController aliado = Mob("Morsa/MobMorsa", 1f), longe = Mob("Morsa/MobMorsa", 20f);
        yield return null;
        m.transform.position = new Vector3(8f, 0f); // o rastro ficou para tras
        yield return Ate(() => EstadoDaUnidade.De(aliado).Pressa > 1.3f, 1f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(longe).Pressa);
        Assert.AreEqual(1f, EstadoDaUnidade.De(m).Pressa);
    }

    [UnityTest]
    public IEnumerator Should_BlizzardLady_ShortenTowers_AndGiveRangeBack()
    {
        TorreController torre = Torre(5f);
        yield return null;
        float normal = torre.Alcance;
        var m = Chefe<MobDamaNevasca>();
        yield return Ate(() => torre.Alcance < normal * 0.6f, 1f);
        torre.EncurtarAlcance(0.55f, 0.1f);
        Assert.Greater(torre.Alcance, normal * 0.5f, "duas nevascas nao somam");
        Object.Destroy(m.gameObject);
        yield return Ate(() => Mathf.Approximately(torre.Alcance, normal), 6f);
    }

    [UnityTest]
    public IEnumerator Should_AdmiralBarrier_StopShots_ButNotBlades()
    {
        UnidadeController aliado = Mob("Mamute/MobMamute", 3f);
        var m = Chefe<MobMorsaAlmirante>();
        yield return new WaitForSeconds(0.3f);
        Assert.IsFalse(EstadoDaUnidade.Barrado(m), "inteiro, nao precisa");
        m.ReceberDanoSemProcs(50);
        yield return Ate(() => EstadoDaUnidade.Barrado(aliado), 1f);
        foreach (UnidadeController u in new[] { m, aliado })
        {
            int antes = u.GetVidaAtual();
            bool Acerta(bool tiro) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, 20, PedidoDanoFlutuante.Criar(20, TipoDanoCombate.Magico), false, tiro: tiro);
            Assert.IsFalse(Acerta(true));
            Assert.AreEqual(antes, u.GetVidaAtual());
            Assert.IsTrue(Acerta(false));
            Assert.Less(u.GetVidaAtual(), antes);
        }
        yield return Ate(() => !EstadoDaUnidade.Barrado(aliado), 5f);
    }

    [UnityTest]
    public IEnumerator Should_RealTowerShot_StopAtBarrier()
    {
        UnidadeController alvo = Mob("Mamute/MobMamute", 3f);
        yield return null;
        int cheio = alvo.GetVidaAtual();
        EstadoDaUnidade.De(alvo).Proteger(1f);
        TiroDeTorre.Criar(Vector3.zero, alvo.transform, TipoTorre.Besta, 30, null, 1f);
        yield return new WaitForSeconds(0.6f);
        Assert.AreEqual(cheio, alvo.GetVidaAtual());
        yield return new WaitForSeconds(0.6f);
        TiroDeTorre.Criar(Vector3.zero, alvo.transform, TipoTorre.Besta, 30, null, 1f);
        yield return Ate(() => alvo.GetVidaAtual() < cheio, 1f);
    }

    [UnityTest]
    public IEnumerator Should_IpupiaraKing_PullManyAtOnce()
    {
        UnidadeController[] tropas = { Tropa(6f), Tropa(-6f), Tropa(0f, 3.5f) };
        yield return null;
        var m = Chefe<MobIpupiaraRei>();
        yield return Ate(() => tropas.All(u => Vector2.Distance(u.transform.position, m.transform.position) < 2.6f), 3f);
    }

    [UnityTest]
    public IEnumerator Should_ElderCapelobo_GrowWithEachDeadTroop_UntilLimit()
    {
        var m = Chefe<MobCapeloboAnciao>();
        UnidadeController[] tropas = Enumerable.Range(0, 10).Select(i => Tropa(3f, i * 0.2f)).ToArray();
        UnidadeController aliado = Mob("Morsa/MobMorsa", 2f), longe = Tropa(40f);
        yield return null;
        m.ReceberDanoSemProcs(300);
        int vida = m.GetVidaAtual(), dano = m.GetDanoAtaque();
        aliado.ReceberDanoSemProcs(99999);
        longe.ReceberDanoSemProcs(99999);
        Assert.AreEqual(0, m.Almas, "so conta tropa do jogador, e por perto");
        tropas[0].ReceberDanoSemProcs(99999);
        Assert.Greater(m.GetVidaAtual(), vida);
        Assert.Greater(m.GetDanoAtaque(), dano);
        foreach (UnidadeController u in tropas.Skip(1)) u.ReceberDanoSemProcs(99999);
        Assert.AreEqual(8, m.Almas);
        Assert.Less(m.transform.localScale.x, 1.3f);
    }

    [UnityTest]
    public IEnumerator Should_FrozenGeneral_ReturnPartOfDamage_ToWhoIsClose()
    {
        var m = Chefe<MobGeneralCongelado>();
        UnidadeController perto = Tropa(2f), longe = Tropa(8f);
        yield return new WaitForFixedUpdate();
        yield return null;
        m.PerderVida(100, false);
        Assert.AreEqual(970, perto.GetVidaAtual());
        Assert.AreEqual(1000, longe.GetVidaAtual());
        Object.Destroy(perto.gameObject);
        yield return null;
        m.PerderVida(100, false);
        Assert.AreEqual(1000, longe.GetVidaAtual(), "de longe nao volta");
    }

    [UnityTest]
    public IEnumerator Should_SiegeMammoth_IgnoreTroops_AndHitWallTwice()
    {
        UnidadeController alvo = Tropa(2f);
        yield return null;
        var m = Chefe<MobMamuteCerco>();
        yield return Ate(() => alvo.GetVidaAtual() < 1000 && alvo.transform.position.x > 3.5f, 2f);
        Assert.IsFalse(m.GetComponent<SistemaIAUnidade>().enabled, "nao para para brigar");
        Assert.AreNotEqual(0, m.GetComponent<Rigidbody2D>().excludeLayers & LayerMask.GetMask("Jogador"), "ninguem segura");
        Assert.AreEqual(m.GetDanoAtaque() * 2, m.DanoNoCastelo());
    }

    // ─── Natural ───

    private static T[] Vivos<T>() where T : UnidadeController => Object.FindObjectsByType<T>(FindObjectsSortMode.None).Where(u => u.EstaVivo).ToArray();

    private static IEnumerator MapaVazio()
    {
        yield return Abrir("natural_1");
        Object.FindFirstObjectByType<WaveManager>().enabled = false;
    }

    private static Transform Rota(float y, params float[] xs)
    {
        var rota = new GameObject("Rota").transform;
        foreach (float x in xs)
        {
            var p = new GameObject("Ponto").transform;
            p.SetParent(rota);
            p.position = new Vector3(x, y);
        }
        return rota;
    }

    [UnityTest]
    public IEnumerator Should_RatKing_CallRats_WhileAlive_UpToLimit()
    {
        yield return MapaVazio();
        Time.timeScale = 4f;
        var m = Chefe<MobReiRato>(0f, 60f);
        yield return Ate(() => Vivos<MobRato>().Length == 2, 3f);
        Assert.IsTrue(Vivos<MobRato>().All(r => r.Reforco), "nao pagam ouro");
        yield return Ate(() => Vivos<MobRato>().Length == 6, 20f);
        yield return new WaitForSeconds(9f);
        Assert.AreEqual(6, Vivos<MobRato>().Length, "no maximo seis de pe");
        Vivos<MobRato>()[0].ReceberDanoSemProcs(99999);
        yield return Ate(() => Vivos<MobRato>().Length > 5, 9f);
        m.ReceberDanoSemProcs(99999);
        foreach (MobRato r in Vivos<MobRato>()) r.ReceberDanoSemProcs(99999);
        yield return new WaitForSeconds(9f);
        Assert.IsEmpty(Vivos<MobRato>(), "sem rei, ninguem chama");
    }

    [UnityTest]
    public IEnumerator Should_AntQueenEgg_Hatch_UnlessBroken([Values] bool quebra)
    {
        yield return MapaVazio();
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        var m = Chefe<MobFormigaRainha>(0f, 60f);
        yield return Ate(() => Vivos<MobOvo>().Length == 1, 3f);
        MobOvo ovo = Vivos<MobOvo>()[0];
        Object.Destroy(m.gameObject);
        yield return null;
        CollectionAssert.Contains(ondas.InimigosVivos, ovo.gameObject, "a onda espera pelo ovo");
        Time.timeScale = 4f;
        if (quebra) ovo.ReceberDanoSemProcs(99999);
        yield return Ate(() => ovo == null, 8f);
        yield return new WaitForSeconds(1f);
        Assert.AreEqual(quebra ? 0 : 2, Vivos<MobFormiga>().Length);
    }

    [UnityTest]
    public IEnumerator Should_EggStayInPlace_AndLetEnemiesPass()
    {
        yield return MapaVazio();
        var ovo = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Largados/MobOvo.prefab"), new Vector3(3f, 60f), Quaternion.identity);
        UnidadeController rato = Mob("Rato/MobRato", 0f, 60f);
        rato.GetComponent<MovimentoUnidade>().DefinirRota(Rota(60f, 0f, 9f));
        yield return Ate(() => rato.transform.position.x > 6f, 4f);
        Assert.AreEqual(3f, ovo.transform.position.x, 0.01f);
        Assert.AreEqual(60f, ovo.transform.position.y, 0.01f);
    }

    [UnityTest]
    public IEnumerator Should_WarBoar_RunThroughDefense_HurtingEachTroopOnce()
    {
        UnidadeController[] tropas = { Tropa(4f), Tropa(7f) };
        yield return null;
        var m = Chefe<MobJavaliGuerra>();
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(0f, 0f, 40f));
        yield return Ate(() => m.transform.position.x > 10f, 3f);
        yield return new WaitForSeconds(0.3f);
        foreach (UnidadeController u in tropas) Assert.AreEqual(1000 - 24, u.GetVidaAtual(), "uma vez cada");
        Assert.IsFalse(m.Defender(), "correndo ainda apanha");
    }

    [UnityTest]
    public IEnumerator Should_WaspQueenNest_ReleaseThreeWasps_UnlessBroken([Values] bool quebra)
    {
        yield return MapaVazio();
        var m = Chefe<MobRainhaVespa>(0f, 60f);
        Assert.IsTrue(m.AtacaDeLonge);
        yield return Ate(() => Vivos<MobNinho>().Length == 1, 3f);
        Assert.IsTrue(m.Voa);
        MobNinho ninho = Vivos<MobNinho>()[0];
        Object.Destroy(m.gameObject);
        Time.timeScale = 4f;
        yield return Ate(() => Vivos<MobVespa>().Length == 1, 6f);
        if (quebra) ninho.ReceberDanoSemProcs(99999);
        yield return new WaitForSeconds(10f);
        Assert.AreEqual(quebra ? 1 : 3, Vivos<MobVespa>().Length);
        Assert.IsTrue(ninho == null, "vazio, se desfaz: a onda nao fica presa");
    }

    [UnityTest]
    public IEnumerator Should_WaspQueenNest_FallOnTheRoad_EvenWhenSheIsOff()
    {
        yield return MapaVazio();
        var m = Chefe<MobRainhaVespa>(0f, 60f);
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(64f, -50f, 50f));
        yield return Ate(() => Vivos<MobNinho>().Length == 1, 3f);
        Assert.AreEqual(64f, Vivos<MobNinho>()[0].transform.position.y, 0.3f);
    }

    [UnityTest]
    public IEnumerator Should_LeaveMelee_WhenTheTargetIsGone()
    {
        UnidadeController tropa = Tropa(0.4f), fera = Mob("Lobo/MobLobo", 0f, 0f, ia: true);
        var ia = fera.GetComponent<SistemaIAUnidade>();
        ia.alcanceDeteccao = 12f;
        yield return Ate(() => ia.Estado == EstadoIA.Combate, 2f);
        tropa.transform.position = new Vector3(9f, 0f); // foi embora sem contato que avise
        yield return new WaitForFixedUpdate();
        yield return Ate(() => fera.transform.position.x > 5f, 5f);
    }

    [UnityTest]
    public IEnumerator Should_ToadSwallowOneTroop_AndGiveItBack_WhenItFalls()
    {
        UnidadeController perto = Tropa(3f), outra = Tropa(4.5f);
        perto.gameObject.AddComponent<MovimentoUnidade>();
        var ia = perto.gameObject.AddComponent<SistemaIAUnidade>();
        yield return null;
        var m = Chefe<MobSapoBoi>();
        yield return Ate(() => m.Engolida == perto, 2f);
        Assert.IsFalse(perto.gameObject.activeInHierarchy);
        yield return new WaitForSeconds(7f);
        Assert.IsTrue(outra.gameObject.activeInHierarchy, "uma por vez");
        Vector3 onde = m.transform.position;
        m.ReceberDanoSemProcs(99999);
        Assert.IsTrue(perto.gameObject.activeInHierarchy && perto.EstaVivo);
        Assert.Less(Vector2.Distance(onde, perto.transform.position), 0.1f);
        Assert.AreEqual(1000, perto.GetVidaAtual());
        UnidadeController rato = Mob("Rato/MobRato", perto.transform.position.x + 4f, perto.transform.position.y);
        yield return Ate(() => ia.AlvoAtual == rato, 2f); // voltou a enxergar
    }

    [UnityTest]
    public IEnumerator Should_GhostTiger_BeUnseen_UntilItAttacks()
    {
        var m = Chefe<MobTigreFantasma>();
        yield return null;
        Assert.IsTrue(EstadoDaUnidade.Invisivel(m));
        UnidadeController alvo = Tropa(7f);
        yield return Ate(() => alvo.GetVidaAtual() < 1000 && alvo.GetVidaAtual() > 0, 3f);
        Assert.IsFalse(EstadoDaUnidade.Invisivel(m), "atacou, apareceu");
        Object.Destroy(alvo.gameObject);
        yield return new WaitForSeconds(2f);
        Assert.IsFalse(EstadoDaUnidade.Invisivel(m), "da tempo de bater nele");
        yield return Ate(() => EstadoDaUnidade.Invisivel(m), 3f);
    }

    [UnityTest]
    public IEnumerator Should_AmazonQueenShield_HoldAnyHit_UntilItBreaks()
    {
        UnidadeController perto = Mob("Mamute/MobMamute", 3f), longe = Mob("Mamute/MobMamute", 20f);
        yield return null;
        var m = Chefe<MobRainhaAmazona>();
        yield return null;
        yield return null;
        bool Bate(UnidadeController u, int dano) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Magico), false, golpe: false);
        int cheio = perto.GetVidaAtual(), segura = Mathf.RoundToInt(perto.vidaMaxima * 0.4f);
        Assert.IsFalse(Bate(perto, 10));
        Assert.AreEqual(cheio, perto.GetVidaAtual());
        Assert.IsTrue(Bate(perto, segura));
        Assert.AreEqual(cheio - 10, perto.GetVidaAtual(), "so passa o que o escudo nao aguenta");
        Bate(perto, 10);
        Assert.AreEqual(cheio - 20, perto.GetVidaAtual(), "quebrou");
        foreach (UnidadeController u in new[] { longe, m })
        {
            int antes = u.GetVidaAtual();
            Assert.IsTrue(Bate(u, 10));
            Assert.Less(u.GetVidaAtual(), antes);
        }
    }

    [UnityTest]
    public IEnumerator Should_OldSaci_SwapPlaceAndRoad_AfterBeingHurt()
    {
        Transform rota = Rota(0f, 40f, 200f);
        var m = Chefe<MobSaciVelho>();
        UnidadeController outro = Mob("Mamute/MobMamute", 30f);
        MovimentoUnidade dele = outro.GetComponent<MovimentoUnidade>(), seu = m.GetComponent<MovimentoUnidade>();
        foreach (MovimentoUnidade mov in new[] { dele, seu }) mov.DefinirRota(rota);
        yield return new WaitForSeconds(0.5f);
        Assert.Less(m.transform.position.x, 15f, "inteiro, nao troca");
        m.ReceberDanoSemProcs(10);
        float x = m.transform.position.x;
        yield return Ate(() => m.transform.position.x > 20f, 2f);
        Assert.Less(outro.transform.position.x, x + 15f);
        Assert.Less(seu.CalcularDistanciaRestanteNaRota(), dele.CalcularDistanciaRestanteNaRota());
    }

    [UnityTest]
    public IEnumerator Should_CentaurCaptain_SendEveryoneToTheMarkedTroop()
    {
        UnidadeController marcada = Tropa(5f), isca = Tropa(-3f, 1f);
        yield return null;
        UnidadeController[] feras = { Mob("Morsa/MobMorsa", -2f, 3f, ia: true), Mob("Morsa/MobMorsa", -2f, -3f, ia: true) };
        yield return new WaitForSeconds(0.5f);
        Assert.IsTrue(feras.All(f => f.GetComponent<SistemaIAUnidade>().AlvoAtual == isca), "antes, cada um vai no mais perto");
        Chefe<MobCentauroCapitao>(3f);
        yield return Ate(() => EstadoDaUnidade.Marcada(marcada), 1f);
        yield return new WaitForSeconds(0.6f);
        Assert.IsTrue(feras.All(f => f.GetComponent<SistemaIAUnidade>().AlvoAtual == marcada));
    }

    [UnityTest]
    public IEnumerator Should_ElderCurupira_TurnTroop_ThenGiveItBack([Values] bool cai)
    {
        UnidadeController virada = Tropa(3f), amiga = Tropa(30f);
        virada.gameObject.AddComponent<MovimentoUnidade>();
        var ia = virada.gameObject.AddComponent<SistemaIAUnidade>();
        yield return null;
        var m = Chefe<MobCurupiraAnciao>();
        yield return Ate(() => EstadoDaUnidade.EstaVirada(virada), 2f);
        Assert.AreEqual((Faccao.Inimigo, LayerMask.NameToLayer("Inimigo")), (virada.faccao, virada.gameObject.layer));
        amiga.transform.position = virada.transform.position + Vector3.right * 1.5f;
        yield return Ate(() => amiga.GetVidaAtual() < 1000, 4f);
        Assert.AreEqual(amiga, ia.AlvoAtual);
        if (cai) m.ReceberDanoSemProcs(99999);
        yield return Ate(() => !EstadoDaUnidade.EstaVirada(virada), cai ? 0.5f : 7f);
        Assert.AreEqual((Faccao.Jogador, LayerMask.NameToLayer("Jogador")), (virada.faccao, virada.gameObject.layer));
        yield return new WaitForSeconds(0.2f);
        Assert.AreNotEqual(amiga, ia.AlvoAtual, "larga a amiga");
    }

    [UnityTest]
    public IEnumerator Should_TurnedTroop_DieAsPlayers_AndTowersSpareIt()
    {
        UnidadeController virada = Tropa(4f);
        TorreController torre = Torre(0f);
        var chefe = Mob("Mamute/MobMamute", 60f);
        yield return null;
        EstadoDaUnidade.De(virada).Virar(chefe, 10f);
        yield return new WaitForSeconds(2f);
        Assert.AreEqual(1000, virada.GetVidaAtual(), "a torre poupa a tropa");
        Faccao caiu = Faccao.Inimigo;
        void Ver(UnidadeController u) => caiu = u.faccao;
        UnidadeController.OnUnidadeMorreu += Ver;
        virada.ReceberDanoSemProcs(99999);
        UnidadeController.OnUnidadeMorreu -= Ver;
        Assert.AreEqual(Faccao.Jogador, caiu, "nao paga ouro nem experiencia");
    }

    // ─── Magma ───

    private static bool Queimando(UnidadeController u) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Queimadura);

    [UnityTest]
    public IEnumerator Should_FakeImps_VanishAtTheFirstHit_AndComeAgain()
    {
        yield return MapaVazio();
        var m = Chefe<MobDiabreteMor>(0f, 60f);
        yield return Ate(() => Vivos<MobDiabreteMor>().Length == 3, 3f);
        yield return null;
        yield return null;
        MobDiabreteMor[] falsas = Vivos<MobDiabreteMor>().Where(d => d.Falsa).ToArray();
        Assert.AreEqual(2, falsas.Length);
        Assert.IsFalse(m.Falsa);
        int cairam = 0;
        void Ver(UnidadeController u) => cairam++;
        UnidadeController.OnUnidadeMorreu += Ver;
        foreach (MobDiabreteMor f in falsas)
        {
            Assert.LessOrEqual(f.GetDanoAtaque(), 1, "quase nao fere");
            Bater(f);
        }
        UnidadeController.OnUnidadeMorreu -= Ver;
        Assert.AreEqual(0, cairam, "nao paga nem conta no bestiario");
        yield return null;
        Assert.AreEqual(m, Vivos<MobDiabreteMor>().Single());
        Bater(m);
        Assert.IsTrue(m.EstaVivo, "o de verdade aguenta");
        Time.timeScale = 4f;
        yield return Ate(() => Vivos<MobDiabreteMor>().Length == 3, 12f);
        yield return new WaitForSeconds(10f);
        Assert.AreEqual(3, Vivos<MobDiabreteMor>().Length, "falsa nao cria falsa");
    }

    [UnityTest]
    public IEnumerator Should_BatKing_DrinkFromThreeTroops()
    {
        UnidadeController[] tropas = { Tropa(2f), Tropa(3f), Tropa(4f), Tropa(5f) };
        yield return null;
        var m = Chefe<MobMorcegoRei>();
        yield return null;
        Assert.IsTrue(m.Voa);
        m.ReceberDanoSemProcs(100);
        int ferido = m.GetVidaAtual();
        yield return Ate(() => tropas[0].GetVidaAtual() < 1000, 2f);
        Assert.AreEqual(3, tropas.Count(t => t.GetVidaAtual() < 1000));
        Assert.AreEqual(1000, tropas[3].GetVidaAtual(), "a mais longe escapa");
        Assert.AreEqual(ferido + 3 * m.GetDanoAtaque(), m.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_WarlordRage_OnlyWithLittleLife()
    {
        var m = Chefe<MobOrcSenhor>();
        yield return new WaitForSeconds(0.5f);
        int normal = m.GetDanoAtaque();
        float ritmo = m.GetIntervaloAtaque();
        m.ReceberDanoSemProcs(m.vidaMaxima / 2);
        yield return new WaitForSeconds(0.5f);
        Assert.AreEqual(normal, m.GetDanoAtaque(), "com meia vida ainda esta calmo");
        m.ReceberDanoSemProcs(m.vidaMaxima / 5);
        yield return Ate(() => m.GetDanoAtaque() > normal * 1.5f, 1f);
        Assert.Less(m.GetIntervaloAtaque(), ritmo * 0.7f);
        Assert.Greater(EstadoDaUnidade.De(m).Pressa, 1.4f);
        m.CurarVida(9999);
        yield return Ate(() => m.GetDanoAtaque() == normal, 5f);
    }

    [UnityTest]
    public IEnumerator Should_CerberusBite_ThreeTroopsAtOnce()
    {
        UnidadeController[] tropas = { Tropa(1.5f), Tropa(0f, 1.2f), Tropa(-2f), Tropa(-3f), Tropa(9f) };
        var m = Chefe<MobCerbero>();
        yield return null;
        m.chance = 1f;
        m.ExecutarAtaqueIA(tropas[0]);
        yield return Ate(() => tropas[0].GetVidaAtual() < 1000, 2f);
        CollectionAssert.AreEqual(new[] { true, true, true, false, false }, tropas.Select(t => t.GetVidaAtual() < 1000).ToArray());
        Assert.IsTrue(Queimando(tropas[0]));
    }

    [UnityTest]
    public IEnumerator Should_SalamanderQueenLava_BurnWhoStepsOnIt_AndDryUpWithHer()
    {
        static int Pocas() => Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Count(e => e.name == "Efeito_lava");
        var m = Chefe<MobSalamandraRainha>();
        yield return Ate(() => Pocas() == 1, 1f);
        yield return new WaitForSeconds(0.7f);
        Assert.AreEqual(1, Pocas(), "parada, uma so");
        m.transform.position = new Vector3(12f, 0f);
        yield return Ate(() => Pocas() == 2, 1f);
        UnidadeController pisou = Tropa(0.5f), fora = Tropa(5f);
        yield return Ate(() => Queimando(pisou), 1f);
        Assert.IsFalse(Queimando(fora));
        m.ReceberDanoSemProcs(99999);
        yield return Ate(() => m == null, 1f);
        yield return null;
        Assert.AreEqual(0, Pocas());
    }

    [UnityTest]
    public IEnumerator Should_HighCultist_BurnTheWeakestAlly_ToHeal()
    {
        UnidadeController forte = Mob("Mamute/MobMamute", 3f), fraco = Mob("Morsa/MobMorsa", -3f);
        var m = Chefe<MobSumoCultista>();
        yield return new WaitForSeconds(0.6f);
        Assert.IsTrue(fraco.EstaVivo, "inteiro, nao sacrifica");
        m.ReceberDanoSemProcs(m.vidaMaxima / 2);
        int ferido = m.GetVidaAtual(), dele = fraco.GetVidaAtual();
        yield return Ate(() => m.GetVidaAtual() > ferido, 2f);
        Assert.IsTrue(fraco == null || !fraco.EstaVivo);
        Assert.IsTrue(forte.EstaVivo);
        Assert.AreEqual(Mathf.Min(m.vidaMaxima, ferido + Mathf.Max(dele, Mathf.RoundToInt(m.vidaMaxima * 0.15f))), m.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_HighCultist_NotHeal_Alone()
    {
        var m = Chefe<MobSumoCultista>();
        yield return null;
        m.ReceberDanoSemProcs(m.vidaMaxima / 2);
        int ferido = m.GetVidaAtual();
        yield return new WaitForSeconds(1.2f);
        Assert.AreEqual(ferido, m.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_InfernalMule_CircleAndBurn_ThenTakeTheRoadAgain()
    {
        UnidadeController[] tropas = { Tropa(4f), Tropa(3f, 3f), Tropa(3f, -3f) };
        yield return null;
        var m = Chefe<MobMulaInfernal>();
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(0f, 0f, 60f));
        float cima = 0f, baixo = 0f, esquerda = 0f;
        for (float t = 0f; t < 1.7f; t += Time.deltaTime)
        {
            Vector3 p = m.transform.position;
            (cima, baixo, esquerda) = (Mathf.Max(cima, p.y), Mathf.Min(baixo, p.y), Mathf.Min(esquerda, p.x));
            yield return null;
        }
        Assert.Greater(cima - baixo, 2.5f, "deu a volta");
        Assert.Less(esquerda, -1.5f, "voltou por tras");
        Assert.IsTrue(tropas.Any(t => t.GetVidaAtual() < 1000 && Queimando(t)));
        foreach (UnidadeController t in tropas) Object.Destroy(t.gameObject);
        yield return Ate(() => m.transform.position.x > 8f, 4f);
        Assert.AreEqual(0, m.GetComponent<Rigidbody2D>().excludeLayers & LayerMask.GetMask("Jogador"), "volta a esbarrar na defesa");
    }

    [UnityTest]
    public IEnumerator Should_BlueElemental_TurnFireIntoLife()
    {
        var m = Chefe<MobElementalAzul>();
        yield return null;
        bool Leva(TipoDanoCombate tipo) => ServicoAplicacaoDano.Aplicar(m, m.transform.position, 50, PedidoDanoFlutuante.Criar(50, tipo), false);
        m.ReceberDanoSemProcs(200);
        int antes = m.GetVidaAtual();
        Assert.IsFalse(Leva(TipoDanoCombate.Fogo));
        Assert.AreEqual(antes + 50, m.GetVidaAtual());
        for (int i = 0; i < 9; i++) Leva(TipoDanoCombate.Fogo);
        Assert.AreEqual(m.vidaMaxima, m.GetVidaAtual(), "nao passa do maximo");
        Assert.IsTrue(Leva(TipoDanoCombate.Magico));
        Assert.Less(m.GetVidaAtual(), m.vidaMaxima);
    }

    [UnityTest]
    public IEnumerator Should_VolcanoTurtle_BeSafeInShell_ThenRainStones_WhereTroopsStood()
    {
        UnidadeController parada = Tropa(4f), saiu = Tropa(-5f);
        var m = Chefe<MobTartarugaVulcao>();
        yield return new WaitForSeconds(0.5f);
        Assert.IsFalse(m.Fechada, "inteira, nao se fecha");
        m.ReceberDanoSemProcs(50);
        yield return Ate(() => m.Fechada, 1f);
        int vida = m.GetVidaAtual();
        Assert.IsFalse(Bater(m));
        Assert.AreEqual(vida, m.GetVidaAtual());
        yield return Ate(() => !m.Fechada, 3.5f);
        Assert.IsTrue(Bater(m));
        yield return Ate(() => Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Count(e => e.name == "Efeito_bala_d00") == 2, 2f);
        Assert.AreEqual(1000, parada.GetVidaAtual(), "a pedra ainda esta caindo");
        saiu.transform.position = new Vector3(-12f, 0f);
        yield return Ate(() => parada.GetVidaAtual() < 1000, 2f);
        yield return new WaitForSeconds(0.6f);
        Assert.AreEqual(1000, saiu.GetVidaAtual(), "quem sai do lugar escapa");
    }

    [UnityTest]
    public IEnumerator Should_AncestralBoitata_BlindEveryTowerAround_ForAWhile()
    {
        TorreController[] perto = { Torre(4f), Torre(-6f) };
        TorreController longe = Torre(30f);
        yield return null;
        var m = Chefe<MobBoitataAncestral>();
        yield return Ate(() => perto.All(t => t.Enfeiticada), 2f);
        Assert.IsFalse(longe.Enfeiticada);
        yield return new WaitForSeconds(1f);
        int vida = m.GetVidaAtual();
        yield return new WaitForSeconds(1f);
        Assert.AreEqual(vida, m.GetVidaAtual(), "cegas, nao atiram");
        yield return Ate(() => perto.All(t => !t.Enfeiticada), 3f);
        yield return Ate(() => m.GetVidaAtual() < vida, 4f);
    }

    // ─── Deserto ───

    private static UnidadeController TropaOlhando(float x, float y, Vector2 para)
    {
        UnidadeController u = Tropa(x, y);
        u.gameObject.AddComponent<AnimadorCriatura>().OlharPara((Vector2)u.transform.position + para);
        return u;
    }

    private static bool Envenenada(UnidadeController u) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Veneno);

    [UnityTest]
    public IEnumerator Should_SkeletonKing_RiseFromBones_UnlessBroken([Values] bool quebra)
    {
        var m = Chefe<MobEsqueletoRei>();
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(0f, 0f, 90f));
        yield return new WaitForSeconds(0.3f);
        int cairam = 0;
        void Ver(UnidadeController u) => cairam++;
        UnidadeController.OnUnidadeMorreu += Ver;
        Time.timeScale = 3f;
        for (int vez = 0; vez < 2; vez++)
        {
            m.ReceberDanoSemProcs(99999);
            Assert.IsTrue(m.EmOssos && m.EstaVivo, "desmonta em vez de morrer");
            Assert.AreEqual(0, m.DanoNoCastelo(), "osso no chao nao bate na muralha");
            Vector3 aqui = m.transform.position;
            yield return new WaitForSeconds(2f);
            Assert.AreEqual(AcaoCriatura.Morrer, m.GetComponent<AnimadorCriatura>().Acao);
            Assert.Less(Vector2.Distance(aqui, m.transform.position), 0.15f, "nao anda, so termina o passo");
            if (quebra) break;
            yield return Ate(() => !m.EmOssos, 6f);
            Assert.AreEqual(m.vidaMaxima / 2, m.GetVidaAtual());
            yield return Ate(() => m.transform.position.x > aqui.x + 1f, 2f);
        }
        Assert.AreEqual(0, cairam);
        if (quebra) m.ReceberDanoSemProcs(m.vidaMaxima / 2);
        UnidadeController.OnUnidadeMorreu -= Ver;
        Assert.AreEqual(quebra ? 1 : 0, cairam);
        Assert.AreEqual(!quebra, m.EstaVivo);
    }

    [UnityTest]
    public IEnumerator Should_GoldenScarab_OnlyBleedFromBehind()
    {
        var m = Chefe<MobEscaravelhoDourado>();
        yield return null;
        m.GetComponent<AnimadorCriatura>().OlharPara(new Vector2(10f, 0f));
        bool De(float x, float y, bool golpe = true) => ServicoAplicacaoDano.Aplicar(m, m.transform.position, 10, PedidoDanoFlutuante.Criar(10, TipoDanoCombate.Magico), false, golpe, de: new Vector2(x, y));
        foreach ((float x, float y) in new[] { (5f, 0f), (4f, 2f), (0f, 5f), (0f, -5f) }) Assert.IsFalse(De(x, y), x + " " + y);
        Assert.AreEqual(m.vidaMaxima, m.GetVidaAtual());
        Assert.IsTrue(De(-5f, 0f));
        int antes = m.GetVidaAtual();
        Assert.Less(antes, m.vidaMaxima);
        Assert.IsTrue(De(5f, 0f, golpe: false), "o veneno que ja esta no corpo passa");
        Assert.IsTrue(Bater(m), "poder que cai do ceu passa");
        UnidadeController frente = Tropa(1.5f), costas = Tropa(-1.5f);
        frente.danoBase = costas.danoBase = 20;
        yield return null;
        m.GetComponent<AnimadorCriatura>().OlharPara(new Vector2(10f, 0f));
        antes = m.GetVidaAtual();
        frente.ExecutarAtaqueIA(m);
        yield return new WaitForSeconds(0.1f);
        Assert.AreEqual(antes, m.GetVidaAtual());
        costas.ExecutarAtaqueIA(m);
        yield return Ate(() => m.GetVidaAtual() < antes, 1f);
    }

    [UnityTest]
    public IEnumerator Should_TowerShot_StopAtScarabFront_AndHitItsBack()
    {
        var m = Chefe<MobEscaravelhoDourado>();
        yield return null;
        foreach (float lado in new[] { 1f, -1f })
        {
            m.GetComponent<AnimadorCriatura>().OlharPara(new Vector2(10f * lado, 0f)); // a torre esta a direita
            int antes = m.GetVidaAtual();
            TiroDeTorre.Criar(new Vector3(6f, 1f), m.transform, TipoTorre.Besta, 30, null, 1f);
            yield return new WaitForSeconds(0.7f);
            Assert.AreEqual(lado > 0f, m.GetVidaAtual() == antes);
        }
    }

    [UnityTest]
    public IEnumerator Should_VultureKing_TakeOff_WithLittleLife()
    {
        UnidadeController espada = Tropa(1.5f);
        var m = Chefe<MobAbutreRei>();
        yield return new WaitForSeconds(0.3f);
        Assert.IsFalse(m.Voa);
        Assert.IsTrue(espada.Alcanca(m), "no chao, a espada pega");
        m.ReceberDanoSemProcs(Mathf.RoundToInt(m.vidaMaxima * 0.6f));
        yield return Ate(() => m.Voa, 0.5f);
        Assert.IsFalse(espada.Alcanca(m));
        yield return new WaitForSeconds(0.8f);
        Assert.Greater(m.GetComponent<CorpoDiferente>().AlturaDoChao, 1.5f);
        m.NotificarAtaque();
        yield return Ate(() => m.GetComponent<CorpoDiferente>().AlturaDoChao < 1f, 0.6f);
        m.CurarVida(9999);
        yield return new WaitForSeconds(0.8f);
        Assert.IsTrue(m.Voa, "nao volta para o chao");
    }

    [UnityTest]
    public IEnumerator Should_EmperorScorpion_PassPoison_FromTroopToTroop()
    {
        UnidadeController[] fila = { Tropa(2f), Tropa(4.5f), Tropa(7f), Tropa(12f) };
        var m = Chefe<MobEscorpiaoImperador>();
        yield return null;
        m.chance = 1f;
        m.ExecutarAtaqueIA(fila[0]);
        yield return Ate(() => Envenenada(fila[0]), 2f);
        yield return Ate(() => Envenenada(fila[2]), 4f);
        Assert.IsTrue(fila[1].GetVidaAtual() < 1000);
        Assert.AreEqual(1000, fila[3].GetVidaAtual(), "longe das outras nao pega");
    }

    [UnityTest]
    public IEnumerator Should_PriestessMummy_ForbidHealing_Around()
    {
        UnidadeController perto = Tropa(4f), longe = Tropa(20f);
        var m = Chefe<MobMumiaSacerdotisa>();
        yield return new WaitForSeconds(0.6f);
        foreach (UnidadeController u in new[] { perto, longe }) { u.ReceberDanoSemProcs(500); u.CurarVida(100); }
        Assert.AreEqual(500, perto.GetVidaAtual());
        Assert.AreEqual(600, longe.GetVidaAtual());
        m.ReceberDanoSemProcs(100);
        int ferida = m.GetVidaAtual();
        m.CurarVida(50);
        Assert.AreEqual(ferida + 50, m.GetVidaAtual(), "so as tropas ficam sem cura");
        Object.Destroy(m.gameObject);
        yield return new WaitForSeconds(0.9f);
        perto.CurarVida(100);
        Assert.AreEqual(600, perto.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_NagaQueen_Petrify_OnlyWhoLooksAtHer()
    {
        UnidadeController olha = TropaOlhando(4f, 0f, Vector2.left), costas = TropaOlhando(-4f, 0f, Vector2.left), lado = TropaOlhando(4f, 2f, Vector2.up), longe = TropaOlhando(20f, 0f, Vector2.left);
        yield return null;
        Chefe<MobNagaRainha>();
        yield return Ate(() => EstadoDaUnidade.De(olha).Presa, 2f);
        Assert.IsTrue(olha.GetComponent<CorpoDiferente>().EhEstatua);
        foreach (UnidadeController u in new[] { costas, lado, longe }) Assert.IsFalse(EstadoDaUnidade.De(u).Presa);
        yield return Ate(() => !EstadoDaUnidade.De(olha).Presa, 3.5f);
        yield return null;
        Assert.IsFalse(olha.GetComponent<CorpoDiferente>().EhEstatua);
    }

    [UnityTest]
    public IEnumerator Should_ElderDriedCorpse_ShareHisWounds_WithOneTroop()
    {
        UnidadeController ligada = Tropa(3f), outra = Tropa(5f);
        var m = Chefe<MobCorpoSecoAnciao>();
        yield return Ate(() => m.Ligada != null, 2f);
        Assert.AreEqual(ligada, m.Ligada);
        int antes = m.GetVidaAtual();
        m.ReceberDanoSemProcs(100);
        Assert.AreEqual(antes - 50, m.GetVidaAtual());
        Assert.AreEqual(950, ligada.GetVidaAtual());
        Assert.AreEqual(1000, outra.GetVidaAtual());
        ligada.transform.position = new Vector3(30f, 0f); // longe, o fio arrebenta
        antes = m.GetVidaAtual();
        m.ReceberDanoSemProcs(100);
        Assert.AreEqual(antes - 100, m.GetVidaAtual());
        ligada.transform.position = new Vector3(3f, 0f);
        ligada.ReceberDanoSemProcs(99999);
        Assert.IsNull(m.Ligada);
    }

    [UnityTest]
    public IEnumerator Should_GreatGenie_NeverRepeatThePower()
    {
        Tropa(3f, 0f, 100000);
        var m = Chefe<MobGenioMaior>();
        Time.timeScale = 8f;
        var vistos = new System.Collections.Generic.List<MobGenioMaior.Poder>();
        for (int i = 0; i < 10; i++)
        {
            MobGenioMaior.Poder? antes = m.Ultimo;
            yield return Ate(() => m.Ultimo != antes, 9f);
            vistos.Add(m.Ultimo.Value);
        }
        Assert.Greater(vistos.Distinct().Count(), 2);
    }

    [UnityTest]
    public IEnumerator Should_GreatGenie_EachPowerDoItsPart()
    {
        var m = Chefe<MobGenioMaior>();
        yield return null;
        m.enabled = false; // so os poderes que o teste pedir
        UnidadeController[] tropas = { Tropa(2f), Tropa(3f), Tropa(4f), Tropa(5f) };
        UnidadeController aliado = Mob("Morsa/MobMorsa", -3f);
        yield return null;
        m.Usar(MobGenioMaior.Poder.Raio);
        CollectionAssert.AreEqual(new[] { false, true, true, true }, tropas.Select(t => t.GetVidaAtual() < 1000).ToArray(), "busca quem esta atras");
        m.Usar(MobGenioMaior.Poder.Gelo);
        CollectionAssert.AreEqual(new[] { true, true, true, false }, tropas.Select(t => ElementosDaUnidade.De(t).Congelada).ToArray());
        m.Usar(MobGenioMaior.Poder.Fogo);
        Assert.IsTrue(Queimando(tropas[3]));
        aliado.ReceberDanoSemProcs(50);
        m.ReceberDanoSemProcs(200);
        int dele = aliado.GetVidaAtual(), meu = m.GetVidaAtual();
        m.Usar(MobGenioMaior.Poder.Vida);
        Assert.Greater(aliado.GetVidaAtual(), dele);
        Assert.Greater(m.GetVidaAtual(), meu);
    }

    [UnityTest]
    public IEnumerator Should_GoldMother_TurnOneTroopIntoGold_ForAWhile()
    {
        UnidadeController perto = TropaOlhando(3f, 0f, Vector2.left), outra = TropaOlhando(5f, 0f, Vector2.left);
        yield return null;
        Chefe<MobMaeDoOuroReal>();
        yield return Ate(() => EstadoDaUnidade.De(perto).Presa, 2f);
        Assert.IsTrue(perto.GetComponent<CorpoDiferente>().EhEstatua);
        Assert.IsFalse(perto.enabled);
        Assert.IsFalse(EstadoDaUnidade.De(outra).Presa);
        yield return Ate(() => perto.enabled && !perto.GetComponent<CorpoDiferente>().EhEstatua, 5f);
    }

    [UnityTest]
    public IEnumerator Should_ColossalWorm_PassUnderTheDefense_AndComeOutAhead()
    {
        UnidadeController frente = Tropa(3f), saida = Tropa(8f);
        yield return null;
        var m = Chefe<MobVermeColossal>();
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(0f, 0f, 60f));
        yield return Ate(() => m.Enterrado, 2f);
        float x = m.transform.position.x;
        int vida = m.GetVidaAtual();
        Assert.IsFalse(Bater(m), "embaixo da terra nada pega");
        Assert.AreEqual(vida, m.GetVidaAtual());
        CollectionAssert.DoesNotContain(Combinacoes.Vizinhos(m.transform.position, 3f, Faccao.Inimigo), m, "nem a torre o encontra");
        yield return Ate(() => !m.Enterrado, 2f);
        Assert.AreEqual(x + 7f, m.transform.position.x, 0.6f);
        Assert.Less(saida.GetVidaAtual(), 1000);
        Assert.AreEqual(1000, frente.GetVidaAtual(), "passou por baixo dela");
        x = m.transform.position.x;
        Object.Destroy(saida.gameObject);
        yield return Ate(() => m.transform.position.x > x + 1f, 3f);
    }

    [UnityTest]
    public IEnumerator Should_ColossalWorm_NotDive_NextToTheCastle()
    {
        Tropa(4f);
        yield return null;
        var m = Chefe<MobVermeColossal>();
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(0f, 0f, 15f));
        for (float t = 0f; t < 1.5f; t += Time.deltaTime)
        {
            Assert.IsFalse(m.Enterrado);
            yield return null;
        }
    }

    // ─── Sombria ───

    private static UnidadeController Prefab(string caminho, float x, float y = 0f)
    {
        var u = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>(caminho), new Vector3(x, y), Quaternion.identity).GetComponent<UnidadeController>();
        u.DefinirFaccaoParaSpawn(Faccao.Jogador);
        if (u.TryGetComponent(out SistemaIAUnidade ia)) ia.enabled = false;
        return u;
    }

    private const string Guerreiro = "Assets/Prefabs/Characters/Humanos/HumanoGuerreiro.prefab", Arqueiro = "Assets/Sprites/Racas/Humanos/HumanoArqueiro.prefab";

    [UnityTest]
    public IEnumerator Should_BlackWidow_DropBabies_WhenHurt_AndWhenItFalls()
    {
        yield return Abrir("sombria_1");
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        ondas.enabled = false;
        var m = Chefe<MobViuvaNegra>(0f, 60f);
        m.GetComponent<MovimentoUnidade>().DefinirRota(Rota(60f, 0f, 90f));
        yield return null;
        MobAranha[] Filhotes() => Object.FindObjectsByType<MobAranha>(FindObjectsSortMode.None).Where(a => a.EstaVivo).ToArray();
        m.ReceberDanoSemProcs(m.vidaMaxima / 20);
        Assert.IsEmpty(Filhotes(), "golpe fraco so junta");
        m.ReceberDanoSemProcs(m.vidaMaxima / 10);
        Assert.AreEqual(1, Filhotes().Length);
        m.ReceberDanoSemProcs(m.vidaMaxima / 5);
        Assert.AreEqual(3, Filhotes().Length);
        Assert.IsTrue(Filhotes().All(f => ondas.InimigosVivos.Contains(f.gameObject) && f.faccao == Faccao.Inimigo && OuroManager.Recompensa(f) == 0), "a onda espera por eles e nao pagam");
        Assert.Less(Filhotes()[0].transform.localScale.x, 0.6f);
        m.ReceberDanoSemProcs(99999);
        Assert.AreEqual(6, Filhotes().Length);
        m.ReceberDanoSemProcs(99999);
        Assert.AreEqual(6, Filhotes().Length, "morre uma vez so");
    }

    [UnityTest]
    public IEnumerator Should_FairyQueen_CharmThreeTowers_TheNearest()
    {
        TorreController[] torres = { Torre(3f), Torre(-4f), Torre(5f), Torre(-8f) };
        yield return null;
        var m = Chefe<MobRainhaFada>();
        yield return Ate(() => torres.Take(3).All(t => t.Enfeiticada), 3f);
        Assert.IsFalse(torres[3].Enfeiticada);
        Assert.IsTrue(m.Voa);
        yield return Ate(() => torres.All(t => !t.Enfeiticada), 4f);
    }

    [UnityTest]
    public IEnumerator Should_GiantZombieCloud_HalveDamage_OnlyInside()
    {
        UnidadeController dentro = Tropa(4f), fora = Tropa(12f);
        dentro.danoBase = fora.danoBase = 20;
        yield return null;
        var m = Chefe<MobZumbiGigante>();
        yield return Ate(() => dentro.GetDanoAtaque() == 10, 3f);
        Assert.AreEqual(20, fora.GetDanoAtaque());
        Object.Destroy(m.gameObject);
        yield return new WaitForSeconds(1f);
        Assert.AreEqual(10, dentro.GetDanoAtaque(), "a nuvem fica sem ele");
        Assert.AreEqual(1000, dentro.GetVidaAtual(), "nao fere");
        dentro.transform.position = new Vector3(-12f, 0f);
        yield return Ate(() => dentro.GetDanoAtaque() == 20, 1.5f);
        yield return Ate(() => Object.FindFirstObjectByType<NuvemPodre>() == null, 7f);
    }

    [UnityTest]
    public IEnumerator Should_ScarecrowKingCrows_SpoilTowerAim_ForAWhile()
    {
        TorreController perto = Torre(4f), longe = Torre(40f);
        yield return null;
        var m = Chefe<MobReiEspantalho>();
        yield return Ate(() => perto.MiraRuim, 3f);
        Assert.IsFalse(longe.MiraRuim);
        Assert.IsFalse(perto.Enfeiticada, "continua atirando");
        Assert.IsFalse(perto.AtrapalharMira(1f, 50f), "nao soma");
        Object.Destroy(m.gameObject);
        yield return Ate(() => !perto.MiraRuim, 6f);
    }

    [UnityTest]
    public IEnumerator Should_TowerShot_MissOnlyWithCrows([Values] bool corvos, [Values(TipoTorre.Besta, TipoTorre.Fogo, TipoTorre.Raio)] TipoTorre tipo)
    {
        UnidadeController alvo = Mob("Mamute/MobMamute", 6f);
        yield return null;
        var tiro = TiroDeTorre.Criar(new Vector3(0f, 1f), alvo.transform, tipo, 30, null, 1f);
        if (corvos) tiro.Desviar();
        yield return Ate(() => tiro == null, 2f);
        Assert.AreEqual(corvos, alvo.GetVidaAtual() == alvo.vidaMaxima);
    }

    [UnityTest]
    public IEnumerator Should_BansheeScream_CutTheSwing_AndStopNewOnes()
    {
        UnidadeController alvo = Mob("Mamute/MobMamute", 1.5f, 20f), cortado = Prefab(Guerreiro, 0f, 20f), livre = Prefab(Guerreiro, 3f, 20f);
        yield return null;
        alvo.vidaMaxima = 99999;
        alvo.CurarVida(99999);
        int vida = alvo.GetVidaAtual();
        cortado.ExecutarAtaqueIA(alvo);
        Assert.Greater(cortado.AtrasoDoGolpe, 0f, "o golpe demora para chegar");
        EstadoDaUnidade.De(cortado).Interromper(1f);
        Assert.AreEqual(AcaoCriatura.Parado, cortado.GetComponent<AnimadorCriatura>().Acao);
        cortado.ExecutarAtaqueIA(alvo);
        Assert.AreEqual(AcaoCriatura.Parado, cortado.GetComponent<AnimadorCriatura>().Acao);
        yield return new WaitForSeconds(0.8f);
        Assert.AreEqual(vida, alvo.GetVidaAtual());
        livre.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() < vida, 1.5f);
        vida = alvo.GetVidaAtual();
        yield return new WaitForSeconds(0.4f);
        cortado.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() < vida, 1.5f);
    }

    [UnityTest]
    public IEnumerator Should_BansheeScream_ReachTroopsAround_AndDropShotsInTheAir()
    {
        UnidadeController perto = Tropa(4f), longe = Tropa(25f);
        var m = Chefe<MobBanshee>();
        m.enabled = false;
        yield return null;
        m.enabled = true;
        yield return null; // comecou o grito
        var naMira = new GameObject("Alvo").transform;
        naMira.position = new Vector3(300f, 3f);
        var tiro = TiroDeTorre.Criar(new Vector3(-2f, 3f), naMira, TipoTorre.Oleo, 1, null, 1f);
        yield return Ate(() => EstadoDaUnidade.SemAtaque(perto), 2f);
        yield return null;
        Assert.IsTrue(tiro == null, "o tiro cai");
        Assert.IsFalse(EstadoDaUnidade.SemAtaque(longe));
        Assert.IsFalse(EstadoDaUnidade.De(perto).Presa, "ainda anda");
        yield return Ate(() => !EstadoDaUnidade.SemAtaque(perto), 3f);
    }

    [UnityTest]
    public IEnumerator Should_ElderMatinta_MakeTroopsMiss_ByChance()
    {
        UnidadeController perto = Tropa(4f), longe = Tropa(25f), alvo = Mob("Mamute/MobMamute", 5f, 3f);
        perto.danoBase = 1;
        yield return null;
        var m = Chefe<MobMatintaAncia>();
        yield return Ate(() => Enumerable.Range(0, 60).Any(_ => EstadoDaUnidade.Errou(perto)), 3f);
        Random.InitState(5);
        Assert.AreEqual(0.45f, Enumerable.Range(0, 400).Count(_ => EstadoDaUnidade.Errou(perto)) / 400f, 0.08f);
        Assert.IsFalse(Enumerable.Range(0, 60).Any(_ => EstadoDaUnidade.Errou(longe)));
        Assert.IsFalse(EstadoDaUnidade.Errou(null));
        Object.Destroy(m.gameObject);
        perto.transform.position = alvo.transform.position + Vector3.left;
        EstadoDaUnidade.De(perto).Azarar(1f, 0.6f);
        perto.ExecutarAtaqueIA(alvo);
        yield return new WaitForSeconds(0.3f);
        Assert.AreEqual(alvo.vidaMaxima, alvo.GetVidaAtual(), "com azar certo nao pega");
        yield return new WaitForSeconds(0.5f);
        perto.danoBase = 50;
        perto.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() < alvo.vidaMaxima, 1f);
    }

    [UnityTest]
    public IEnumerator Should_Arrow_FailWithBadLuck([Values] bool azar)
    {
        UnidadeController arqueiro = Prefab(Arqueiro, 0f), alvo = Mob("Mamute/MobMamute", 5f);
        yield return null;
        if (azar) EstadoDaUnidade.De(arqueiro).Azarar(1f, 10f);
        arqueiro.ExecutarAtaqueIA(alvo);
        yield return Ate(() => Object.FindFirstObjectByType<LancaProjetil>() != null, 2f);
        yield return Ate(() => Object.FindFirstObjectByType<LancaProjetil>() == null, 2f);
        Assert.AreEqual(azar, alvo.GetVidaAtual() == alvo.vidaMaxima);
    }

    [UnityTest]
    public IEnumerator Should_MasterWitch_TurnTroopIntoFrog_AndBack()
    {
        UnidadeController alvo = Prefab(Guerreiro, 5f);
        var anim = alvo.GetComponent<AnimadorCriatura>();
        yield return null;
        DadosAnimacaoCriatura gente = anim.Dados;
        Vector3 tamanho = alvo.transform.localScale;
        var m = Chefe<MobBruxaMestra>();
        yield return Ate(() => anim.Disfarcada, 3f);
        StringAssert.Contains("Sapo", anim.Dados.name);
        Assert.IsTrue(EstadoDaUnidade.De(alvo).Presa, "sapo nao luta");
        Assert.Less(alvo.transform.localScale.x, tamanho.x);
        Object.Destroy(m.gameObject);
        yield return Ate(() => !anim.Disfarcada && !EstadoDaUnidade.De(alvo).Presa, 5f);
        Assert.AreSame(gente, anim.Dados);
        Assert.AreEqual(tamanho, alvo.transform.localScale);
        anim.Disfarcar(Mob("Sapo/MobSapo", 60f).GetComponent<AnimadorCriatura>().Dados, 0.6f, 9f);
        anim.Dancar();
        Assert.AreSame(gente, anim.Dados, "na festa dança como gente");
    }

    [UnityTest]
    public IEnumerator Should_GuardianGargoyle_ShareDamage_WithAlliesNear()
    {
        var m = Chefe<MobGargulaGuardia>();
        yield return null;
        m.ReceberDanoSemProcs(90);
        Assert.AreEqual(m.vidaMaxima - 90, m.GetVidaAtual(), "sozinha leva tudo");
        UnidadeController[] perto = { Mob("Mamute/MobMamute", 2f), Mob("Mamute/MobMamute", -2f) };
        UnidadeController longe = Mob("Mamute/MobMamute", 30f), outra = Chefe<MobGargulaGuardia>(0f, 2f);
        yield return new WaitForFixedUpdate();
        yield return null;
        int antes = m.GetVidaAtual();
        m.ReceberDanoSemProcs(90);
        Assert.AreEqual(antes - 30, m.GetVidaAtual());
        foreach (UnidadeController u in perto) Assert.Less(u.GetVidaAtual(), u.vidaMaxima);
        foreach (UnidadeController u in new[] { longe, outra }) Assert.AreEqual(u.vidaMaxima, u.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_AlphaWerewolf_BecomeBeast_ThenTurnBack_AndRepeat()
    {
        var m = Chefe<MobLobisomemAlfa>();
        yield return new WaitForSeconds(0.5f);
        Assert.IsFalse(m.Fera, "sem ninguem perto nao vira");
        Tropa(5f);
        float intervalo = m.GetIntervaloAtaque(), tamanho = m.transform.localScale.x;
        Time.timeScale = 3f;
        for (int vez = 0; vez < 2; vez++)
        {
            yield return Ate(() => m.Fera, 15f);
            yield return null;
            Assert.Greater(EstadoDaUnidade.De(m).Passo, 1.5f);
            Assert.Less(m.GetIntervaloAtaque(), intervalo * 0.7f);
            Assert.Greater(m.transform.localScale.x, tamanho * 1.2f);
            yield return Ate(() => !m.Fera, 7f);
            Assert.AreEqual(1f, EstadoDaUnidade.De(m).Passo);
            Assert.AreEqual(tamanho, m.transform.localScale.x, 0.001f);
        }
    }

    [UnityTest]
    public IEnumerator Should_QueenCuca_PutFourToSleep_AndHitWakesOne()
    {
        UnidadeController[] tropas = { Tropa(3f), Tropa(-3f), Tropa(0f, 3f), Tropa(0f, -3f), Tropa(5f) };
        yield return null;
        Chefe<MobCucaRainha>();
        int Dormem() => tropas.Count(u => EstadoDaUnidade.De(u).Presa);
        yield return Ate(() => Dormem() > 0, 3f);
        Assert.AreEqual(4, Dormem());
        UnidadeController acorda = tropas.First(u => EstadoDaUnidade.De(u).Presa);
        yield return null;
        acorda.ReceberDanoSemProcs(5);
        yield return Ate(() => !EstadoDaUnidade.De(acorda).Presa, 0.5f);
        Assert.AreEqual(3, Dormem(), "os outros seguem dormindo");
        yield return Ate(() => Dormem() == 0, 6f);
    }

    private static UnidadeController GoblinInimigo(float x)
    {
        var u = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab"), new Vector3(x, 0f), Quaternion.identity).GetComponent<UnidadeController>();
        u.DefinirFaccaoParaSpawn(Faccao.Inimigo);
        if (u.TryGetComponent(out SistemaIAUnidade ia)) ia.enabled = false;
        return u;
    }

    [UnityTest]
    public IEnumerator Should_GoblinChief_StrengthenGoblinsNear_LifeOnlyOnce()
    {
        UnidadeController perto = GoblinInimigo(3f), longe = GoblinInimigo(30f), rato = Mob("Rato/MobRato", -3f);
        yield return null;
        int vida = perto.vidaMaxima, dano = perto.GetDanoAtaque(), vidaDoRato = rato.vidaMaxima;
        float intervalo = perto.GetIntervaloAtaque();
        Chefe<MobChefeDosGoblins>();
        yield return Ate(() => perto.vidaMaxima > vida, 3f);
        int reforcada = perto.vidaMaxima;
        Assert.AreEqual(vida * 1.3f, reforcada, 1f);
        Assert.AreEqual(reforcada, perto.GetVidaAtual(), "a vida a mais ja vem cheia");
        Assert.Greater(perto.GetDanoAtaque(), dano);
        Assert.Less(perto.GetIntervaloAtaque(), intervalo);
        Assert.AreEqual(vida, longe.vidaMaxima);
        Assert.AreEqual(vidaDoRato, rato.vidaMaxima, "so goblin ouve a corneta");
        Time.timeScale = 4f;
        yield return Ate(() => EstadoDaUnidade.De(perto).Dano == 1f, 8f);
        yield return Ate(() => EstadoDaUnidade.De(perto).Dano > 1f, 8f);
        Assert.AreEqual(reforcada, perto.vidaMaxima, "toca de novo, mas a vida nao soma outra vez");
    }

    [UnityTest]
    public IEnumerator Should_HumanChief_ShieldWall_StopHitsFromTheFront_Only()
    {
        UnidadeController isca = Tropa(7f), atras = Mob("Mamute/MobMamute", -2f);
        yield return null;
        var m = Chefe<MobChefeDosHumanos>();
        bool Acerta(UnidadeController u, float x, float y) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, 20, PedidoDanoFlutuante.Criar(20, TipoDanoCombate.Magico), false, tiro: true, de: new Vector2(x, y));
        yield return null;
        Assert.IsTrue(Acerta(m, 7f, 0f), "sem a parede, acerta");
        yield return Ate(() => m.ParedeDePe, 3f);
        int vida = m.GetVidaAtual();
        Assert.IsFalse(Acerta(m, 7f, 0f));
        Assert.IsFalse(Acerta(atras, 7f, 0f), "protege quem vem atras");
        Assert.AreEqual(vida, m.GetVidaAtual());
        Assert.AreEqual(1000, isca.GetVidaAtual());
        Assert.IsTrue(Acerta(isca, -7f, 0f), "nao protege o outro lado");
        Assert.IsTrue(Acerta(m, 0f, 8f), "pelo lado passa");
        Assert.IsTrue(Acerta(m, -7f, 0f), "por tras passa");
        Assert.IsTrue(Acerta(m, 1f, 0f), "quem atravessou acerta");
        Time.timeScale = 4f;
        yield return Ate(() => !m.ParedeDePe, 8f);
        Assert.IsTrue(Acerta(m, 7f, 0f), "a parede cai sozinha");
        yield return Ate(() => m.ParedeDePe, 12f);
        m.ReceberDanoSemProcs(99999);
        yield return new WaitForSeconds(1f);
        Assert.IsTrue(Acerta(atras, 7f, 0f), "sem o chefe nao ha parede");
        Assert.AreEqual(0, Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Count(e => e.name == "Efeito_muro"));
    }

    [UnityTest]
    public IEnumerator Should_ElfChief_RainArrows_OnTheCrowd_WithTimeToLeave()
    {
        UnidadeController sozinha = Tropa(-5f), a = Tropa(6f), b = Tropa(6f, 1f), sai = Tropa(6f, -1f);
        yield return null;
        var m = Chefe<MobChefeDosElfos>();
        bool Avisou() => Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Any(e => e.name == "Efeito_luzfora");
        yield return Ate(Avisou, 3f);
        foreach (UnidadeController u in new[] { a, b, sai }) Assert.AreEqual(1000, u.GetVidaAtual(), "primeiro so avisa");
        sai.transform.position = new Vector3(6f, -12f);
        yield return Ate(() => a.GetVidaAtual() < 1000 && b.GetVidaAtual() < 1000, 2f);
        yield return new WaitForSeconds(1.5f);
        Assert.AreEqual(1000, sai.GetVidaAtual(), "quem saiu a tempo nao leva");
        Assert.AreEqual(1000, sozinha.GetVidaAtual(), "cai onde ha mais gente");
        Assert.IsTrue(m.AtacaDeLonge);
    }

    [UnityTest]
    public IEnumerator Should_DwarfChief_BuildCannons_ThatShoot_AndCanBeBroken()
    {
        yield return MapaVazio();
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        UnidadeController tropa = Tropa(5f, 60f, 5000), vizinha = Tropa(5.8f, 60f, 5000);
        ondas.Reforcar(Mob("Rato/MobRato", 60f, 60f), new Vector3(60f, 60f), 1f, 1f); // ainda ha inimigo na onda
        var m = Chefe<MobChefeDosAnoes>(0f, 60f);
        yield return Ate(() => Vivos<MobCanhaoAnao>().Length == 1, 3f);
        MobCanhaoAnao canhao = Vivos<MobCanhaoAnao>()[0];
        CollectionAssert.Contains(ondas.InimigosVivos, canhao.gameObject);
        yield return Ate(() => tropa.GetVidaAtual() < 5000 && vizinha.GetVidaAtual() < 5000, 5f);
        Time.timeScale = 4f;
        yield return Ate(() => Vivos<MobCanhaoAnao>().Length == 2, 14f);
        yield return new WaitForSeconds(12f);
        Assert.AreEqual(2, Vivos<MobCanhaoAnao>().Length, "no maximo dois");
        canhao.ReceberDanoSemProcs(99999);
        yield return Ate(() => Vivos<MobCanhaoAnao>().Any(c => c != canhao) && Vivos<MobCanhaoAnao>().Length == 2, 14f);
        Assert.IsTrue(m.EstaVivo);
    }

    [UnityTest]
    public IEnumerator Should_Cannon_FallApart_WhenOnlyCannonsAreLeft()
    {
        yield return MapaVazio();
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        var m = Chefe<MobChefeDosAnoes>(0f, 60f);
        UnidadeController rato = ondas.Reforcar(Mob("Rato/MobRato", 40f, 60f), new Vector3(40f, 60f), 1f, 1f);
        yield return Ate(() => Vivos<MobCanhaoAnao>().Length == 1, 3f);
        Object.Destroy(m.gameObject);
        yield return new WaitForSeconds(2f);
        Assert.AreEqual(1, Vivos<MobCanhaoAnao>().Length, "ainda tem inimigo: o canhao fica");
        rato.ReceberDanoSemProcs(99999);
        yield return Ate(() => Vivos<MobCanhaoAnao>().Length == 0 && ondas.InimigosVivos.Count == 0, 4f);
    }

    [UnityTest]
    public IEnumerator Should_RaceChief_TakeFirstBossPlace_FromPhase2_NeverFromPlayersRace([Values(1, 2, 7)] int fase)
    {
        yield return Abrir("gelo_" + fase);
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        const System.Reflection.BindingFlags Privado = System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance;
        string primeiro = ComposicaoDaOnda.DaFase("gelo_" + fase).chefes[0];
        for (int vez = 0; vez < 12; vez++)
            foreach (int onda in new[] { 3, 6, 8 })
            {
                typeof(WaveManager).GetField("numeroWave", Privado).SetValue(ondas, onda - 1);
                typeof(WaveManager).GetMethod("DefinirProximaWave", Privado).Invoke(ondas, null);
                string chefe = TelaPixel.SimboloDe(ondas.ResumoDaOnda()[0].nome);
                object raca = typeof(WaveManager).GetField("configRacaAtual", Privado).GetValue(ondas);
                string daRaca = ComposicaoDaOnda.ChefesDeRaca[(int)(TipoRaca)raca.GetType().GetField("raca").GetValue(raca)];
                if (onda == 3) Assert.AreEqual(fase == 1 ? primeiro : daRaca, chefe);
                else CollectionAssert.DoesNotContain(ComposicaoDaOnda.ChefesDeRaca, chefe);
                if (PerfilJogadorAtivo.TemPerfilAtivo) Assert.AreNotEqual(ComposicaoDaOnda.ChefesDeRaca[(int)PerfilJogadorAtivo.Raca], chefe);
            }
    }
}
#endif
