using NUnit.Framework;
using UnityEngine;

/// <summary>
/// Protege as regras do bestiário: registro de mortes, estágios,
/// espaços para runas e custo de remoção.
/// BestiarioModoTeste.Ativo deve estar false (padrão) para estes testes.
/// </summary>
public class BestiarioRegrasTests
{
    [SetUp]
    public void Setup()
    {
        BestiarioModoTeste.Ativo = false;
    }

    [TearDown]
    public void TearDown()
    {
        BestiarioModoTeste.Ativo = false;
    }

    // ── HELPERS ────────────────────────────────────────────────────────────

    private static BestiarioDatabase CriarDatabase(
        BestiarioCriaturaDef[] criaturas = null,
        BestiarioRunaDef[] runas = null)
    {
        var db = ScriptableObject.CreateInstance<BestiarioDatabase>();
        db.criaturas = criaturas ?? System.Array.Empty<BestiarioCriaturaDef>();
        db.runas     = runas     ?? System.Array.Empty<BestiarioRunaDef>();
        return db;
    }

    private static BestiarioCriaturaDef CriarCriatura(
        string id, int[] marcos, string racaId = "Humano")
    {
        return new BestiarioCriaturaDef
        {
            id = id, racaId = racaId, nomeExibicao = id,
            marcosMortes = marcos
        };
    }

    private static BestiarioRunaDef CriarRuna(
        string id)
    {
        return new BestiarioRunaDef
        {
            id = id, nomeExibicao = id,
            tipoEfeito = TipoEfeitoRuna.Nenhum
        };
    }

    private static DadosSlotSave CriarSave()
    {
        var dados = new DadosSlotSave(0, TipoRaca.Goblin, GeneroChefe.Masculino);
        dados.NormalizarBestiario();
        return dados;
    }

    // ── REGISTRO DE MORTES ─────────────────────────────────────────────────

    [Test]
    public void Should_IncrementKillCount_When_EnemyDies()
    {
        var criatura = CriarCriatura("goblin_guerreiro", new[] { 100 });
        var db = CriarDatabase(new[] { criatura });
        var dados = CriarSave();

        BestiarioRegras.RegistrarMorte("goblin_guerreiro", db, dados);

        Assert.AreEqual(1, BestiarioRegras.ObterMortes(dados, "goblin_guerreiro"));
    }

    [Test]
    public void Should_AccumulateKillCount_AcrossMultipleDeaths()
    {
        var criatura = CriarCriatura("goblin_guerreiro", new[] { 100 });
        var db = CriarDatabase(new[] { criatura });
        var dados = CriarSave();

        for (int i = 0; i < 5; i++)
            BestiarioRegras.RegistrarMorte("goblin_guerreiro", db, dados);

        Assert.AreEqual(5, BestiarioRegras.ObterMortes(dados, "goblin_guerreiro"));
    }

    [Test]
    public void Should_IgnoreRegistrarMorte_When_CreatureNotInDatabase()
    {
        var db = CriarDatabase(); // banco vazio
        var dados = CriarSave();

        BestiarioRegras.RegistrarMorte("criatura_inexistente", db, dados);

        Assert.AreEqual(0, BestiarioRegras.ObterMortes(dados, "criatura_inexistente"));
    }

    [Test]
    public void Should_NeverHaveNegativeKillCount()
    {
        // Garante que mortes nunca ficam negativas por manipulação direta
        var dados = CriarSave();
        var prog = BestiarioRegras.ObterOuCriarProgresso(dados.bestiario, "teste");
        prog.mortes = -5;

        var criatura = CriarCriatura("teste", new[] { 100 });
        var db = CriarDatabase(new[] { criatura });

        BestiarioRegras.RegistrarMorte("teste", db, dados);

        // Após RegistrarMorte com mortes=-5: Mathf.Max(0, -5+1) = 0
        Assert.GreaterOrEqual(BestiarioRegras.ObterMortes(dados, "teste"), 0);
    }

    // ── ESTÁGIOS ───────────────────────────────────────────────────────────

    [Test]
    public void Should_ObterEstagiosCompletos_ReturnCorrectCountForAllBoundaries()
    {
        var criatura = CriarCriatura("id", new[] { 100, 300, 500 });

        Assert.AreEqual(0, BestiarioRegras.ObterEstagiosCompletos(criatura, 0));
        Assert.AreEqual(0, BestiarioRegras.ObterEstagiosCompletos(criatura, 99));
        Assert.AreEqual(1, BestiarioRegras.ObterEstagiosCompletos(criatura, 100));
        Assert.AreEqual(1, BestiarioRegras.ObterEstagiosCompletos(criatura, 299));
        Assert.AreEqual(2, BestiarioRegras.ObterEstagiosCompletos(criatura, 300));
        Assert.AreEqual(3, BestiarioRegras.ObterEstagiosCompletos(criatura, 500));
        Assert.AreEqual(3, BestiarioRegras.ObterEstagiosCompletos(criatura, 9999));
    }

