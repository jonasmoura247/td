#if UNITY_EDITOR
using System.Collections;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>
/// Usa os prefabs de verdade:
/// - a Amazona golpeia de perto e tira vida
/// - a Harpia ataca de longe; o dano sai quando a lança chega, não antes
/// </summary>
public class AtaquesDosMobsTests
{
    [TearDown]
    public void Limpar()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) Object.DestroyImmediate(go);
    }

    private static UnidadeController Mob(string caminho, Vector3 onde)
    {
        var p = AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Sprites/Npc/{caminho}.prefab");
        return Object.Instantiate(p, onde, Quaternion.identity).GetComponent<UnidadeController>();
    }

    private static UnidadeController Alvo(Vector3 onde)
    {
        var go = new GameObject("Alvo", typeof(Rigidbody2D), typeof(CircleCollider2D));
        go.transform.position = onde;
        go.layer = LayerMask.NameToLayer("Jogador");
        go.GetComponent<Rigidbody2D>().bodyType = RigidbodyType2D.Kinematic;
        var u = go.AddComponent<UnidadeController>();
        u.faccao = Faccao.Jogador;
        u.vidaMaxima = 1000;
        return u;
    }

    private static CasteloController Castelo()
    {
        var c = new GameObject("Castelo").AddComponent<CasteloController>();
        c.faccao = Faccao.Jogador;
        c.vidaMaxima = 1000;
        return c;
    }

    private static IEnumerator Ate(System.Func<bool> chegou, float limite)
    {
        for (float t = 0f; t < limite && !chegou(); t += Time.deltaTime) yield return null;
    }

    [UnityTest]
    public IEnumerator Should_AmazonaDealDamage()
    {
        UnidadeController alvo = Alvo(new Vector3(1.2f, 0f)), amazona = Mob("Amazona/MobAmazon", Vector3.zero);
        yield return null;
        amazona.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 2f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
    }

    [UnityTest]
    public IEnumerator Should_HarpiaHitFromAfar_OnlyWhenSpearArrives()
    {
        UnidadeController alvo = Alvo(new Vector3(6f, 0f)), harpia = Mob("Harpia/MobHarpia", Vector3.zero);
        yield return Ate(() => Object.FindFirstObjectByType<LancaProjetil>() != null, 3f);
        Assert.IsNotNull(Object.FindFirstObjectByType<LancaProjetil>(), "a harpia arremessa a lanca");
        Assert.AreEqual(1000, alvo.GetVidaAtual(), "a lanca ainda esta no ar");
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 2f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
        Assert.Greater(Vector2.Distance(harpia.transform.position, alvo.transform.position), 4f, "sem chegar perto");
    }

    [UnityTest]
    public IEnumerator Should_HarpiaStopFarFromCastle_AndHitItWithSpear()
    {
        CasteloController castelo = Castelo();
        UnidadeController harpia = Mob("Harpia/MobHarpia", new Vector3(16f, 0f));
        yield return null; // o castelo só enche a vida no Start
        yield return Ate(() => castelo.GetVidaAtual() < 1000, 5f);
        Assert.Less(castelo.GetVidaAtual(), 1000);
        float parou = harpia.transform.position.x;
        Assert.Greater(parou, 9f, "ataca de fora da muralha");
        yield return new WaitForSeconds(0.5f);
        Assert.AreEqual(parou, harpia.transform.position.x, 0.2f, "fica parada atirando");
    }

    [UnityTest]
    public IEnumerator Should_HarpiaNotHitCastleTwicePerAttack_WhenInsideCastleRange()
    {
        CasteloController castelo = Castelo();
        UnidadeController harpia = Mob("Harpia/MobHarpia", new Vector3(3f, 0f));
        yield return null;
        harpia.chanceCritico = 0f;
        yield return Ate(() => castelo.GetVidaAtual() < 1000, 3f);
        yield return new WaitForSeconds(0.3f);
        Assert.AreEqual(1000 - harpia.GetDanoAtaque(), castelo.GetVidaAtual(), "um arremesso, um dano");
    }
}
#endif
