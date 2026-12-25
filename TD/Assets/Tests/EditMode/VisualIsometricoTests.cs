using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

/// <summary>Protege as contas do visual isométrico e a importação da folha do Orc.</summary>
public class VisualIsometricoTests
{
    [TestCase(2, -1, 0)] [TestCase(1, 0, 1)] [TestCase(2, 1, 2)] [TestCase(0, 1, 3)]
    [TestCase(-2, 1, 4)] [TestCase(-1, 0, 5)] [TestCase(-2, -1, 6)] [TestCase(0, -1, 7)]
    public void Should_PickDirection_FromScreenVector(float x, float y, int esperada)
    {
        for (int atual = 0; atual < DirecaoIsometrica.Total; atual++)
            Assert.AreEqual(esperada, DirecaoIsometrica.De(new Vector2(x, y), atual));
    }

    [Test]
    public void Should_KeepDirection_WhenStopped() => Assert.AreEqual(5, DirecaoIsometrica.De(Vector2.zero, 5));

    [Test]
    public void Should_NotFlicker_BetweenNeighbours()
    {
        // 25 graus: passou da metade da fatia (22,5), mas ainda dentro da folga.
        float a = 25f * Mathf.Deg2Rad;
        var v = new Vector2(Mathf.Sin(a) + Mathf.Cos(a), (Mathf.Sin(a) - Mathf.Cos(a)) / 2f);
        Assert.AreEqual(0, DirecaoIsometrica.De(v, 0));
        Assert.AreEqual(1, DirecaoIsometrica.De(v, 1));
    }

    [Test]
    public void Should_DrawLowerObjects_InFront()
        => Assert.Greater(OrdemPorProfundidade.Calcular(-3f), OrdemPorProfundidade.Calcular(-2.9f));

    [Test]
    public void Should_LoopWalk_And_HoldLastFrame_OfAttackAndDeath()
    {
        DadosAnimacaoCriatura d = Orc();
        Assert.AreEqual(d.Indice(AcaoCriatura.Andar, 2, 0f), d.Indice(AcaoCriatura.Andar, 2, d.Obter(AcaoCriatura.Andar).Duracao + 0.001f));
        Assert.AreEqual(2 * 32 + 23, d.Indice(AcaoCriatura.Atacar, 2, 99f));
        Assert.AreEqual(7 * 32 + 31, d.Indice(AcaoCriatura.Morrer, 7, 99f));
    }

    [Test]
    public void Should_ImportAllOrcFrames_WithFootPivot()
    {
        DadosAnimacaoCriatura d = Orc();
        Assert.AreEqual(256, d.quadros.Length);
        Assert.IsTrue(d.quadros.All(q => q != null));
        Assert.AreEqual(256, d.quadros.Distinct().Count());
        foreach (Sprite q in d.quadros.Where((_, i) => i % 32 < 14)) // parado e andar
        {
            Assert.AreEqual(32f, q.pixelsPerUnit);
            Assert.That(q.pivot.y, Is.InRange(0f, 20f), q.name + ": pivo perto do pe");
            Assert.That(q.pivot.x, Is.InRange(0f, q.rect.width), q.name);
        }
        Assert.That(d.quadroDoGolpe, Is.InRange(1, d.Obter(AcaoCriatura.Atacar).quantidade - 1));
    }

    private static DadosAnimacaoCriatura Orc()
        => AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>("Assets/Sprites/Isometrico/OrcIsometrico.asset");
}
