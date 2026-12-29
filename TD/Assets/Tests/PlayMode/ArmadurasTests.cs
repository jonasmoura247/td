using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Protege a armadura de cada raça e monstro e o dano por tipo.</summary>
public class ArmadurasTests
{
    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private static UnidadeController Criar(string prefab)
    {
        LogAssert.ignoreFailingMessages = true;
        var go = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/" + prefab + ".prefab"));
        foreach (var ia in go.GetComponents<SistemaIAUnidade>()) ia.enabled = false;
        return go.GetComponent<UnidadeController>();
    }

    private static int Perda(UnidadeController u, TipoDanoCombate tipo)
    {
        int antes = u.GetVidaAtual();
        ServicoAplicacaoDano.Aplicar(u, Vector3.zero, 10, PedidoDanoFlutuante.Criar(10, tipo), false, golpe: false); // sem o escudo do esqueleto
        return antes - u.GetVidaAtual();
    }

    [UnityTest]
    public IEnumerator Should_ReduceOrIncreaseDamage_ByArmor(
        [Values("Prefabs/Characters/Goblins/GoblinLanceiro:10,15,5,10", "Prefabs/Characters/Humanos/HumanoGuerreiro:5,10,10,15", "Prefabs/Characters/Elfos/ElfoMago:15,10,10,5",
                "Prefabs/Characters/Anoes/AnaoGuerreiro:10,5,15,10", "Prefabs/Characters/Anoes/AnaoMago:10,5,15,10", "Sprites/Npc/GolemDePedra/MobGolemPedra:6,5,10,15", "Sprites/Npc/Esqueleto/MobEsqueleto:15,10,0,10")] string caso)
    {
        string[] c = caso.Split(':');
        int[] esperado = c[1].Split(',').Select(int.Parse).ToArray();
        UnidadeController u = Criar(c[0]);
        yield return null;
        Assert.AreEqual(esperado[0], Perda(u, TipoDanoCombate.Fisico), "fisico");
        Assert.AreEqual(esperado[1], Perda(u, TipoDanoCombate.Fogo), "fogo");
        Assert.AreEqual(esperado[2], Perda(u, TipoDanoCombate.Veneno), "veneno");
        Assert.AreEqual(esperado[3], Perda(u, TipoDanoCombate.Magico), "magia");
    }

    [UnityTest]
    public IEnumerator Should_KeepBurning_WhenRenewedFasterThanTheTick()
    {
        UnidadeController u = Criar("Sprites/Npc/Orc/MobOrc");
        yield return null;
        var fogo = AssetDatabase.LoadAssetAtPath<DefinicaoDanoPorTempoSO>("Assets/Data/Combate/DefinicaoQueimaduraGoblin.asset");
        var efeitos = u.gameObject.AddComponent<ControladorEfeitosStatusUnidade>();
        int antes = u.GetVidaAtual();
        Time.timeScale = 10f;
        for (float fim = Time.time + 2.5f; Time.time < fim;) { efeitos.AplicarOuRenovar(fogo); yield return null; }
        Assert.GreaterOrEqual(antes - u.GetVidaAtual(), fogo.danoPorTick * 2);
        yield return new WaitForSeconds(fogo.quantidadeTicks * fogo.intervaloSegundos + 1f);
        int parou = u.GetVidaAtual();
        yield return new WaitForSeconds(2f);
        Assert.AreEqual(parou, u.GetVidaAtual(), "apaga no fim");
    }

    [UnityTest]
    public IEnumerator Should_GetStronger_ByWave()
    {
        UnidadeController u = Criar("Sprites/Npc/Orc/MobOrc");
        u.ForcaDaOnda = 1.5f;
        yield return null;
        Assert.AreEqual(300, u.GetVidaAtual());
        Assert.AreEqual(27, u.GetDanoAtaque());
    }
}