    // ── EQUIPAMENTO DE RUNAS ───────────────────────────────────────────────

    /// <summary>Uma criatura com espaços em 1 e 2 mortes e as runas pedidas na mochila.</summary>
    private static (BestiarioDatabase, DadosSlotSave) Bancada(int mortes, params string[] guardadas)
    {
        var db = CriarDatabase(new[] { CriarCriatura("lobo", new[] { 1, 2 }), CriarCriatura("orc", new[] { 1, 2 }) }, new[] { CriarRuna("eco"), CriarRuna("crit"), CriarRuna("veneno") });
        var dados = CriarSave();
        foreach (string c in new[] { "lobo", "orc" }) BestiarioRegras.ObterOuCriarProgresso(dados.bestiario, c).mortes = mortes;
        dados.bestiario.runasGuardadas.AddRange(guardadas);
        return (db, dados);
    }

    [Test]
    public void Should_NotEquipRuna_When_NoneStored()
    {
        var (db, dados) = Bancada(1);
        Assert.IsFalse(BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados));
    }

    [Test]
    public void Should_NotEquipRuna_When_NoSpaceOpened()
    {
        var (db, dados) = Bancada(0, "eco");
        Assert.IsFalse(BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados));
        Assert.AreEqual(1, dados.bestiario.runasGuardadas.Count);
    }

    [Test]
    public void Should_FitOneRunePerStage()
    {
        var (db, dados) = Bancada(1, "eco", "crit", "veneno");
        Assert.IsTrue(BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados));
        Assert.IsFalse(BestiarioRegras.TentarEquiparRuna("lobo", "crit", db, dados), "só um espaço aberto");
        BestiarioRegras.RegistrarMorte("lobo", db, dados);
        Assert.IsTrue(BestiarioRegras.TentarEquiparRuna("lobo", "crit", db, dados), "o segundo marco abre outro");
        Assert.IsFalse(BestiarioRegras.TentarEquiparRuna("lobo", "veneno", db, dados));
        CollectionAssert.AreEqual(new[] { "eco", "crit" }, BestiarioRegras.RunasNaCriatura(dados.bestiario, "lobo"));
    }

    [Test]
    public void Should_UseOneCopyPerCreature_AndNeverTwiceOnTheSame()
    {
        var (db, dados) = Bancada(2, "eco", "eco");
        Assert.IsTrue(BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados));
        Assert.IsFalse(BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados), "não soma com ela mesma");
        Assert.IsTrue(BestiarioRegras.TentarEquiparRuna("orc", "eco", db, dados));
        Assert.IsEmpty(dados.bestiario.runasGuardadas);
    }

    [Test]
    public void Should_GiveRuneBack_When_RemovedWithGold()
    {
        var (db, dados) = Bancada(1, "eco");
        BestiarioRegras.TentarEquiparRuna("lobo", "eco", db, dados);
        dados.ouro = 50;
        Assert.IsFalse(BestiarioRegras.TentarRemoverRunaComOuro("lobo", "eco", db, dados), "falta ouro");
        dados.ouro = 130;
        Assert.IsTrue(BestiarioRegras.TentarRemoverRunaComOuro("lobo", "eco", db, dados));
        Assert.AreEqual(30, dados.ouro);
        CollectionAssert.AreEqual(new[] { "eco" }, dados.bestiario.runasGuardadas);
    }

    // ── CUSTO DE REMOÇÃO ───────────────────────────────────────────────────

    [Test]
    public void Should_CalculateRunaRemovalCost_BasedOnPlayerLevel()
    {
        var dados = CriarSave();
        dados.AdicionarExpPermanenteRaca(TipoRaca.Goblin, 400); // nível 2

        int custo = BestiarioRegras.CalcularCustoOuroRemocaoRuna(dados);
        int nivelAtual = dados.ObterNivelRaca(TipoRaca.Goblin);

        Assert.AreEqual(BestiarioRegras.OuroRemocaoRunaPorNivelJogador * nivelAtual, custo);
    }

    [Test]
    public void Should_NeverHaveNegativeRemovalCost()
    {
        var dados = CriarSave(); // nível 1, XP 0
        int custo = BestiarioRegras.CalcularCustoOuroRemocaoRuna(dados);
        Assert.GreaterOrEqual(custo, 0);
    }

    [Test]
    public void Should_IncreaseRemovalCost_AsPlayerLevelIncreases()
    {
        var dadosBaixo = CriarSave();
        var dadosAlto = CriarSave();
        dadosAlto.AdicionarExpPermanenteRaca(TipoRaca.Goblin, 1100); // nível 3

        int custoNivel1 = BestiarioRegras.CalcularCustoOuroRemocaoRuna(dadosBaixo);
        int custoNivel3 = BestiarioRegras.CalcularCustoOuroRemocaoRuna(dadosAlto);

        Assert.Less(custoNivel1, custoNivel3,
            "O custo de remoção deve aumentar com o nível do jogador");
    }
}
