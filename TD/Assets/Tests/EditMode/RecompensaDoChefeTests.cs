using System.Collections.Generic;
using System.Linq;
using NUnit.Framework;
using UnityEngine;

/// <summary>O que cai dos chefes: 60% de runa na primeira vitória, 25% depois; relíquia com 10%, mais 5% a cada vez que não cai.</summary>
public class RecompensaDoChefeTests
{
    private static readonly string[] Runas = { "eco", "critico", "veneno" };
    private DadosSlotSave _d;

    [SetUp]
    public void Preparar() => _d = new DadosSlotSave(0, TipoRaca.Humano, GeneroChefe.Masculino);

    private (string runa, string reliquia) Vencer(float sorteRuna, float sorteReliquia = .999f, string chefe = "ogro", string reliquia = null, float qual = 0f) =>
        RecompensaDoChefe.Vencer(_d, chefe, Runas, reliquia, sorteRuna, qual, sorteReliquia);

    [Test]
    public void Should_DropRune60PercentFirst_Then25()
    {
        Assert.AreEqual("eco", Vencer(.59f).runa);
        Assert.IsNull(Vencer(.26f).runa, "da segunda em diante é 25%");
        Assert.AreEqual("eco", Vencer(.24f).runa);
        Assert.IsNull(Vencer(.61f, chefe: "yeti").runa, "a primeira não é garantida");
        Assert.AreEqual("eco", Vencer(.59f, chefe: "ent").runa, "cada chefe tem a sua primeira vez");
        Assert.AreEqual(3, _d.bestiario.runasGuardadas.Count, "a mesma runa pode repetir");
    }

    [Test]
    public void Should_PickAnyRune()
    {
        CollectionAssert.AreEqual(Runas, new[] { 0f, .5f, 1f }.Select((q, i) => Vencer(0f, qual: q, chefe: "c" + i).runa));
    }

    [Test]
    public void Should_RaiseRelicChance_UntilItDrops_AndNeverGiveTwice()
    {
        Assert.IsNull(Vencer(1f, .12f, reliquia: "coroa").reliquia, "começa em 10%");
        Assert.AreEqual("coroa", Vencer(1f, .12f, reliquia: "coroa").reliquia, "na segunda é 15%");
        Assert.IsNull(Vencer(1f, 0f, reliquia: "coroa").reliquia);
        Assert.AreEqual(1, _d.reliquiasPossuidas.Count(r => r == "coroa"));
        Assert.AreEqual(1f, RecompensaDoChefe.ChanceDaReliquia(100));
    }

    [Test]
    public void Should_TurnOldUnlockedRunes_IntoStoredOnes()
    {
        _d.bestiario.runasLiberadas = new List<string> { "eco", "veneno" };
        _d.bestiario.runasEquipadas.Add(new BestiarioRunaEquipada { runaId = "eco", criaturaId = "lobo" });
        _d.NormalizarBestiario();
        _d.NormalizarBestiario();
        CollectionAssert.AreEqual(new[] { "veneno" }, _d.bestiario.runasGuardadas, "a que estava em uso continua no lugar, e nada dobra");
        CollectionAssert.AreEqual(new[] { "eco" }, BestiarioRegras.RunasNaCriatura(_d.bestiario, "lobo"));
    }

    [Test]
    public void Should_KeepChiefRelics_OutOfTents()
    {
        var db = ScriptableObject.CreateInstance<ReliquiaDatabase>();
        db.entradas = new[] { ("da_tenda", ""), ("do_ogro", "mob_ogre") }.Select(p =>
        {
            var r = ScriptableObject.CreateInstance<ReliquiaDef>();
            (r.idReliquia, r.chefe) = p;
            return r;
        }).ToArray();
        for (int s = 0; s < 20; s++) CollectionAssert.AreEqual(new[] { "da_tenda" }, new GeradorReliquiasTenda().GerarOpcoes(db, null, new RNGDeterministico(s)));
    }

