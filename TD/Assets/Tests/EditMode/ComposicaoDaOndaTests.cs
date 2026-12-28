using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Protege quem vem em cada onda e o cadastro do Mapa_1.</summary>
public class ComposicaoDaOndaTests
{
    [Test]
    public void Should_MixRaceAndMonsters_HalfAndHalf([Values(5, 7, 10, 30)] int quantidade)
    {
        var fila = ComposicaoDaOnda.Sortear(4, quantidade, 3, 11, false);
        Assert.AreEqual(quantidade, fila.Count);
        Assert.AreEqual((quantidade + 1) / 2, fila.Count(i => i >= 0), "tropa da raca");
    }

    [Test]
    public void Should_FitFourTypesOnHud([NUnit.Framework.Range(1, 8)] int onda, [Values] bool chefe)
    {
        for (int i = 0; i < 50; i++)
            Assert.LessOrEqual(ComposicaoDaOnda.Sortear(onda, 30, 3, 11, chefe).Distinct().Count() + (chefe ? 1 : 0), 4);
    }

    [Test]
    public void Should_BringStrongerMonsters_EachWave()
    {
        Assert.AreEqual((0, 3), ComposicaoDaOnda.Janela(1, 11));
        Assert.AreEqual((7, 10), ComposicaoDaOnda.Janela(8, 11));
        for (int onda = 2; onda <= 8; onda++)
        {
            Assert.GreaterOrEqual(ComposicaoDaOnda.Janela(onda, 11).primeiro, ComposicaoDaOnda.Janela(onda - 1, 11).primeiro);
            Assert.Greater(ComposicaoDaOnda.Forca(onda), ComposicaoDaOnda.Forca(onda - 1));
        }
        Assert.AreEqual(1f, ComposicaoDaOnda.Forca(1));
    }

    [Test]
    public void Should_StillFillWave_WhenRaceOrMonstersAreMissing()
    {
        Assert.AreEqual(7, ComposicaoDaOnda.Sortear(2, 7, 0, 11, false).Count(i => i < 0));
        Assert.AreEqual(7, ComposicaoDaOnda.Sortear(2, 7, 1, 0, false).Count(i => i == 0));
        Assert.IsEmpty(ComposicaoDaOnda.Sortear(2, 7, 0, 0, false));
    }

    [Test]
    public void Should_HaveEnemies_ForEveryRace_InMapa1()
    {
        var ondas = EditorSceneManager.OpenScene("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity").GetRootGameObjects().SelectMany(r => r.GetComponentsInChildren<WaveManager>(true)).First();
        var so = new SerializedObject(ondas);
        Assert.AreEqual(0, so.FindProperty("configuracoesWaves").arraySize, "vale a tabela 5, 7, 10, 15, 15, 20, 25, 30");
        Assert.AreEqual(11, Prefabs(so.FindProperty("monstros")).Length);
        Assert.AreEqual(3, Prefabs(so.FindProperty("chefesMonstros")).Length);
        SerializedProperty racas = so.FindProperty("configuracoesRacas");
        Assert.AreEqual(4, racas.arraySize);
        for (int i = 0; i < 4; i++)
        {
            SerializedProperty r = racas.GetArrayElementAtIndex(i);
            var raca = (TipoRaca)r.FindPropertyRelative("raca").enumValueIndex;
            GameObject[] homens = Prefabs(r.FindPropertyRelative("prefabs")), mulheres = Prefabs(r.FindPropertyRelative("prefabsFemininos"));
            Assert.IsNotEmpty(homens, raca.ToString());
            Assert.AreEqual(homens.Length, mulheres.Length, raca + " masculino e feminino");
            foreach (GameObject p in homens.Concat(mulheres)) Assert.AreEqual(raca, TabelaDeArmaduras.RacaDe(p.GetComponent<UnidadeController>()), p.name);
            var chefe = (GameObject)r.FindPropertyRelative("bossPrefab").objectReferenceValue;
            if (chefe != null) Assert.AreEqual(raca, TabelaDeArmaduras.RacaDe(chefe.GetComponent<UnidadeController>()), "chefe da propria raca");
        }
    }

    private static GameObject[] Prefabs(SerializedProperty lista) =>
        Enumerable.Range(0, lista.arraySize).Select(i => (GameObject)lista.GetArrayElementAtIndex(i).objectReferenceValue).Where(p => p != null && PrefabUtility.IsPartOfPrefabAsset(p)).ToArray();
}
