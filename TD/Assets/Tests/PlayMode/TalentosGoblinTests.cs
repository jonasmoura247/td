using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using H = HabilidadeDoJogador;

/// <summary>Protege as habilidades aprendidas do goblin: cada regra com e sem ela.</summary>
public class TalentosGoblinTests
{
    private const TipoEfeitoStatusDot Fogo = TipoEfeitoStatusDot.Queimadura, Veneno = TipoEfeitoStatusDot.Veneno;

    [SetUp]
    public void Preparar() => (H.SorteFixa, Combinacoes.ChanceDeAtordoar) = (0f, 0f);

    [TearDown]
    public void Limpar()
    {
        (H.SorteFixa, Combinacoes.ChanceDeAtordoar) = (null, .25f);
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private static void Aprender(params string[] ids)
    {
        var d = new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin };
        d.NormalizarTalentos();
        d.talentos.nosDesbloqueados.AddRange(ids);
        PerfilJogadorAtivo.DefinirPerfil(d);
    }

    private static void Aprender(bool sim, string id) => Aprender(sim ? new[] { id } : new string[0]);

    private static UnidadeController Unidade(float x, Faccao lado, int vida = 1000)
    {
        var go = new GameObject(lado.ToString(), typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D));
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = new Vector3(x, 0f);
        var u = go.AddComponent<UnidadeController>();
        (u.vidaMaxima, u.faccao, u.danoBase) = (vida, lado, 100);
        u.DefinirFaccaoParaSpawn(lado);
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static bool Bater(UnidadeController u, int dano) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico), false);
    private static int Perdeu(UnidadeController u) => u.vidaMaxima - u.GetVidaAtual();
    private static void Por(UnidadeController u, TipoEfeitoStatusDot t) => ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(t));

    [Test]
    public void Should_ChargeLess_WithBando([Values] bool sim)
    {
        Aprender(sim, "gob_bando");
        Assert.AreEqual(sim ? 92 : 100, H.CustoDaTropa(100));
    }

    [Test]
    public void Should_BringMoreTroops_WithMaisUmAndHorda([Values] bool maisUm, [Values] bool horda, [Values] bool sorte)
    {
        Aprender(new[] { maisUm ? "gob_mais_um" : "", horda ? "gob_horda" : "" });
        H.SorteFixa = sorte ? 0f : 1f;
        Assert.AreEqual((horda ? 2 : 1) + (maisUm && sorte ? 1 : 0), H.PorCompra());
    }

    [UnityTest]
    public IEnumerator Should_WeakenTroops_ButNotEnemiesNorMiners_WithHorda()
    {
        Aprender("gob_horda");
        UnidadeController tropa = Unidade(0f, Faccao.Jogador), rival = Unidade(30f, Faccao.Inimigo);
        yield return null;
        Assert.AreEqual(600, tropa.vidaMaxima);
        Assert.AreEqual(600, tropa.GetVidaAtual());
        Assert.AreEqual(1000, rival.vidaMaxima);
    }

    [UnityTest]
    public IEnumerator Should_HitHarder_ForEachGoblinNear([Values(0, 2, 7)] int perto, [Values] bool sim)
    {
        Aprender(sim, "gob_empurra");
        UnidadeController tropa = Unidade(0f, Faccao.Jogador);
        for (int i = 0; i < perto; i++) Unidade(.5f + i * .1f, Faccao.Jogador);
        Unidade(1f, Faccao.Inimigo);
        Unidade(30f, Faccao.Jogador);
        yield return new WaitForFixedUpdate();
        Assert.AreEqual(sim ? 100 + 5 * Mathf.Min(5, perto) : 100, tropa.GetDanoAtaque());
    }

    [UnityTest]
    public IEnumerator Should_WalkFaster_WithCorreria([Values] bool sim)
    {
        Aprender(sim, "gob_correria");
        UnidadeController tropa = Unidade(0f, Faccao.Jogador), rival = Unidade(30f, Faccao.Inimigo);
        yield return null;
        Assert.AreEqual(sim ? 1.15f : 1f, EstadoDaUnidade.De(tropa).Passo, .001f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(rival).Passo, .001f);
    }

    [UnityTest]
    public IEnumerator Should_AttackFaster_WhenAnotherTroopFalls([Values] bool sim)
    {
        Aprender(sim, "gob_raiva");
        UnidadeController cai = Unidade(0f, Faccao.Jogador), perto = Unidade(2f, Faccao.Jogador), longe = Unidade(40f, Faccao.Jogador);
        yield return new WaitForFixedUpdate();
        float antes = perto.GetIntervaloAtaque();
        cai.PerderVida(5000, false);
        Assert.AreEqual(sim ? antes / 1.3f : antes, perto.GetIntervaloAtaque(), .001f);
        Assert.AreEqual(antes, longe.GetIntervaloAtaque(), .001f);
        Assert.AreEqual(100, perto.GetDanoAtaque(), "bate mais rapido, nao mais forte");
        Assert.AreEqual(1f, EstadoDaUnidade.De(perto).Ritmo, "o passo nao muda");
    }

    [Test]
    public void Should_ChangePoisonAndFire_OnlyOnEnemies([Values] bool sim)
    {
        Aprender(sim ? new[] { "gob_gosma", "gob_pavio", "gob_tudo_explode" } : new string[0]);
        UnidadeController rival = Unidade(0f, Faccao.Inimigo), tropa = Unidade(30f, Faccao.Jogador);
        Assert.AreEqual(sim ? 9 : 6, H.DuracaoDoVeneno(rival, 6));
        Assert.AreEqual(sim ? 1.5f : 1f, H.DanoPorTempo(rival, Fogo), .001f);
        Assert.AreEqual(sim ? .6f : 1f, H.DanoPorTempo(rival, Veneno), .001f);
        Assert.AreEqual(6, H.DuracaoDoVeneno(tropa, 6));
        Assert.AreEqual(1f, H.DanoPorTempo(tropa, Fogo) * H.DanoPorTempo(tropa, Veneno), .001f);
    }

    [UnityTest]
    public IEnumerator Should_BurnHarder_WithPavio([Values] bool sim)
    {
        Aprender(sim, "gob_pavio");
        UnidadeController u = Unidade(0f, Faccao.Inimigo);
        yield return new WaitForFixedUpdate();
        Por(u, Fogo);
        for (float t = 0f; t < 3f && Perdeu(u) == 0; t += Time.deltaTime) yield return null;
        Assert.AreEqual(sim ? 9 : 6, Perdeu(u));
    }

    [UnityTest]
    public IEnumerator Should_ReachFarther_WithEstouro([Values] bool sim)
    {
        Aprender(sim, "gob_estouro");
        UnidadeController centro = Unidade(0f, Faccao.Inimigo), borda = Unidade(4.5f, Faccao.Inimigo);
        yield return new WaitForFixedUpdate();
        Combinacoes.Explodir(centro, 1f);
        Assert.Greater(Perdeu(centro), 0);
        Assert.AreEqual(sim, Perdeu(borda) > 0);
    }

    [UnityTest]
    public IEnumerator Should_Explode_WhenPoisonedEnemyDies([Values] bool sim, [Values] bool veneno)
    {
        Aprender(sim, "gob_tudo_explode");
        UnidadeController cai = Unidade(0f, Faccao.Inimigo), perto = Unidade(2f, Faccao.Inimigo), tropa = Unidade(-2f, Faccao.Jogador);
        yield return new WaitForFixedUpdate();
        if (veneno) Por(cai, Veneno);
        cai.PerderVida(5000, false);
        Assert.AreEqual(sim && veneno, Perdeu(perto) > 0);
        Assert.AreEqual(0, Perdeu(tropa));
    }

    [Test]
    public void Should_PayMore_WithMaoLeveAndSaqueador([Values] bool mao, [Values] bool saque, [Values] bool sorte)
    {
        Aprender(new[] { mao ? "gob_mao_leve" : "", saque ? "gob_saqueador" : "" });
        H.SorteFixa = sorte ? 0f : 1f;
        Assert.AreEqual(10 * (saque ? 2 : 1) * (mao && sorte ? 2 : 1), H.OuroPorMorte(10));
        Assert.AreEqual(0, H.OuroPorMorte(0), "quem nao paga continua sem pagar");
    }

    [UnityTest]
    public IEnumerator Should_PayNoMineGold_BetweenWaves_WithSaqueador([Values] bool sim, [Values] bool naOnda)
    {
        Aprender(sim, "gob_saqueador");
        Assert.AreEqual(10, H.OuroDaMina(10), "sem ondas no mapa, paga");
        LogAssert.ignoreFailingMessages = true; // o gerente sozinho reclama do que falta na cena
        var ondas = new GameObject("Ondas").AddComponent<WaveManager>();
        typeof(WaveManager).GetField("waveAtiva", System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Instance).SetValue(ondas, naOnda);
        Assert.AreEqual(sim && !naOnda ? 0 : 10, H.OuroDaMina(10));
        Object.DestroyImmediate(ondas.gameObject);
        yield return null;
    }

    [Test]
    public void Should_SellForMore_WithSucata([Values] bool sim)
    {
        Aprender(sim, "gob_sucata");
        Assert.AreEqual(sim ? 85 : 70, TorreEconomia.ValorDeVenda(100, 0, H.ParteDaVenda(TorreEconomia.ParteDaVenda)));
        Assert.Less(H.VendaComSucata, 1f, "vender nunca da lucro");
    }

    [UnityTest]
    public IEnumerator Should_DodgeHit_OnlyWhenAlmostDead_WithFuga([Values] bool sim, [Values] bool fraca, [Values] bool sorte)
    {
        Aprender(sim, "gob_fuga");
        H.SorteFixa = sorte ? 0f : 1f;
        UnidadeController tropa = Unidade(0f, Faccao.Jogador);
        yield return null;
        if (fraca) tropa.PerderVida(750, false);
        int antes = tropa.GetVidaAtual();
        Assert.AreEqual(!(sim && fraca && sorte), Bater(tropa, 10));
        Assert.AreEqual(sim && fraca && sorte ? antes : antes - 10, tropa.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_HoldTarget_WithArmadilha()
    {
        UnidadeController u = Unidade(0f, Faccao.Inimigo);
        yield return null;
        UnidadeModificadores.Sortear(new TalentEffectEntry { stat = StatTalento.ChancePrender, valorPercentual = 100f }, u);
        Assert.IsTrue(EstadoDaUnidade.De(u).Presa);
        Assert.IsTrue(Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Any(e => e.name == "Efeito_teia"));
        yield return new WaitForSeconds(UnidadeModificadores.TempoPreso + .2f);
        Assert.IsFalse(EstadoDaUnidade.De(u).Presa);
    }

    [UnityTest]
    public IEnumerator Should_GiveUpAndLeave_WithSuborno([Values("aceita", "sem habilidade", "sem sorte", "com vida", "chefe")] string caso)
    {
        Aprender(caso != "sem habilidade", "gob_suborno");
        H.SorteFixa = caso == "sem sorte" ? 1f : 0f;
        var rota = new GameObject("Rota").transform;
        foreach (float x in new[] { 0f, 4f, 8f }) { var p = new GameObject("P").transform; p.SetParent(rota); p.position = new Vector3(x, 0f); }
        UnidadeController u = Unidade(0f, Faccao.Inimigo);
        var m = u.gameObject.AddComponent<MovimentoUnidade>();
        m.DefinirRota(rota);
        u.Chefe = caso == "chefe";
        for (float t = 0f; t < 3f && m.IndiceWaypointAtual < 2; t += Time.deltaTime) yield return null;
        if (caso != "com vida") u.PerderVida(800, false);
        Bater(u, 10);
        bool aceita = caso == "aceita";
        Assert.AreEqual(aceita, u.TryGetComponent(out Desistente _));
        for (float t = 0f; t < 4f && u != null; t += Time.deltaTime) yield return null;
        Assert.AreEqual(aceita, u == null, "quem desiste vai embora; os outros ficam");
    }

    [Test]
    public void Should_AskForPreviousAndRefund_InPath()
    {
        TalentTreeDatabase banco = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry[] nos = banco.ObterNos(TipoRaca.Goblin);
        Assert.AreEqual(18, nos.Length);
        Assert.AreEqual(4, banco.ObterPoderes(TipoRaca.Goblin).Length);
        foreach (var c in nos.GroupBy(n => n.caminho))
        {
            CollectionAssert.AreEqual(new[] { 2, 4, 6, 8, 10, 12 }, c.Select(n => n.nivelMinimoRaca));
            CollectionAssert.AreEqual(new[] { 1, 1, 1, 1, 1, 2 }, c.Select(n => n.custoPontos));
            CollectionAssert.AreEqual(c.Select(n => n.id).Take(5), c.Select(n => n.anteriorId).Skip(1));
        }

        var d = new DadosSlotSave(0, TipoRaca.Goblin, GeneroChefe.Masculino);
        d.AdicionarExpPermanenteRaca(TipoRaca.Goblin, 10000000);
        Assert.IsFalse(TalentosRegras.TentarDesbloquear("gob_empurra", banco, d), "falta a anterior");
        Assert.IsTrue(TalentosRegras.TentarDesbloquear("gob_bando", banco, d));
        Assert.IsTrue(TalentosRegras.TentarDesbloquear("gob_empurra", banco, d));
        int gastando = d.talentos.pontosDisponiveis;
        d.talentos.nosDesbloqueados.Add("gob_l2_c");
        banco.RecalcularPontosDisponiveis(d);
        CollectionAssert.DoesNotContain(d.talentos.nosDesbloqueados, "gob_l2_c", "o que saiu da arvore e esquecido");
        Assert.AreEqual(gastando, d.talentos.pontosDisponiveis);
        Assert.IsTrue(TalentosRegras.TentarReverter("gob_bando", banco, d));
        Assert.IsEmpty(d.talentos.nosDesbloqueados, "desfazer leva as seguintes junto");
        Assert.AreEqual(gastando + 2, d.talentos.pontosDisponiveis);
    }
}
