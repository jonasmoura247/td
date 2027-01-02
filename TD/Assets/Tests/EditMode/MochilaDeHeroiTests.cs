using System.Linq;
using NUnit.Framework;
using I = ItensDeHeroi;

/// <summary>Protege a mochila: um item por lugar, nada se perde e tudo volta quando o contrato acaba.</summary>
public class MochilaDeHeroiTests
{
    private const string P = HeroiIds.Pirata;
    private static DadosSlotSave Com(params string[] ids) => new DadosSlotSave { itensDeHeroi = ids.Select(i => new ItemGuardado { id = i }).ToList() };

    [Test]
    public void Should_SwapWeapon_AndKeepOldInBag()
    {
        DadosSlotSave d = Com(I.Espada, I.Machado, I.Elmo);
        Assert.IsTrue(I.Equipar(d, I.Espada, P));
        Assert.IsTrue(I.Equipar(d, I.Elmo, P));
        Assert.IsTrue(I.Equipar(d, I.Machado, P));
        Assert.AreEqual(I.Machado, I.De(d, P, LugarDoItem.Arma));
        Assert.AreEqual(I.Elmo, I.De(d, P, LugarDoItem.Elmo), "trocar a arma nao mexe na cabeca");
        Assert.AreEqual("", d.itensDeHeroi.Single(i => i.id == I.Espada).heroi);
        Assert.AreEqual(3, d.itensDeHeroi.Count);
    }

    [Test]
    public void Should_NotEquip_WhatIsNotInBag()
    {
        DadosSlotSave d = Com(I.Espada);
        Assert.IsFalse(I.Equipar(d, I.Machado, P));
        Assert.IsTrue(I.Equipar(d, I.Espada, P));
        Assert.IsFalse(I.Equipar(d, I.Espada, "outro"), "ja esta com um heroi");
    }

    [Test]
    public void Should_ReturnEverything_WhenHeroLeaves()
    {
        DadosSlotSave d = Com(I.Espada, I.Elmo);
        I.Equipar(d, I.Espada, P);
        I.Equipar(d, I.Elmo, P);
        I.Guardar(d, P);
        Assert.IsTrue(d.itensDeHeroi.All(i => i.heroi == ""));
        Assert.IsNull(I.De(d, P, LugarDoItem.Arma));
    }

    [Test]
    public void Should_LoadOldSave_AndDropUnknownItems()
    {
        var d = UnityEngine.JsonUtility.FromJson<DadosSlotSave>("{\"ocupado\":true}");
        d.itensDeHeroi = null;
        d.NormalizarEstadoEventos();
        Assert.IsEmpty(d.itensDeHeroi);
        d.itensDeHeroi.Add(new ItemGuardado { id = "nao_existe" });
        d.NormalizarEstadoEventos();
        Assert.IsEmpty(d.itensDeHeroi);
    }

    private static string[] Status(params string[] set) =>
        StatusDoMercenario.De(UnityEditor.AssetDatabase.LoadAssetAtPath<UnityEngine.GameObject>("Assets/Prefabs/Herois/HeroiPirata.prefab").GetComponent<UnidadeController>(), P, set).Select(s => s.nome + " " + s.texto).ToArray();

    [Test]
    public void Should_ShowStatus_BeforeAndAfterItems()
    {
        CollectionAssert.AreEqual(new[] { "Dano 20", "Contra feras 20", "Alvos por golpe 1", "Alcance 1,8", "Velocidade 8", "Vida 150", "Armadura 0%", "Bloqueio 0%", "Desvio 0%", "Dano inimigo 0%" }, Status());
        CollectionAssert.IsSubsetOf(new[] { "Dano 22", "Contra feras 32" }, Status(null, I.Machado), "10% da maestria que sobra e 50% em feras");
        CollectionAssert.AreEqual(new[] { "Dano 25", "Contra feras 25", "Alvos por golpe 2", "Alcance 1,8", "Velocidade 10", "Vida 172", "Armadura 0%", "Bloqueio 16,5%", "Desvio 0%", "Dano inimigo 0%" },
            Status("tricornio_capitao", "casaco_capitao", "calca_listrada", "bota_conves", I.Espada, "broquel_capitao"));
        CollectionAssert.IsSubsetOf(new[] { "Vida 188", "Armadura 40%" }, Status(I.Elmo, "peitoral_ferro", "calca_malha", "greva_ferro"));
        CollectionAssert.Contains(Status(I.Mascara), "Dano inimigo -15%");
        CollectionAssert.IsSubsetOf(new[] { "Alcance 12", "Desvio 10%" }, Status(null, null, "calca_areia", null, I.Pistola));
    }