    [Test]
    public void Should_PayMoreGold_ForLaterPhases()
    {
        Assert.AreEqual(120, ProgressaoFases.OuroDaVitoria("natural_1"));
        Assert.AreEqual(300, ProgressaoFases.OuroDaVitoria("gelo_10"));
        Assert.AreEqual(100, ProgressaoFases.OuroDaVitoria(null));
    }

    private static ReliquiaDatabase Reliquias => UnityEditor.AssetDatabase.LoadAssetAtPath<ReliquiaDatabase>("Assets/Prefabs/Reliquias/ReliquiaDatabase.asset");

    [Test]
    public void Should_HaveEveryRelicReady_OnePerChief()
    {
        ReliquiaDef[] todas = Reliquias.entradas;
        Assert.AreEqual(72, todas.Length);
        CollectionAssert.AllItemsAreUnique(todas.Select(r => r.idReliquia));
        foreach (ReliquiaDef r in todas)
        {
            Assert.IsNotNull(r.icone, r.idReliquia);
            Assert.IsNotNull(r.iconeApagado, r.idReliquia);
            Assert.IsNotEmpty(r.nomeExibicao, r.idReliquia);
            Assert.IsNotEmpty(r.descricao, r.idReliquia);
        }
        ReliquiaDef[] deChefe = todas.Where(r => r.chefe != "").ToArray();
        Assert.AreEqual(60, deChefe.Length);
        CollectionAssert.AllItemsAreUnique(deChefe.Select(r => r.chefe));
        BestiarioDatabase b = BestiarioCatalogoUtil.CarregarOuNull(null);
        foreach (ReliquiaDef r in deChefe) Assert.IsNotNull(b.ObterCriatura(r.chefe), r.chefe);
        foreach (string mundo in new[] { "Natural", "Gelo", "Magma", "Deserto", "Sombria" })
            CollectionAssert.AreEquivalent(ComposicaoDaOnda.Chefes[mundo.ToLowerInvariant()], deChefe.Where(r => r.mundo == mundo).Select(r => MenuLobby.DesenhoDoBicho(r.chefe)), "cada chefe tem a sua");
        Assert.AreEqual(18, b.runas.Length);
        foreach (BestiarioRunaDef r in b.runas) Assert.IsNotNull(r.icone, r.id);
    }

    [Test]
    public void Should_NotSellContract_UntilHeroesExist()
    {
        for (int s = 0; s < 200; s++)
            foreach (string id in new GeradorReliquiasTenda().GerarOpcoes(Reliquias, null, new RNGDeterministico(s)))
            {
                ReliquiaDef r = Reliquias.ObterPorId(id);
                Assert.AreEqual("", r.chefe);
                Assert.AreNotEqual("reliquia_contrato", id);
            }
    }

    [Test]
    public void Should_HaveEveryRealRune_DoSomething()
    {
        BestiarioDatabase db = BestiarioCatalogoUtil.CarregarOuNull(null);
        Assert.IsNotNull(db.venenoDaRuna);
        foreach (BestiarioRunaDef r in db.runas)
        {
            Assert.AreNotEqual(TipoEfeitoRuna.Nenhum, r.tipoEfeito, r.id);
            Assert.Greater(r.parametroChance, 0f, r.id);
        }
    }

    [Test]
    public void Should_DropOnlyThisChiefsItems_AndNeverTwice()
    {
        Assert.IsEmpty(RecompensaDoChefe.SoltarItens(_d, "ReiRato", () => .2f), "20% de chance");
        Assert.AreEqual("bota_conves", RecompensaDoChefe.SoltarItens(_d, "ReiRato", () => .19f)[0].id);
        Assert.IsEmpty(RecompensaDoChefe.SoltarItens(_d, "ReiRato", () => 0f), "ja tem");
        Assert.IsEmpty(RecompensaDoChefe.SoltarItens(_d, "ChefeDosGoblins", () => 0f), "chefe de raca nao tem peca");
        Assert.AreEqual(2, RecompensaDoChefe.SoltarItens(_d, "Ent", () => 0f).Count);
        Assert.AreEqual("aljava_gelo", RecompensaDoChefe.SoltarItens(_d, "Yeti", () => .19f)[0].id);
        Assert.AreEqual(4, _d.itensDeHeroi.Count);
    }
}
