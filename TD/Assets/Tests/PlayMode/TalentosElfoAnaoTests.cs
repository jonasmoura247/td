using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using H = HabilidadeDoJogador;

/// <summary>Protege as habilidades aprendidas do elfo e do anão: cada regra com e sem ela.</summary>
public class TalentosElfoAnaoTests
{
    [SetUp]
    public void Preparar() => H.SorteFixa = 0f;

    [TearDown]
    public void Limpar()
    {
        H.SorteFixa = null;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private static void Aprender(params string[] ids)
    {
        var d = new DadosSlotSave { ocupado = true, raca = ids.Any(i => i.StartsWith("ana")) ? TipoRaca.Anao : TipoRaca.Elfo };
        d.NormalizarTalentos();
        d.talentos.nosDesbloqueados.AddRange(ids);
        PerfilJogadorAtivo.DefinirPerfil(d);
    }

    private static void Aprender(bool sim, string id) => Aprender(sim ? new[] { id } : new string[0]);

    private static T Unidade<T>(float x, Faccao lado, int vida = 1000) where T : UnidadeController
    {
        var go = new GameObject(typeof(T).Name, typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D), typeof(MovimentoUnidade));
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.transform.position = new Vector3(x, 0f);
        var u = go.AddComponent<T>();
        (u.vidaMaxima, u.danoBase) = (vida, 100);
        u.DefinirFaccaoParaSpawn(lado);
        u.enabled = false;
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static UnidadeController Inimigo(float x) => Unidade<UnidadeController>(x, Faccao.Inimigo);
    private static int Golpe(UnidadeController autor, UnidadeController alvo) => H.DanoDoGolpe(autor, alvo, 100, out _);

    private static TorreController Torre(float x = 0f)
    {
        GameObject prefab = TorresDaRaca.Prefab(TipoTorre.Oleo);
        var t = Object.Instantiate(prefab, new Vector3(x, 0f), Quaternion.identity).GetComponent<TorreController>();
        if (TorresManager.Instancia != null) TorresManager.Instancia.Registar(t);
        return t;
    }

    private static void Cofre(int ouro)
    {
        new GameObject("Ouro").AddComponent<OuroManager>();
        OuroManager.Instance.SetOuro(ouro);
    }

    // ─── Elfo ───

    [Test]
    public void Should_AttackFaster([Values] bool sim)
    {
        Aprender();
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        float normal = a.GetIntervaloAtaque();
        Aprender(sim, "elf_leveza");
        Assert.AreEqual(sim ? normal / 1.15f : normal, a.GetIntervaloAtaque(), .001f);
        var e = Inimigo(1f);
        Assert.AreEqual(1f, H.Ritmo(e), "inimigo nao ganha");
    }

    [Test]
    public void Should_CurveArrowToSecondEnemy([Values] bool sim)
    {
        Aprender(sim, "elf_curva");
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        UnidadeController alvo = Inimigo(10f);
        Physics2D.SyncTransforms();
        Assert.IsNull(H.OutroAlvo(a, alvo.transform), "sozinho nao ha outro");
        UnidadeController outro = Inimigo(12f);
        Physics2D.SyncTransforms();
        Assert.AreEqual(sim ? outro.transform : null, H.OutroAlvo(a, alvo.transform));
        Assert.IsNull(H.OutroAlvo(Unidade<ElfoMago>(0f, Faccao.Jogador), alvo.transform), "so flecha");
    }

    [UnityTest]
    public IEnumerator Should_PushBack_NeverChiefs([Values] bool sim)
    {
        Aprender(sim, "elf_brisa");
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        UnidadeController e = Inimigo(5f), chefe = Inimigo(5f);
        chefe.Chefe = true;
        a.GolpePegou(e);
        a.GolpePegou(chefe);
        yield return new WaitForSeconds(.6f);
        Assert.AreEqual(sim, e.transform.position.x > 6f);
        Assert.AreEqual(5f, chefe.transform.position.x, .1f);
    }

    [Test]
    public void Should_HurtFarAndFromBehind_AndLessWithStorm()
    {
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        UnidadeController longe = Inimigo(15f), perto = Inimigo(3f);
        perto.gameObject.AddComponent<AnimadorCriatura>().OlharPara(new Vector2(20f, 0f));
        Aprender();
        Assert.AreEqual(100, Golpe(a, longe));
        Assert.AreEqual(100, Golpe(a, perto));
        Aprender("elf_aguia");
        Assert.AreEqual(140, Golpe(a, longe));
        Assert.AreEqual(100, Golpe(a, perto));
        Aprender("elf_emboscada");
        Assert.AreEqual(150, Golpe(a, perto), "de costas");
        perto.GetComponent<AnimadorCriatura>().OlharPara(new Vector2(-20f, 0f));
        Assert.AreEqual(100, Golpe(a, perto), "de frente nao vale");
        Aprender("elf_tempestade");
        Assert.AreEqual(70, Golpe(a, longe));
        Assert.AreEqual(100, Golpe(Unidade<ElfoMago>(0f, Faccao.Jogador), longe), "magia nao perde");
        Assert.AreEqual(16, H.CopiasNoTornado(8));
    }

    [UnityTest]
    public IEnumerator Should_HealOnlyNearStandingTree([Values] bool sim)
    {
        Aprender(sim, "elf_seiva");
        var perto = Unidade<ElfoMago>(0f, Faccao.Jogador);
        var longe = Unidade<ElfoMago>(30f, Faccao.Jogador);
        new GameObject("Arvore", typeof(SpriteRenderer)).AddComponent<ArvoreDeCorte>();
        yield return null;
        perto.PerderVida(500, false);
        longe.PerderVida(500, false);
        yield return new WaitForSeconds(1.2f);
        Assert.AreEqual(sim, perto.GetVidaAtual() > 500);
        Assert.LessOrEqual(perto.GetVidaAtual(), 540);
        Assert.AreEqual(500, longe.GetVidaAtual());
    }

    [Test]
    public void Should_PrickOnlyMeleeAttackers([Values] bool sim)
    {
        Aprender(sim, "elf_espinhos");
        var a = Unidade<ElfoMago>(0f, Faccao.Jogador);
        UnidadeController e = Inimigo(1f), longe = Inimigo(12f);
        e.ExecutarAtaqueIA(a);
        longe.ExecutarAtaqueIA(a);
        Assert.AreEqual(sim ? 970 : 1000, e.GetVidaAtual());
        Assert.AreEqual(1000, longe.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_WakeTheForest_AndRaiseTowerCost([Values] bool sim)
    {
        Aprender(sim, "elf_desperta");
        UnidadeController perto = Inimigo(3f), longe = Inimigo(20f);
        new GameObject("Arvore", typeof(SpriteRenderer)).AddComponent<ArvoreDeCorte>().Vestir(FolhaDaArvore());
        yield return new WaitForSeconds(.3f);
        Assert.AreEqual(sim ? 1000 - ArvoreDeCorte.DanoDoGalho : 1000, perto.GetVidaAtual());
        Assert.AreEqual(1000, longe.GetVidaAtual());
        Assert.AreEqual(sim ? 120 : 100, H.CustoDaTorre(100));
    }

    private static string FolhaDaArvore() => "Recursos/natural";

    [Test]
    public void Should_DodgeWithLuckOnly([Values] bool sim)
    {
        Aprender(sim, "elf_passo");
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        Assert.AreEqual(sim, H.Escapou(a));
        Assert.IsFalse(H.Escapou(Inimigo(1f)));
        H.SorteFixa = .99f;
        Assert.IsFalse(H.Escapou(a));
    }

    [Test]
    public void Should_MarkTarget_ThatTakesMoreFromEverything([Values] bool sim)
    {
        Aprender(sim, "elf_marca");
        UnidadeController e = Inimigo(3f);
        Unidade<ElfoMago>(0f, Faccao.Jogador).GolpePegou(e);
        int antes = e.GetVidaAtual();
        ServicoAplicacaoDano.Aplicar(e, Vector3.zero, 100, PedidoDanoFlutuante.Criar(100, TipoDanoCombate.Elemental), false);
        Assert.AreEqual(sim ? 125 : 100, antes - e.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_VanishAfterKill_ThenComeBack([Values] bool sim)
    {
        Aprender(sim, "elf_sumico");
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        UnidadeController e = Inimigo(3f);
        a.GolpePegou(e);
        Assert.IsFalse(EstadoDaUnidade.Invisivel(a), "sem matar nao some");
        e.PerderVida(5000, false);
        a.GolpePegou(e);
        Assert.AreEqual(sim, EstadoDaUnidade.Invisivel(a));
        Time.timeScale = 8f;
        yield return new WaitForSeconds(H.TempoSumido + .2f);
        Time.timeScale = 1f;
        Assert.IsFalse(EstadoDaUnidade.Invisivel(a));
    }

    [UnityTest]
    public IEnumerator Should_HideAssassinsBetweenAttacks_WithHalfLife([Values] bool sim)
    {
        Aprender(sim, "elf_fantasma");
        var a = Unidade<ElfoAssassino>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 500 : 1000, a.vidaMaxima);
        Assert.AreEqual(sim, EstadoDaUnidade.Invisivel(a));
        a.NotificarAtaque();
        Assert.IsFalse(EstadoDaUnidade.Invisivel(a), "aparece quando ataca");
        yield return new WaitForSeconds(.7f);
        Assert.AreEqual(sim, EstadoDaUnidade.Invisivel(a));
        Assert.AreEqual(1000, Unidade<ElfoMago>(3f, Faccao.Jogador).vidaMaxima);
    }

    [UnityTest]
    public IEnumerator Should_NotTargetInvisible([Values] bool some)
    {
        Aprender();
        var a = Unidade<ElfoMago>(0f, Faccao.Jogador);
        UnidadeController e = Inimigo(3f);
        e.enabled = true;
        foreach (var c in Object.FindObjectsByType<CircleCollider2D>(FindObjectsSortMode.None)) c.isTrigger = false; // a mira só vê corpo sólido
        var ia = e.gameObject.AddComponent<SistemaIAUnidade>();
        yield return new WaitForSeconds(.6f);
        Assert.AreEqual(a, ia.AlvoAtual);
        if (some) EstadoDaUnidade.De(a).Sumir(5f);
        yield return new WaitForSeconds(.4f);
        Assert.AreEqual(some, ia.AlvoAtual == null);
    }

    // ─── Anão ───

    [Test]
    public void Should_HurtCloseWithBuckshot_AndArmorTroops([Values] bool sim)
    {
        Aprender(sim ? new[] { "ana_chumbo", "ana_aco" } : new string[0]);
        var b = Unidade<AnaoBucaneiro>(0f, Faccao.Jogador);
        UnidadeController perto = Inimigo(4f), longe = Inimigo(8f);
        Assert.AreEqual(sim ? 140 : 100, Golpe(b, perto));
        Assert.AreEqual(100, Golpe(b, longe));
        Assert.AreEqual(sim ? 85 : 100, Golpe(perto, b));
    }

    [Test]
    public void Should_ReloadFaster_AndExplodeWithShorterRange([Values] bool sim)
    {
        Aprender();
        var b = Unidade<AnaoBucaneiro>(0f, Faccao.Jogador);
        (float ritmo, float alcance) = (b.GetIntervaloAtaque(), b.AlcanceDeTiro);
        Aprender(sim ? new[] { "ana_recarga", "ana_pesado" } : new string[0]);
        Assert.AreEqual(sim ? ritmo / 1.2f : ritmo, b.GetIntervaloAtaque(), .001f);
        Assert.AreEqual(sim ? alcance * .75f : alcance, b.AlcanceDeTiro, .001f);
        UnidadeController alvo = Inimigo(6f), lado = Inimigo(7f), longe = Inimigo(12f);
        Physics2D.SyncTransforms();
        b.GolpePegou(alvo);
        Assert.AreEqual(sim, lado.GetVidaAtual() < 1000);
        Assert.AreEqual(1000, longe.GetVidaAtual());
    }

    [Test]
    public void Should_SplashWithExtraCharge_OnlyWhenLearned()
    {
        Aprender();
        Assert.AreEqual(0f, H.CargaDoCanhao);
        Aprender("ana_carga");
        Assert.AreEqual(.5f, H.CargaDoCanhao);
    }

    [UnityTest]
    public IEnumerator Should_SplashAroundCannonTarget([Values] bool sim)
    {
        Aprender(sim ? "ana_carga" : "ana_aco");
        UnidadeController alvo = Inimigo(0f), lado = Inimigo(1.5f), longe = Inimigo(9f);
        TiroDeTorre.Criar(new Vector3(-2f, 0f), alvo.transform, TipoTorre.Besta, 100, null, 1f);
        yield return new WaitForSeconds(.6f);
        Assert.AreEqual(900, alvo.GetVidaAtual());
        Assert.AreEqual(sim ? 950 : 1000, lado.GetVidaAtual());
        Assert.AreEqual(1000, longe.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_ShortenSpellsOnTowers([Values] bool sim)
    {
        Aprender(sim ? "ana_reparo" : "ana_aco");
        TorreController t = Torre();
        Assert.IsTrue(t.Enfeiticar(0f, 1f, "sono"));
        yield return new WaitForSeconds(.7f);
        Assert.AreEqual(!sim, t.Enfeiticada);
    }

    [Test]
    public void Should_ResistSpell_AndRestAfterwards([Values] bool sim)
    {
        Aprender(sim ? "ana_reforco" : "ana_aco");
        TorreController t = Torre();
        Assert.AreEqual(!sim, t.Enfeiticar(0f, 5f, "sono"));
        Assert.AreEqual(!sim, t.Enfeiticada);
        Assert.IsFalse(t.PodeEnfeiticar, "resistir tambem da descanso, senao o feitico tenta de novo na hora");
    }

    [Test]
    public void Should_DiscountUpgrades_AndRaiseAllWithFever()
    {
        Aprender("ana_desconto");
        Assert.AreEqual(80, H.CustoDeMelhorar(100));
        Assert.AreEqual(100, H.CustoDaTorre(100));
        Aprender("ana_febre");
        Assert.AreEqual(120, H.CustoDeMelhorar(100));
        Assert.AreEqual(120, H.CustoDaTorre(100));
        Assert.AreEqual(120, H.CustoDaTropa(100));
    }

    [Test]
    public void Should_LetOneMasterpiece_AndStopOthersEarlier([Values] bool sim)
    {
        Aprender(sim ? "ana_obra" : "ana_aco");
        Cofre(100000);
        new GameObject("Torres").AddComponent<TorresManager>();
        TorreController a = Torre(), b = Torre(9f);
        while (a.Melhorar()) { }
        while (b.Melhorar()) { }
        Assert.AreEqual(sim ? 4 : 3, a.Nivel);
        Assert.AreEqual(sim ? 2 : 3, b.Nivel);
        Assert.Less(a.ValorDeVenda, a.Dados.custoConstrucao * 8);
    }

    [Test]
    public void Should_NeverSellOrUpgradeBorrowedTower()
    {
        Aprender();
        Cofre(1000);
        TorreController t = Torre();
        t.Provisoria = true;
        Assert.IsFalse(t.Melhorar());
        t.Vender();
        Assert.AreEqual(1000, OuroManager.Instance.GetOuro());
        Assert.IsTrue(t.EstaViva);
    }

    [Test]
    public void Should_StunWithHammer_OnlyWarriors([Values] bool sim)
    {
        Aprender(sim ? "ana_martelada" : "ana_aco");
        UnidadeController a = Inimigo(1f), b = Inimigo(2f);
        Unidade<AnaoGuerreiro>(0f, Faccao.Jogador).GolpePegou(a);
        Unidade<AnaoMago>(0f, Faccao.Jogador).GolpePegou(b);
        Assert.AreEqual(sim, EstadoDaUnidade.De(a).Presa);
        Assert.IsFalse(EstadoDaUnidade.De(b).Presa);
    }

    [Test]
    public void Should_BringMoreGold_AndOilForTowers()
    {
        new GameObject("Torres").AddComponent<TorresManager>();
        Aprender("ana_aco");
        H.AoEntregarOuro();
        Assert.AreEqual((10, 0), (H.OuroDaMina(10), TorresManager.Instancia.TirosComOleo));
        Aprender("ana_picareta");
        Assert.AreEqual(12, H.OuroDaMina(10));
        Aprender("ana_veio");
        Assert.AreEqual(20, H.OuroDaMina(10));
        H.SorteFixa = .99f;
        Assert.AreEqual(10, H.OuroDaMina(10));
        Aprender("ana_oleo");
        H.AoEntregarOuro();
        Assert.AreEqual(H.TirosComOleo, TorresManager.Instancia.TirosComOleo);
        UnidadeController e = Inimigo(1f);
        H.NoTiroDeTorre(e);
        Assert.IsTrue(ElementosDaUnidade.Tem(e, Elemento.Oleo));
        Assert.AreEqual(H.TirosComOleo - 1, TorresManager.Instancia.TirosComOleo);
    }

    [Test]
    public void Should_SpeedUpOnlyMiners([Values] bool sim)
    {
        Aprender(sim ? "ana_carrinho" : "ana_aco");
        Assert.AreEqual(sim ? 1.25f : 1f, EstadoDaUnidade.De(Unidade<AnaoMineiroController>(0f, Faccao.Jogador)).Passo, .001f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(Unidade<AnaoGuerreiro>(3f, Faccao.Jogador)).Passo, .001f);
    }

    [Test]
    public void Should_DrinkHealAndHitHarder([Values] bool sim)
    {
        Aprender(sim ? "ana_cerveja" : "ana_aco");
        var g = Unidade<AnaoGuerreiro>(0f, Faccao.Jogador);
        g.PerderVida(500, false);
        g.GolpePegou(Inimigo(1f));
        Assert.AreEqual(sim ? 600 : 500, g.GetVidaAtual());
        Assert.AreEqual(sim ? 1.25f : 1f, EstadoDaUnidade.De(g).Dano, .001f);
    }

    [Test]
    public void Should_HitHarderWithSavedGold_UpToLimit([Values(0, 250, 5000)] int ouro)
    {
        Aprender("ana_febre");
        Cofre(ouro);
        Assert.AreEqual(ouro == 0 ? 1f : ouro == 250 ? 1.1f : 1.5f, H.Dano(Unidade<AnaoGuerreiro>(0f, Faccao.Jogador)), .001f);
        Assert.AreEqual(1f, H.Dano(Inimigo(1f)));
    }

    [Test]
    public void Should_HaveWholeTreesInTheBank([Values(TipoRaca.Elfo, TipoRaca.Anao)] TipoRaca raca)
    {
        TalentTreeDatabase banco = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry[] nos = banco.arvoresPorRaca.First(a => a.raca == raca).nos;
        Assert.AreEqual(18, nos.Length);
        Assert.AreEqual(18, nos.Select(n => n.id).Distinct().Count());
        Assert.AreEqual(3, nos.Select(n => n.caminho).Distinct().Count());
        Assert.IsTrue(nos.All(n => n.icone != null && n.anteriorId == (n.linha == 0 ? "" : nos.First(m => m.coluna == n.coluna && m.linha == n.linha - 1).id)));
        Assert.IsTrue(banco.ObterPoderes(raca).Length == 4 && banco.ObterPoderes(raca).All(p => PoderDoJogador.De(p.id) != null && p.icone != null));
    }
}