    [Test]
    public void Should_NameEveryItemOnce()
    {
        CollectionAssert.AllItemsAreUnique(I.Todos.Select(t => t.id));
        Assert.IsTrue(I.Todos.All(t => t.nome != "" && t.Texto != ""), "todo item faz alguma coisa");
    }

    [Test]
    public void Should_RefuseMageHat_OnPirate()
    {
        DadosSlotSave d = Com(I.Chapeu, I.Elmo);
        I.Equipar(d, I.Elmo, P);
        Assert.IsFalse(I.Equipar(d, I.Chapeu, P));
        Assert.AreEqual(I.Elmo, I.De(d, P, LugarDoItem.Elmo), "recusar nao tira o que ele usa");
        Assert.AreEqual("", d.itensDeHeroi.Single(i => i.id == I.Chapeu).heroi);
        Assert.AreEqual("Só para quem veste tecido e tem Magia 3.", I.Exigencia(I.Do(I.Chapeu)));
        Assert.AreEqual("Precisa de Espada 5.", I.Exigencia(I.Do(I.Espada)));
    }

    [Test]
    public void Should_KeepMercenariesBalanced()
    {
        foreach (FichaDoMercenario f in I.Fichas.Values)
        {
            Assert.AreEqual(I.SomaDasMaestrias, f.maestrias.Values.Sum());
            Assert.AreEqual(System.Enum.GetValues(typeof(Maestria)).Length, f.maestrias.Count);
            Assert.IsTrue(f.maestrias.Values.All(v => v is >= 0 and <= 10));
        }
        Assert.AreEqual((8, 6, 0), (I.Fichas[P].maestrias[Maestria.Espada], I.Fichas[P].maestrias[Maestria.ArmaDeFogo], I.Fichas[P].maestrias[Maestria.Magia]));
    }

    [Test]
    public void Should_DropTwoFullSets_InEachWorld([Values("natural", "gelo", "magma", "deserto", "sombria")] string mundo)
    {
        string[] chefes = ComposicaoDaOnda.Chefes[mundo];
        ItemDeHeroi[] daqui = I.Todos.Where(t => chefes.Contains(t.chefe)).ToArray();
        CollectionAssert.IsSubsetOf(chefes, daqui.Select(t => t.chefe), "todo chefe tem uma peca");
        foreach (LugarDoItem l in System.Enum.GetValues(typeof(LugarDoItem)))
        {
            Assert.GreaterOrEqual(daqui.Count(t => t.lugar == l), 2, l.ToString());
            Assert.AreEqual(mundo is "natural" or "sombria" ? 2 : mundo == "gelo" && (l is LugarDoItem.Arma or LugarDoItem.Escudo) ? 0 : 1, daqui.Count(t => t.lugar == l && I.PodeUsar(P, t.id) && t.id != I.Mascara), l + ": no Gelo, no Magma e no Deserto, um dos sets e de tecido; o arco e a aljava pedem mais Arco do que ele tem");
        }
    }

    [Test]
    public void Should_DropEveryItem_FromSomeChief() =>
        CollectionAssert.IsSubsetOf(I.Todos.Select(t => t.chefe).Distinct(), ComposicaoDaOnda.Chefes.Values.SelectMany(c => c), "sem chefe, o item nunca cairia");

