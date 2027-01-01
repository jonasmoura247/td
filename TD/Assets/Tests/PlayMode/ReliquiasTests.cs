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

    // ─── Magma, Deserto e Sombria ───

    private static bool Queima(UnidadeController u) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Queimadura);
    private static void Pegar(UnidadeController u, TipoEfeitoStatusDot mal) => ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(mal));

    [Test]
    public void Should_ChangePlainNumbers_OfTheLastThreeWorlds([Values] bool sim)
    {
        Levar(sim, "pepita");
        Assert.AreEqual(sim ? 115 : 100, H.OuroDaMina(100));
        Levar(sim, "varinha");
        Assert.AreEqual(sim ? 60 : 50, R.DanoDoPoder(50));
        Levar(sim, "apito");
        Assert.AreEqual(sim, R.Critico());
        H.SorteFixa = .99f;
        Assert.IsFalse(R.Critico());
    }

    [Test]
    public void Should_HitHarder_DependingOnWhoHitsWhom([Values] bool sim)
    {
        UnidadeController t = Tropa(0f), e = Inimigo(2f), outro = Inimigo(4f);
        int Golpe(UnidadeController alvo) => H.DanoDoGolpe(t, alvo, 100, out bool _);
        Levar(sim, "faixa");
        Assert.AreEqual(100, Golpe(e), "inteira bate normal");
        t.PerderVida(750, false);
        Assert.AreEqual(sim ? 130 : 100, Golpe(e));
        Levar(sim, "chifre");
        Assert.AreEqual(100, Golpe(e), "o primeiro e normal");
        H.AoPegar(t, e);
        H.AoPegar(t, e);
        Assert.AreEqual(sim ? 108 : 100, Golpe(e));
        Assert.AreEqual(100, Golpe(outro), "outro alvo nao conta");
        for (int i = 0; i < 9; i++) H.AoPegar(t, e);
        Assert.AreEqual(sim ? 120 : 100, Golpe(e), "para em 20%");
        H.AoPegar(t, outro);
        Assert.AreEqual(100, Golpe(e), "trocou, recomeca");
        Levar(sim, "apito");
        Assert.AreEqual(sim ? 150 : 100, H.DanoDoGolpe(t, e, 100, out bool critico));
        Assert.AreEqual(sim, critico);
    }

    [UnityTest]
    public IEnumerator Should_HitHarder_FromBehind([Values] bool sim)
    {
        Levar(sim, "escaravelho");
        UnidadeController lobo = HabilidadesTests.Mob("Lobo/MobLobo", 0f);
        yield return null;
        var a = lobo.GetComponent<AnimadorCriatura>();
        int[] danos = Enumerable.Range(0, 8).Select(i =>
        {
            float volta = i * Mathf.PI / 4f;
            UnidadeController t = Tropa(0f);
            t.transform.position = new Vector3(Mathf.Cos(volta), Mathf.Sin(volta)) * 3f;
            return H.DanoDoGolpe(t, lobo, 100, out bool _);
        }).ToArray();
        Assert.IsNotNull(a);
        CollectionAssert.Contains(danos, 100, "de frente e normal");
        Assert.AreEqual(sim, danos.Contains(120), "pelas costas");
    }

    [Test]
    public void Should_HurtMore_WithFire_AndAlmostDead([Values] bool sim)
    {
        void Fogo(UnidadeController u, TipoDanoCombate tipo) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, 100, PedidoDanoFlutuante.Criar(100, tipo), false, golpe: false);
        Levar(sim, "chama");
        UnidadeController a = Inimigo(0f), b = Inimigo(20f), nossa = Tropa(40f);
        Fogo(a, TipoDanoCombate.Fogo);
        Fogo(b, TipoDanoCombate.Veneno);
        Fogo(nossa, TipoDanoCombate.Fogo);
        Assert.AreEqual(sim ? 120 : 100, Perdeu(a));
        Assert.AreEqual(100, Perdeu(b));
        Assert.AreEqual(100, Perdeu(nossa));
        Levar(sim, "garra");
        Fogo(b, TipoDanoCombate.Veneno);
        Assert.AreEqual(200, Perdeu(b), "com muita vida e normal");
        b.PerderVida(600, false);
        Fogo(b, TipoDanoCombate.Veneno);
        Assert.AreEqual(sim ? 920 : 900, Perdeu(b));
    }

    [Test]
    public void Should_HitTwice_OrThreeAtOnce([Values] bool sim)
    {
        UnidadeController t = Tropa(0f), e = Inimigo(2f), a = Inimigo(3f), b = Inimigo(4f), c = Inimigo(4.5f), longe = Inimigo(30f);
        Levar(sim, "espelho");
        H.AoPegar(t, e);
        Assert.AreEqual(sim ? 100 : 0, Perdeu(e));
        Levar(sim, "coleira");
        H.AoPegar(t, e);
        Assert.AreEqual(sim ? 2 : 0, new[] { a, b, c }.Count(u => Perdeu(u) == 100), "so mais dois");
        Assert.AreEqual(0, Perdeu(longe));
    }

    [Test]
    public void Should_HealMeleeOnHit_AndSpeedUpOnKill([Values] bool sim)
    {
        Levar(sim, "calice");
        UnidadeController t = Tropa(0f), e = Inimigo(2f);
        t.PerderVida(500, false);
        H.AoPegar(t, e);
        Assert.AreEqual(sim ? 494 : 500, Perdeu(t));
        Levar(sim, "lua");
        H.AoPegar(t, e);
        Assert.AreEqual(1f, EstadoDaUnidade.De(t).PressaNoGolpe, "nao matou");
        e.ReceberDanoSemProcs(5000);
        H.AoPegar(t, e);
        Assert.AreEqual(sim ? 1.2f : 1f, EstadoDaUnidade.De(t).PressaNoGolpe, .001f);
    }

    [Test]
    public void Should_StopOnlyCommonEnemies([Values("olho_pedra", "caixinha", "caldeirao")] string nome, [Values] bool sim)
    {
        Levar(sim, nome);
        UnidadeController t = Tropa(0f), e = HabilidadesTests.Mob("Lobo/MobLobo", 2f), chefe = HabilidadesTests.Mob("Lobo/MobLobo", 4f);
        foreach (UnidadeController u in new[] { e, chefe }) { u.DefinirFaccaoParaSpawn(Faccao.Inimigo); u.SincronizarVidaAposSpawn(); }
        chefe.Chefe = true;
        H.AoPegar(t, e);
        H.AoPegar(t, chefe);
        Assert.AreEqual(sim, EstadoDaUnidade.De(e).Presa);
        Assert.IsFalse(EstadoDaUnidade.De(chefe).Presa);
        Assert.AreEqual(sim && nome == "caldeirao", e.GetComponent<AnimadorCriatura>().Disfarcada);
    }

    [Test]
    public void Should_BlindOnce_Interrupt_AndBurn([Values] bool sim)
    {
        UnidadeController t = Tropa(0f), e = Inimigo(2f);
        Levar(sim, "olho_fogo");
        H.AoPegar(t, e);
        Assert.AreEqual(sim, EstadoDaUnidade.Errou(e));
        Assert.IsFalse(EstadoDaUnidade.Errou(e), "so o proximo");
        Levar(sim, "pente");
        H.AoPegar(t, e);
        Assert.AreEqual(sim, EstadoDaUnidade.SemAtaque(e));
        Levar(sim, "ferradura");
        H.AoPegar(t, e);
        Assert.AreEqual(sim, Queima(e));
    }

    [Test]
    public void Should_MakeOnlyRangedEnemiesMiss([Values] bool sim)
    {
        Levar(sim, "chapeu");
        UnidadeController harpia = HabilidadesTests.Mob("Harpia/MobHarpia", 0f), lobo = HabilidadesTests.Mob("Lobo/MobLobo", 20f);
        foreach (UnidadeController u in new[] { harpia, lobo }) u.DefinirFaccaoParaSpawn(Faccao.Inimigo);
        Assert.AreEqual(sim, EstadoDaUnidade.Errou(harpia));
        Assert.IsFalse(EstadoDaUnidade.Errou(lobo));
        harpia.DefinirFaccaoParaSpawn(Faccao.Jogador);
        Assert.IsFalse(EstadoDaUnidade.Errou(harpia), "a nossa nao erra");
    }

    [Test]
    public void Should_WeakenEnemies([Values] bool sim)
    {
        UnidadeController t = Tropa(0f), e = Inimigo(2f);
        Levar(sim, "escorpiao");
        Assert.AreEqual(100, e.GetDanoAtaque());
        Pegar(e, TipoEfeitoStatusDot.Veneno);
        Assert.AreEqual(sim ? 85 : 100, e.GetDanoAtaque());
        Levar(sim, "mao");
        H.AoPegar(e, t);
        Assert.AreEqual(sim ? 90 : 100, e.GetDanoAtaque());
        Assert.AreEqual(100, t.GetDanoAtaque());
        Levar(sim, "sagrada");
        foreach (UnidadeController u in new[] { t, e }) { u.PerderVida(500, false); u.CurarVida(100); }
        Assert.AreEqual(sim ? 450 : 400, Perdeu(e));
        Assert.AreEqual(400, Perdeu(t), "as nossas se curam inteiro");
    }

    [Test]
    public void Should_CurseWhoKillsATroop([Values] bool sim)
    {
        Levar(sim, "boneco");
        UnidadeController viva = Tropa(0f), morta = Tropa(10f), e = Inimigo(2f), chefe = Inimigo(12f);
        chefe.Chefe = true;
        H.AoPegar(e, viva);
        Assert.AreEqual(0, Perdeu(e));
        morta.ReceberDanoSemProcs(5000);
        H.AoPegar(e, morta);
        H.AoPegar(chefe, morta);
        Assert.AreEqual(sim ? 150 : 0, Perdeu(e));
        Assert.AreEqual(sim ? 30 : 0, Perdeu(chefe));
    }

    [Test]
    public void Should_TakeLessDamage_StandingStill_AndShareIt([Values] bool sim)
    {
        Levar(sim, "casco");
        UnidadeController t = Tropa(0f), e = Inimigo(2f);
        Assert.AreEqual(sim ? 88 : 100, H.DanoDoGolpe(e, t, 100, out bool _));
        t.GetComponent<Rigidbody2D>().linearVelocity = Vector2.right * 5f;
        Assert.AreEqual(100, H.DanoDoGolpe(e, t, 100, out bool _), "andando nao vale");
        Levar(sim, "asa");
        UnidadeController a = Tropa(30f), b = Tropa(31f), c = Tropa(32f), so = Tropa(60f);
        a.PerderVida(100, false);
        so.PerderVida(100, false);
        Assert.AreEqual(sim ? 80 : 100, Perdeu(a));
        Assert.AreEqual(sim ? 20 : 0, Perdeu(b) + Perdeu(c));
        Assert.AreEqual(100, Perdeu(so));
    }

    [Test]
    public void Should_SurviveWithOneLife([Values] bool sim)
    {
        Levar(sim, "cranio");
        UnidadeController t = Tropa(0f), e = Inimigo(20f);
        foreach (UnidadeController u in new[] { t, e }) u.PerderVida(5000, false);
        Assert.AreEqual(sim, t.EstaVivo);
        if (sim) Assert.AreEqual(1, t.GetVidaAtual());
        Assert.IsFalse(e.EstaVivo);
        H.SorteFixa = .99f;
        t.PerderVida(5000, false);
        Assert.IsFalse(t.EstaVivo);
    }

    [Test]
    public void Should_HealAround_WhenTroopFalls([Values] bool sim)
    {
        Levar(sim, "adaga");
        UnidadeController perto = Tropa(0f), longe = Tropa(40f), cai = Tropa(2f);
        foreach (UnidadeController u in new[] { perto, longe }) u.PerderVida(500, false);
        cai.ReceberDanoSemProcs(5000);
        Assert.AreEqual(sim ? 350 : 500, Perdeu(perto));
        Assert.AreEqual(500, Perdeu(longe));
    }

    [UnityTest]
    public IEnumerator Should_ComeBackAsSkeleton_ForAWhile([Values] bool sim)
    {
        Levar(sim, "livro");
        Inimigo(40f).ForcaDaOnda = 3f;
        Tropa(0f).ReceberDanoSemProcs(5000);
        yield return null;
        MobEsqueleto[] e = Vivos<MobEsqueleto>(Faccao.Jogador);
        Assert.AreEqual(sim ? 1 : 0, e.Length);
        if (!sim) yield break;
        Assert.AreEqual(3f, e[0].ForcaDaOnda, "acompanha a forca da onda");
        e[0].ReceberDanoSemProcs(100000);
        yield return null;
        Assert.IsEmpty(Vivos<MobEsqueleto>(Faccao.Jogador), "o esqueleto nao volta de novo");
    }

    [UnityTest]
    public IEnumerator Should_RaiseTwoMummies_OnlyFromChiefs([Values] bool sim)
    {
        Levar(sim, "mascara");
        Inimigo(0f).ReceberDanoSemProcs(5000);
        yield return null;
        Assert.IsEmpty(Vivos<MobMumia>(Faccao.Jogador));
        UnidadeController chefe = Inimigo(10f);
        chefe.Chefe = true;
        chefe.ReceberDanoSemProcs(5000);
        yield return null;
        Assert.AreEqual(sim ? 2 : 0, Vivos<MobMumia>(Faccao.Jogador).Length);
        Assert.IsEmpty(Vivos<MobMumia>(Faccao.Inimigo));
    }

    [Test]
    public void Should_LeaveFire_OrExplode_WhenEnemyDies([Values] bool sim)
    {
        Levar(sim, "cauda");
        UnidadeController queima = Inimigo(0f), normal = Inimigo(20f);
        Pegar(queima, TipoEfeitoStatusDot.Queimadura);
        normal.ReceberDanoSemProcs(5000);
        Assert.IsEmpty(AreaDeEfeito.Ativas);
        queima.ReceberDanoSemProcs(5000);
        Assert.AreEqual(sim ? 1 : 0, AreaDeEfeito.Ativas.Count(a => a.TemFogo));
        Levar(sim, "abobora");
        UnidadeController perto = Inimigo(41f), longe = Inimigo(60f), nossa = Tropa(41f);
        Inimigo(40f).ReceberDanoSemProcs(5000);
        Assert.AreEqual(sim ? R.DanoDaAbobora : 0, Perdeu(perto));
        Assert.AreEqual(0, Perdeu(longe) + Perdeu(nossa));
    }

    [UnityTest]
    public IEnumerator Should_DropLavaRock_EveryTwentyFiveDeaths([Values] bool sim)
    {
        Levar(sim, "vulcao");
        UnidadeController alvo = Inimigo(0f, 100000);
        for (int volta = 1; volta <= 2; volta++)
        {
            for (int i = 0; i < R.MortesDoVulcao; i++) Inimigo(60f).ReceberDanoSemProcs(5000);
            yield return new WaitForSeconds(1.5f);
            Assert.AreEqual(sim ? R.DanoDoVulcao * volta : 0, Perdeu(alvo), "e repete");
        }
    }

    [Test]
    public void Should_SplitAndCatch_WithTowers([Values] bool sim)
    {
        UnidadeController e = Inimigo(0f), perto = Inimigo(2f), longe = Inimigo(30f);
        Levar(sim, "nucleo");
        Assert.AreEqual(sim ? perto : null, R.OutroAlvoDaTorre(e));
        Assert.IsNull(R.OutroAlvoDaTorre(longe), "sozinho nao parte");
        Levar(sim, "novelo");
        e.GetComponent<Rigidbody2D>().linearVelocity = Vector2.right * 5f;
        EstadoDaUnidade estado = EstadoDaUnidade.De(e);
        H.NoTiroDeTorre(e);
        typeof(EstadoDaUnidade).GetMethod("FixedUpdate", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).Invoke(estado, null); // so o estado: o MovimentoUnidade pararia quem nao tem estrada
        Assert.AreEqual(sim, e.GetComponent<Rigidbody2D>().linearVelocity == Vector2.zero);
    }

    [UnityTest]
    public IEnumerator Should_SplitOnce_WithARealTowerShot([Values] bool sim)
    {
        Levar(sim, "nucleo");
        UnidadeController alvo = Inimigo(4f), outro = Inimigo(8f);
        TiroDeTorre.Criar(Vector3.zero, alvo.transform, TipoTorre.Besta, 50, null, 1f);
        yield return HabilidadesTests.Ate(() => Perdeu(alvo) > 0, 4f);
        Assert.AreEqual(50, Perdeu(alvo));
        Assert.AreEqual(sim ? 25 : 0, Perdeu(outro), "metade, e o pedaco nao volta");
    }

    [Test]
    public void Should_SlowOnlyTheStart_OfTheRoad([Values] bool sim)
    {
        Levar(sim, "dente");
        UnidadeController e = Inimigo(0f);
        R.AoEntrar(e);
        Assert.AreEqual(sim ? .8f : 1f, EstadoDaUnidade.De(e).Ritmo, .001f);
    }

    [Test]
    public void Should_DrawOneBonus_EachWave([Values] bool sim, [Values(0f, .5f, .99f)] float sorte)
    {
        Levar(sim, "lampada");
        UnidadeController t = Tropa(0f);
        R.ComecarOnda(sorte);
        Assert.AreEqual(sim && sorte == 0f ? 115 : 100, t.GetDanoAtaque());
        Assert.AreEqual(sim && sorte == .5f ? 1.15f : 1f, H.Ritmo(t), .001f);
        Assert.AreEqual(sim && sorte == .99f ? 25 : 20, H.OuroPorMorte(20));
        Assert.AreEqual(0, H.OuroPorMorte(0));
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
