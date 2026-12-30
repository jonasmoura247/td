using System.Collections.Generic;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

/// <summary>Nenhuma tropa do jogador sai correndo quando recebe uma rota.</summary>
public class VelocidadeDasTropasTests
{
    private static IEnumerable<string> Tropas() => AssetDatabase.FindAssets("t:Prefab", new[] { "Assets/Prefabs/Characters", "Assets/Sprites/Racas", "Assets/Prefabs/Herois" })
        .Select(AssetDatabase.GUIDToAssetPath).Where(p => AssetDatabase.LoadAssetAtPath<GameObject>(p).TryGetComponent(out MovimentoUnidade _));

    [Test]
    public void Should_WalkAtNormalPace([ValueSource(nameof(Tropas))] string caminho) =>
        Assert.That(AssetDatabase.LoadAssetAtPath<GameObject>(caminho).GetComponent<MovimentoUnidade>().velocidade, Is.InRange(4f, 8f));
}
