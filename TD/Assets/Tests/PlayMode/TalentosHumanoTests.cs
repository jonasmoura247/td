using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using H = HabilidadeDoJogador;

/// <summary>Protege as habilidades aprendidas do humano: cada regra com e sem ela.</summary>
public class TalentosHumanoTests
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
        var d = new DadosSlotSave { ocupado = true, raca = TipoRaca.Humano };
        d.NormalizarTalentos();
        d.talentos.nosDesbloqueados.AddRange(ids);
        PerfilJogadorAtivo.DefinirPerfil(d);
    }

    private static void Aprender(bool sim, string id) => Aprender(sim ? new[] { id } : new string[0]);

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
        return u;
    }

    private static int Golpe(UnidadeController autor, UnidadeController alvo, int dano = 100) => H.DanoDoGolpe(autor, alvo, dano, out _);

    [Test]
    public void Should_ProtectWarriorFromTheFront([Values] bool sim)
    {
        Aprender(sim, "hum_escudo");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var frente = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        var costas = Unidade<UnidadeController>(-1f, Faccao.Inimigo);
        g.gameObject.AddComponent<AnimadorCriatura>().OlharPara(new Vector2(5f, 0f));
        Assert.AreEqual(sim ? 75 : 100, Golpe(frente, g));
        Assert.AreEqual(100, Golpe(costas, g), "pelas costas o escudo nao ajuda");
        Assert.AreEqual(100, Golpe(frente, Unidade<HumanoArqueiroController>(0f, Faccao.Jogador)), "so guerreiro");
    }

    [Test]
    public void Should_ArmorWarriorsStandingTogether_UpToThree([Values] bool sim)
    {
        Aprender(sim, "hum_lado");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        Assert.AreEqual(100, Golpe(e, g), "sozinho nao ganha");
        for (int i = 1; i <= 5; i++) Unidade<HumanoGuerreiro>(i * .3f, Faccao.Jogador);
        Physics2D.SyncTransforms();
        Assert.AreEqual(sim ? 76 : 100, Golpe(e, g));
    }

    [Test]
    public void Should_ProtectStillWarriors_ButWalkSlower([Values] bool sim)
    {
        Aprender(sim, "hum_parede");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        Assert.AreEqual(sim ? 50 : 100, Golpe(e, g));
        g.GetComponent<Rigidbody2D>().linearVelocity = Vector2.right * 4f;
        Assert.AreEqual(100, Golpe(e, g), "andando nao vale");
        Assert.AreEqual(sim ? .7f : 1f, EstadoDaUnidade.De(g).Passo, .001f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(Unidade<HumanoArqueiroController>(3f, Faccao.Jogador)).Passo, .001f);
    }

    [Test]
    public void Should_StrikeBack_OnlyWarriorsAndWithLuck([Values] bool sim)
    {
        Aprender(sim, "hum_revide");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        e.ExecutarAtaqueIA(g);
        Assert.Less(g.GetVidaAtual(), 1000);
        Assert.AreEqual(!sim, e.GetVidaAtual() == 1000);
        H.SorteFixa = .99f;
        int antes = e.GetVidaAtual();
        e.ExecutarAtaqueIA(g);
        Assert.AreEqual(antes, e.GetVidaAtual(), "sem sorte nao devolve");
    }

    [Test]
    public void Should_DrawEnemiesToWarriors_AndGrowCastle([Values] bool sim)
    {
        Aprender(sim ? new[] { "hum_segura", "hum_pedra" } : new string[0]);
        Assert.AreEqual(sim ? H.Chamado : 0f, H.Atracao(Unidade<HumanoGuerreiro>(0f, Faccao.Jogador)));
        Assert.AreEqual(0f, H.Atracao(Unidade<HumanoArqueiroController>(0f, Faccao.Jogador)));
        Assert.AreEqual(sim ? 1250 : 1000, H.VidaDoCastelo(1000));
    }

    [Test]
    public void Should_CritWithArchers_TripleForElite()
    {
        Aprender();
        var a = Unidade<HumanoArqueiroController>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(5f, Faccao.Inimigo);
        float normal = a.GetIntervaloAtaque();
        Assert.AreEqual(100, H.DanoDoGolpe(a, e, 100, out bool c));
        Assert.IsFalse(c);
        Aprender("hum_mira");
        Assert.AreEqual(150, H.DanoDoGolpe(a, e, 100, out c));
        Assert.IsTrue(c);
        Assert.AreEqual(normal, a.GetIntervaloAtaque(), .001f);
        Aprender("hum_mira", "hum_elite");
        Assert.AreEqual(300, Golpe(a, e));
        Assert.AreEqual(normal / .75f, a.GetIntervaloAtaque(), .001f, "a elite atira mais devagar");
        H.SorteFixa = .99f;
        Assert.AreEqual(100, H.DanoDoGolpe(a, e, 100, out c));
        Assert.IsFalse(c);
    }

    [Test]
    public void Should_PierceHalfTheArmor([Values] bool sim)
    {
        Aprender(sim, "hum_ponta");
        var a = Unidade<HumanoArqueiroController>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(5f, Faccao.Inimigo);
        var r = e.gameObject.AddComponent<ResistenciaDano>();
        r.resistenciaFisica = .5f;
        Assert.AreEqual(sim ? 75 : 50, e.DepoisDaArmadura(Golpe(a, e), TipoDanoCombate.Fisico));
        r.resistenciaFisica = -.5f;
        Assert.AreEqual(150, e.DepoisDaArmadura(Golpe(a, e), TipoDanoCombate.Fisico), "quem e fraco continua fraco");
        r.resistenciaFisica = 1f;
        Assert.AreEqual(0, e.DepoisDaArmadura(Golpe(a, e), TipoDanoCombate.Fisico), "imune continua imune");
    }

    [Test]
    public void Should_ReachFartherWithNewString([Values] bool sim)
    {
        Aprender(sim, "hum_corda");
        var a = Unidade<HumanoArqueiroController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 30f : 25f, a.AlcanceDeTiro, .01f);
        PatrulhaUnidade.Preparar(a);
        Assert.AreEqual(sim ? 30f : 25f, a.GetComponent<SistemaIAUnidade>().alcanceAtaque, .01f);
    }

    [UnityTest]
    public IEnumerator Should_RepeatArrowOrMagic([Values] bool sim, [Values] bool mago)
    {
        Aprender(sim, mago ? "hum_eco" : "hum_dupla");
        UnidadeController u = mago ? Unidade<HumanoFeiticeiraController>(0f, Faccao.Jogador) : Unidade<HumanoArqueiroController>(0f, Faccao.Jogador);
        u.ExecutarAtaqueIA(Unidade<UnidadeController>(20f, Faccao.Inimigo));
        yield return new WaitForSeconds(.3f);
        Assert.AreEqual(sim ? 2 : 1, Object.FindObjectsByType<LancaProjetil>(FindObjectsSortMode.None).Length + Object.FindObjectsByType<FireballProjetil>(FindObjectsSortMode.None).Length);
    }

    [Test]
    public void Should_HurtUndeadMore([Values] bool sim)
    {
        Aprender(sim, "hum_luz");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 140 : 100, Golpe(g, Unidade<MobEsqueleto>(1f, Faccao.Inimigo)));
        Assert.AreEqual(100, Golpe(g, Unidade<MobOrc>(1f, Faccao.Inimigo)));
    }

    [Test]
    public void Should_HitHarderNearHero([Values] bool sim)
    {
        Aprender(sim, "hum_coragem");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        Assert.AreEqual(100, Golpe(g, e), "sem heroi nao ha coragem");
        Unidade<HeroiPirataController>(2f, Faccao.Jogador);
        Physics2D.SyncTransforms();
        Assert.AreEqual(sim ? 125 : 100, Golpe(g, e));
    }

    [UnityTest]
    public IEnumerator Should_HealSlowly([Values] bool sim)
    {
        Aprender(sim, "hum_bencao");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(9f, Faccao.Inimigo);
        g.PerderVida(500, false);
        e.PerderVida(500, false);
        yield return new WaitForSeconds(1.2f);
        Assert.AreEqual(sim, g.GetVidaAtual() > 500);
        Assert.LessOrEqual(g.GetVidaAtual(), 520);
        Assert.AreEqual(500, e.GetVidaAtual());
    }

    [Test]
    public void Should_ComeBackFromDeath_MoreThanOnce()
    {
        Aprender("hum_milagre");
        var g = Unidade<HumanoGuerreiro>(0f, Faccao.Jogador);
        var e = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        for (int i = 0; i < 2; i++)
        {
            g.PerderVida(5000, false);
            Assert.IsTrue(g.EstaVivo);
            Assert.AreEqual(500, g.GetVidaAtual());
        }
        Assert.AreEqual(.5f, H.ForcaDaCura);
        H.SorteFixa = .99f;
        g.PerderVida(5000, false);
        Assert.IsFalse(g.EstaVivo);
        H.SorteFixa = 0f;
        e.PerderVida(5000, false);
        Assert.IsFalse(e.EstaVivo, "inimigo nao tem milagre");
    }

    [Test]
    public void Should_HaveWholeHumanTreeInTheBank()
    {
        TalentTreeDatabase banco = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry[] nos = banco.arvoresPorRaca.First(a => a.raca == TipoRaca.Humano).nos;
        Assert.AreEqual(18, nos.Length);
        Assert.AreEqual(3, nos.Select(n => n.caminho).Distinct().Count());
        Assert.IsTrue(nos.All(n => n.icone != null && n.anteriorId == (n.linha == 0 ? "" : nos.First(m => m.coluna == n.coluna && m.linha == n.linha - 1).id)));
        Assert.IsTrue(banco.ObterPoderes(TipoRaca.Humano).Length == 4 && banco.ObterPoderes(TipoRaca.Humano).All(p => PoderDoJogador.De(p.id) != null));
    }
}
