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
        Assert.AreEqual(I.Elmo, I.De(d, P, LugarDoItem.Cabeca), "trocar a arma nao mexe na cabeca");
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

    [Test]
    public void Should_NameEveryItemOnce()
    {
        CollectionAssert.AllItemsAreUnique(I.Todos.Select(t => t.id));
        Assert.IsTrue(I.Todos.All(t => t.nome != "" && t.texto != ""));
    }
}
