using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

/// <summary>Toda criatura com placa de status precisa estar ligada, ou fica sem barra de vida.</summary>
public class BarraDeVidaPrefabsTests
{
    [Test]
    public void Should_HaveBarWired_InEveryCreaturePrefab()
    {
        var prefabs = AssetDatabase.FindAssets("t:Prefab", new[] { "Assets" })
            .Select(g => AssetDatabase.LoadAssetAtPath<GameObject>(AssetDatabase.GUIDToAssetPath(g)))
            .Where(p => p != null && p.GetComponent<UnidadeController>() != null && p.GetComponentInChildren<UnidadeUI>(true) != null)
            .ToArray();
        Assert.GreaterOrEqual(prefabs.Length, 20);
        foreach (GameObject p in prefabs)
        {
            var ui = p.GetComponentInChildren<UnidadeUI>(true);
            Assert.AreEqual(p.GetComponent<UnidadeController>(), ui.unidade, p.name);
            Assert.IsNotNull(ui.barraVidaFill, p.name);
            Assert.IsNotNull(ui.barraVidaFill.GetComponentInParent<Canvas>(true), p.name);
        }
    }
}
