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
        CollectionAssert.AreEqual(new[] { "Dano 20", "Contra feras 20", "Alvos por golpe 1", "Velocidade 8", "Vida 150", "Armadura 0%", "Bloqueio 0%", "Dano inimigo 0%" }, Status());
        CollectionAssert.IsSubsetOf(new[] { "Dano 22", "Contra feras 32" }, Status(null, I.Machado), "10% da maestria que sobra e 50% em feras");
        CollectionAssert.AreEqual(new[] { "Dano 25", "Contra feras 25", "Alvos por golpe 2", "Velocidade 10", "Vida 172", "Armadura 0%", "Bloqueio 16,5%", "Dano inimigo 0%" },
            Status("tricornio_capitao", "casaco_capitao", "calca_listrada", "bota_conves", I.Espada, "broquel_capitao"));
        CollectionAssert.IsSubsetOf(new[] { "Vida 188", "Armadura 40%" }, Status(I.Elmo, "peitoral_ferro", "calca_malha", "greva_ferro"));
        CollectionAssert.Contains(Status(I.Mascara), "Dano inimigo -15%");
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
    public void Should_DropFullSets_FromNaturalChiefs()
    {
        string[] chefes = ComposicaoDaOnda.Chefes["natural"];
        CollectionAssert.IsSubsetOf(chefes, I.Todos.Select(t => t.chefe), "todo chefe tem uma peca");
        CollectionAssert.IsSubsetOf(I.Todos.Select(t => t.chefe).Distinct(), chefes, "todo item cai de algum chefe");
        foreach (LugarDoItem l in System.Enum.GetValues(typeof(LugarDoItem))) Assert.GreaterOrEqual(I.Todos.Count(t => t.lugar == l && I.PodeUsar(P, t.id)), 2, l + ": Capitao e Ferro");
    }
}