    [Test]
    public void Should_RefuseMagicAndCloth_OnPirate()
    {
        foreach (string id in new[] { "capuz_cultista", "saiote_real", "cetro_sol", "livro_mortos", "manto_nevasca", "cajado_inverno", I.Arco, "aljava_gelo" }) Assert.IsFalse(I.PodeUsar(P, id), id);
        foreach (string id in new[] { I.Pistola, "espadao_lich", "escudo_gargula", "martelo_vulcao", "capuz_lobo", "casaco_pele", "calca_foca", "bota_neve" }) Assert.IsTrue(I.PodeUsar(P, id), id + ": maestria justa basta");
    }

    [Test]
    public void Should_NotHoldShield_WithTwoHandedWeapon([Values(I.Pistola, I.Espadao)] string arma)
    {
        DadosSlotSave d = Com(arma, "escudo_ferro", I.Elmo, I.Espada);
        I.Equipar(d, I.Elmo, P);
        I.Equipar(d, "escudo_ferro", P);
        Assert.IsTrue(I.Equipar(d, arma, P));
        Assert.AreEqual((arma, (string)null, I.Elmo), (I.De(d, P, LugarDoItem.Arma), I.De(d, P, LugarDoItem.Escudo), I.De(d, P, LugarDoItem.Elmo)), "so o escudo volta");
        Assert.IsTrue(I.Equipar(d, "escudo_ferro", P));
        Assert.AreEqual(((string)null, "escudo_ferro"), (I.De(d, P, LugarDoItem.Arma), I.De(d, P, LugarDoItem.Escudo)), "o escudo tira a arma");
        Assert.IsTrue(I.Equipar(d, I.Espada, P));
        Assert.AreEqual("escudo_ferro", I.De(d, P, LugarDoItem.Escudo), "espada de uma mao fica com o escudo");
        Assert.AreEqual(4, d.itensDeHeroi.Count, "nada se perde");
    }

    [Test]
    public void Should_NeedTwoHands_ForEveryGun_Greatsword_AndBow()
    {
        Assert.IsTrue(I.Todos.Where(t => t.lugar == LugarDoItem.Arma && (t.pede?.qual is Maestria.ArmaDeFogo or Maestria.Arco)).All(t => t.duasMaos));
        CollectionAssert.AreEquivalent(new[] { I.Pistola, I.Espadao, I.Arco }, I.Todos.Where(t => t.duasMaos).Select(t => t.id));
        StringAssert.Contains("Usa as duas mãos.", I.Do(I.Espadao).Texto);
    }

    [Test]
    public void Should_PairBow_OnlyWithQuiver()
    {
        string[] So(string arma, string escudo) => new[] { null, null, null, null, arma, escudo };
        CollectionAssert.AreEqual(So(I.Arco, "aljava_gelo"), I.Com(So(I.Arco, null), "aljava_gelo"));
        CollectionAssert.AreEqual(So(I.Arco, "aljava_gelo"), I.Com(So(null, "aljava_gelo"), I.Arco));
        CollectionAssert.AreEqual(So(I.Arco, null), I.Com(So(null, "escudo_ferro"), I.Arco), "o arco tira o escudo");
        CollectionAssert.AreEqual(So(null, "escudo_ferro"), I.Com(So(I.Arco, null), "escudo_ferro"), "o escudo tira o arco");
        CollectionAssert.AreEqual(So(I.Pistola, null), I.Com(So(null, "aljava_gelo"), I.Pistola), "a pistola nao usa aljava");
    }

    [Test]
    public void Should_AddPowers_WhenMixingSets()
    {
        BonusDoSet b = I.Somar(P, new[] { "elmo_abobora", "bota_lava", "calca_areia", I.Pistola }.Select(I.Do));
        Assert.AreEqual((.15f, true, 12f, .1f), (b.poderes.assustar, b.poderes.brasas, b.poderes.alcance, b.desvio));
        Assert.IsFalse(b.poderes.semFogo || b.poderes.semVeneno || b.poderes.emFila);
    }
}
