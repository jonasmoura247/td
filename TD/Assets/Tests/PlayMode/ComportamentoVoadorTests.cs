#if UNITY_EDITOR
using System.Collections;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>A Harpia nasce longe do castelo: tem de voar reto ate ele, sem seguir a estrada.</summary>
public class ComportamentoVoadorTests
{
    private GameObject _castelo, _harpia, _rota;

    [TearDown]
    public void Limpar()
    {
        Object.Destroy(_castelo);
        Object.Destroy(_harpia);
        Object.Destroy(_rota);
    }

    [UnityTest]
    public IEnumerator Should_FlyStraightToCastle_WhenSpawnedFarAway()
    {
        _castelo = new GameObject("Castelo", typeof(CasteloController));
        _rota = new GameObject("Rota");
        new GameObject("P0").transform.SetParent(_rota.transform);
        _rota.transform.GetChild(0).position = new Vector3(30f, 30f);
        _harpia = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Npc/Harpia/MobHarpia.prefab"), new Vector3(30f, 0f), Quaternion.identity);
        _harpia.GetComponent<MovimentoUnidade>().DefinirRota(_rota.transform);

        for (float t = 0f; t < 1.5f; t += Time.deltaTime) yield return null;

        Assert.Less(_harpia.transform.position.x, 22f, "voou na direcao do castelo");
        Assert.AreEqual(0f, _harpia.transform.position.y, 1f, "em linha reta, sem seguir a rota");
    }
}
#endif
