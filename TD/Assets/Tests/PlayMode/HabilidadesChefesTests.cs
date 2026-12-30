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
}
#endif
