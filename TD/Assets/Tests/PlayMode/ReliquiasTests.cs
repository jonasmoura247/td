using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using H = HabilidadeDoJogador;
using R = ReliquiaDoJogador;

/// <summary>Protege o que cada relíquia faz na partida: sempre com e sem ela.</summary>
public class ReliquiasTests
{
    [SetUp]
    public void Preparar()
    {
        LogAssert.ignoreFailingMessages = true;
        H.SorteFixa = 0f;
    }

    [TearDown]
    public void Limpar()
    {
        H.SorteFixa = null;
        PerfilJogadorAtivo.LimparPerfil();
        new HabilidadesTests().Limpar();
    }

    private static void Levar(bool sim, string nome) =>
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin, reliquiasPorSlot = new[] { "", sim ? "reliquia_" + nome : "", "", "", "" } });

    private static T Unidade<T>(float x, Faccao lado, int vida = 1000) where T : UnidadeController
    {
        var go = new GameObject(typeof(T).Name, typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D), typeof(MovimentoUnidade));
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = new Vector3(x, 0f);
        var u = go.AddComponent<T>();
        (u.vidaMaxima, u.danoBase) = (vida, 100);
        u.DefinirFaccaoParaSpawn(lado);
        u.enabled = false;
        u.SincronizarVidaAposSpawn();
        Physics2D.SyncTransforms();
        return u;
    }

    private static UnidadeController Tropa(float x, int vida = 1000) => Unidade<UnidadeController>(x, Faccao.Jogador, vida);
    private static UnidadeController Inimigo(float x, int vida = 1000) => Unidade<UnidadeController>(x, Faccao.Inimigo, vida);
    private static int Perdeu(UnidadeController u) => u.vidaMaxima - u.GetVidaAtual();
    private static bool Bater(UnidadeController u, int dano) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico), false);
    private static T[] Vivos<T>(Faccao lado) where T : UnidadeController => Object.FindObjectsByType<T>(FindObjectsSortMode.None).Where(u => u.EstaVivo && u.faccao == lado).ToArray();

    // ─── Tenda ───

    [Test]
    public void Should_ChangePlainNumbers([Values] bool sim)
    {
        void Vale(string nome, double sem, double com, System.Func<double> valor)
        {
            Levar(sim, nome);
            Assert.AreEqual(sim ? com : sem, valor(), .001, nome);
        }
        Vale("moeda", 0, 40, () => R.OuroInicial);
        Vale("martelo", 100, 90, () => H.CustoDaTorre(100));
        Vale("martelo", 100, 100, () => H.CustoDaTropa(100));
        Vale("sino", 0, 30, () => R.OuroPorAdiantar(10f));
        Vale("sino", 0, 0, () => R.OuroPorAdiantar(-1f));
        Vale("ampulheta", 46, 40, () => R.EsperaDoPoder(46f));
        Vale("ovo", 1, 2, () => H.PorCompra());
        Vale("osso", 1000, 1150, () => H.VidaDoCastelo(1000));
        Vale("saco", 10, 20, () => H.OuroPorMorte(10));
        Vale("saco", 0, 0, () => H.OuroPorMorte(0));
        UnidadeController e = Inimigo(0f), t = Tropa(30f);
        Vale("ferrao", 10, 13, () => H.DuracaoDoVeneno(e, 10));
        Vale("ferrao", 10, 10, () => H.DuracaoDoVeneno(t, 10));
    }

    [Test]
    public void Should_NeverTrigger_WithoutLuck([Values("dado", "ovo", "saco", "pele", "marfim")] string nome)
    {
        Levar(true, nome);
        H.SorteFixa = .99f;
        Assert.IsFalse(R.TropaDeGraca() || R.EmDupla() || R.FeiticoFalhou() || R.Escapou(null) || R.OuroPorMorte(10) != 10);
    }

    [Test]
    public void Should_WalkFaster_OnlyOwnTroops([Values] bool sim)
    {
        Levar(sim, "bota");
        Assert.AreEqual(sim ? 1.15f : 1f, EstadoDaUnidade.De(Tropa(0f)).Passo, .001f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(Inimigo(30f)).Passo);
    }

    [Test]
    public void Should_SeeFarther_AndIgnoreSpell()
    {
        TorreController Torre(bool sim, string nome) { Levar(sim, nome); return Object.Instantiate(TorresDaRaca.Prefab(TipoTorre.Oleo)).GetComponent<TorreController>(); }
        Assert.AreEqual(Torre(false, "lanterna").Alcance * 1.08f, Torre(true, "lanterna").Alcance, .001f);
        Assert.IsTrue(Torre(false, "marfim").Enfeiticar(0f, 5f, "sono"));
        Assert.IsFalse(Torre(true, "marfim").Enfeiticar(0f, 5f, "sono"));
    }

    [UnityTest]
    public IEnumerator Should_HealBetweenWaves([Values] bool sim)
    {
        Levar(sim, "cantil");
        UnidadeController t = Tropa(0f), e = Inimigo(30f);
        yield return null;
        t.PerderVida(500, false);
        e.PerderVida(500, false);
        for (int i = 0; i < 4; i++) R.EntreOndas(.5f);
        Assert.AreEqual(sim ? 400 : 500, Perdeu(t), "5% por segundo, em 2 segundos");
        Assert.AreEqual(500, Perdeu(e));
    }

    [UnityTest]
    public IEnumerator Should_HealCastle_NeverPastFull([Values] bool sim)
    {
        Levar(sim, "semente");
        var castelo = new GameObject("Castelo").AddComponent<CasteloController>();
        castelo.vidaMaxima = 1000;
        yield return null;
        castelo.AplicarDanoSomenteVida(15);
        R.EntreOndas(1f);
        Assert.AreEqual(sim ? 995 : 985, castelo.GetVidaAtual());
        R.EntreOndas(1f);
        Assert.AreEqual(sim ? 1000 : 985, castelo.GetVidaAtual());
    }

    // ─── Golpes ───

    [Test]
    public void Should_TakeLessDamage_NextToAnother([Values] bool sim)
    {
        Levar(sim, "penas");
        UnidadeController so = Tropa(0f), a = Tropa(40f), _ = Tropa(41f), e = Inimigo(20f);
        Assert.AreEqual(100, H.DanoDoGolpe(e, so, 100, out bool _));
        Assert.AreEqual(sim ? 90 : 100, H.DanoDoGolpe(e, a, 100, out bool _));
    }

    [Test]
    public void Should_Dodge([Values] bool sim)
    {
        Levar(sim, "pele");
        Assert.AreEqual(!sim, Bater(Tropa(0f), 100));
        Assert.IsTrue(Bater(Inimigo(30f), 100));
    }

    [Test]
    public void Should_ReturnDamage_OnlyFromClose([Values] bool sim)
    {
        Levar(sim, "peitoral");
        UnidadeController t = Tropa(0f), perto = Inimigo(1f), longe = Inimigo(20f);
        H.Espinhar(t, perto, 100);
        H.Espinhar(t, longe, 100);
        Assert.AreEqual(sim ? 10 : 0, Perdeu(perto));
        Assert.AreEqual(0, Perdeu(longe));
    }

    [UnityTest]
    public IEnumerator Should_PushBack_NeverChiefs([Values("presa", "gorro", "anzol")] string nome, [Values] bool sim)
    {
        Levar(sim, nome);
        UnidadeController t = Tropa(0f), e = Inimigo(2f), chefe = Inimigo(2f);
        chefe.Chefe = true;
        foreach (UnidadeController u in new[] { e, chefe })
            if (nome == "anzol") H.NoTiroDeTorre(u); else H.AoPegar(t, u);
        yield return new WaitForSeconds(.5f);
        Assert.AreEqual(sim, e.transform.position.x > 3f);
        Assert.AreEqual(2f, chefe.transform.position.x, .1f);
    }

    [Test]
    public void Should_StunAround([Values] bool sim)
    {
        Levar(sim, "clava");
        UnidadeController t = Tropa(0f), a = Inimigo(2f), b = Inimigo(3f), longe = Inimigo(20f);
        H.AoPegar(t, a);
        Assert.AreEqual(sim, EstadoDaUnidade.De(a).Presa);
        Assert.AreEqual(sim, EstadoDaUnidade.De(b).Presa);
        Assert.IsFalse(EstadoDaUnidade.De(longe).Presa);
        Assert.IsFalse(EstadoDaUnidade.De(t).Presa);
    }

    [Test]
    public void Should_FreezeOnHit_AndShatterDouble([Values] bool sim)
    {
        Levar(sim, "coracao");
        UnidadeController e = Inimigo(2f);
        H.AoPegar(Tropa(0f), e);
        Assert.AreEqual(sim, ElementosDaUnidade.De(e).Congelada);
        Levar(sim, "sopro");
        UnidadeController f = Inimigo(30f);
        ElementosDaUnidade.De(f).Congelar();
        Combinacoes.Estilhacar(f, false);
        Assert.AreEqual(Combinacoes.DanoDoEstilhaco * (sim ? 2 : 1), Perdeu(f));
    }

    [Test]
    public void Should_SwallowOnlyWeakEnemies([Values] bool sim)
    {
        Levar(sim, "lingua");
        UnidadeController inteiro = Inimigo(0f), fraco = Inimigo(20f), chefe = Inimigo(40f);
        chefe.Chefe = true;
        foreach (UnidadeController u in new[] { fraco, chefe }) u.PerderVida(800, false);
        foreach (UnidadeController u in new[] { inteiro, fraco, chefe }) Bater(u, 10);
        Assert.IsTrue(inteiro.EstaVivo);
        Assert.AreEqual(!sim, fraco.EstaVivo);
        Assert.IsTrue(chefe.EstaVivo);
    }

    [Test]
    public void Should_SlowMore_WithCold([Values] bool sim)
    {
        Levar(sim, "escama");
        UnidadeController e = Inimigo(0f), t = Tropa(30f);
        ElementosDaUnidade.De(e).Aplicar(Elemento.Frio);
        ElementosDaUnidade.De(t).Aplicar(Elemento.Frio);
        Assert.AreEqual(ElementosDaUnidade.RitmoComFrio * (sim ? .85f : 1f), EstadoDaUnidade.De(e).Ritmo, .001f);
        Assert.AreEqual(ElementosDaUnidade.RitmoComFrio, EstadoDaUnidade.De(t).Ritmo, .001f);
    }

    [UnityTest]
    public IEnumerator Should_HurtFlyersMore([Values] bool sim)
    {
        Levar(sim, "pena");
        UnidadeController voa = Inimigo(0f), anda = Inimigo(30f);
        voa.GetComponent<MovimentoUnidade>().DefinirDestino(new GameObject("Destino").transform);
        yield return null;
        Bater(voa, 100);
        Bater(anda, 100);
        Assert.AreEqual(sim ? 120 : 100, Perdeu(voa));
        Assert.AreEqual(100, Perdeu(anda));
    }

    [Test]
    public void Should_AttackFaster_InGroupsOfThree([Values] bool sim)
    {
        Levar(sim, "uivo");
        UnidadeController a = Tropa(0f), _ = Tropa(1f);
        Assert.AreEqual(1f, H.Ritmo(a), "duas nao bastam");
        Tropa(2f);
        Assert.AreEqual(sim ? 1.1f : 1f, H.Ritmo(a), .001f);
    }

    [UnityTest]
    public IEnumerator Should_ShortenOnlyRangedEnemies([Values] bool sim)
    {
        float Normal(string mob) { UnidadeController m = HabilidadesTests.Mob(mob, 200f); float a = m.GetComponent<SistemaIAUnidade>().alcanceAtaque; Object.DestroyImmediate(m.gameObject); return a; }
        float longe = Normal("Harpia/MobHarpia"), perto = Normal("Lobo/MobLobo");
        Levar(sim, "veu");
        UnidadeController harpia = HabilidadesTests.Mob("Harpia/MobHarpia", 0f, ia: true), lobo = HabilidadesTests.Mob("Lobo/MobLobo", 60f, ia: true);
        yield return null;
        yield return null;
        Assert.AreEqual(longe * (sim ? .9f : 1f), harpia.GetComponent<SistemaIAUnidade>().alcanceAtaque, .001f);
        Assert.AreEqual(perto, lobo.GetComponent<SistemaIAUnidade>().alcanceAtaque, .001f);
    }

    [UnityTest]
    public IEnumerator Should_KeepEnemyMageFartherFromCastle([Values] bool sim)
    {
        Levar(sim, "veu");
        var castelo = new GameObject("Castelo") { tag = "Castelo" }.AddComponent<CasteloController>();
        castelo.faccao = Faccao.Jogador;
        var prefab = UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Characters/Elfos/ElfoMagoFeminina.prefab");
        var mago = Object.Instantiate(prefab, new Vector3(14.2f, 0f), Quaternion.identity).GetComponent<ElfoMago>(); // entre 13,5 e 15
        for (int i = 0; i < 3; i++) yield return null;
        float proximo = (float)typeof(ElfoMago).GetField("proximoAtaque", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).GetValue(mago);
        Assert.AreEqual(!sim, proximo > 0f, "com o veu ainda precisa chegar mais perto");
    }

    [Test]
    public void Should_MarkOneEnemyAtATime([Values] bool sim)
    {
        Levar(sim, "trompa");
        UnidadeController a = Inimigo(0f), b = Inimigo(20f);
        Tropa(40f);
        Assert.AreEqual(sim, R.Marcar(a.transform.position, 2f));
        Bater(a, 100);
        Assert.AreEqual(sim ? 115 : 100, Perdeu(a));
        Assert.IsFalse(R.Marcar(new Vector2(40f, 0f), 2f), "tropa nossa nao se marca");
        Assert.AreEqual(sim, R.Marcar(b.transform.position, 2f));
        Bater(a, 100);
        Assert.AreEqual(sim ? 215 : 200, Perdeu(a), "marcar outro solta o primeiro");
    }

    // ─── Mortes ───

    [Test]
    public void Should_StrengthenOthers_WhenTroopFalls([Values] bool sim)
    {
        Levar(sim, "frasco");
        UnidadeController fica = Tropa(0f), emprestada = Tropa(10f);
        emprestada.Reforco = true;
        emprestada.ReceberDanoSemProcs(5000);
        Assert.AreEqual(100, fica.GetDanoAtaque(), "aliado emprestado nao conta");
        Tropa(20f).ReceberDanoSemProcs(5000);
        Assert.AreEqual(sim ? 105 : 100, fica.GetDanoAtaque());
        for (int i = 0; i < 15; i++) Tropa(20f).ReceberDanoSemProcs(5000);
        Assert.AreEqual(sim ? 150 : 100, fica.GetDanoAtaque(), "para em 50%");
    }

    [UnityTest]
    public IEnumerator Should_SendAllyRat_UpToFive_AndItFightsForUs([Values] bool sim)
    {
        Levar(sim, "coroa");
        for (int i = 0; i < 8; i++) Inimigo(i * 3f).ReceberDanoSemProcs(5000);
        yield return null;
        MobRato[] ratos = Vivos<MobRato>(Faccao.Jogador);
        Assert.AreEqual(sim ? R.MaximoDeRatos : 0, ratos.Length);
        Assert.IsEmpty(Vivos<MobRato>(Faccao.Inimigo));
        if (!sim) yield break;
        Inimigo(0f, 100000).GetComponent<Collider2D>().isTrigger = false;
        UnidadeController alvo = Vivos<UnidadeController>(Faccao.Inimigo).Single();
        yield return HabilidadesTests.Ate(() => Perdeu(alvo) > 0, 6f);
    }

    [UnityTest]
    public IEnumerator Should_RaiseFallenOnOurSide_NeverRangedFlyersOrChiefs([Values] bool sim)
    {
        Levar(sim, "pegada");
        UnidadeController lobo = HabilidadesTests.Mob("Lobo/MobLobo", 0f), chefe = HabilidadesTests.Mob("Lobo/MobLobo", 20f), harpia = HabilidadesTests.Mob("Harpia/MobHarpia", 40f);
        chefe.Chefe = true;
        yield return null;
        foreach (UnidadeController u in new[] { lobo, chefe, harpia }) u.ReceberDanoSemProcs(100000);
        yield return new WaitForSeconds(.3f);
        Assert.AreEqual(sim ? 1 : 0, Vivos<MobLobo>(Faccao.Jogador).Length);
        Assert.IsEmpty(Vivos<MobHarpia>(Faccao.Jogador));
        if (sim) Assert.IsTrue(Vivos<MobLobo>(Faccao.Jogador)[0].Reforco, "nao paga nem conta como tropa perdida");
    }

    [UnityTest]
    public IEnumerator Should_NotStealOurGold_WhenOnOurSide()
    {
        Levar(false, "");
        new GameObject("Ouro").AddComponent<OuroManager>();
        OuroManager.Instance.SetOuro(100);
        UnidadeController ladrao = HabilidadesTests.Mob("Duende/MobDuende", 0f), alvo = Inimigo(1f);
        ((MobController)ladrao).chance = 1f;
        ladrao.DefinirFaccaoParaSpawn(Faccao.Jogador);
        yield return null;
        ladrao.ExecutarAtaqueIA(alvo);
        yield return HabilidadesTests.Ate(() => Perdeu(alvo) > 0, 3f);
        Assert.AreEqual(100, OuroManager.Instance.GetOuro());
    }
}
