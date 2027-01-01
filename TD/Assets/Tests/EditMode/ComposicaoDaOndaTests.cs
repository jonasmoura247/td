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
    public void Should_StartSlow_AndGetFasterAndStronger_AsGameAdvances()
    {
        foreach (float v in new[] { 3f, 5f, 8f, 11f, 14f })
        {
            float comeco = ComposicaoDaOnda.Passo(v, "natural_1", 1);
            Assert.Less(comeco, v, "ninguem fica mais rapido no comeco");
            Assert.LessOrEqual(comeco, 6.6f);
            Assert.AreEqual(comeco, ComposicaoDaOnda.Passo(v, null, 0), 1e-4f, "sem fase vale a primeira");
            float antes = 0f;
            foreach (var (fase, onda) in new[] { ("natural_1", 1), ("natural_1", 8), ("natural_5", 8), ("natural_10", 8), ("sombria_10", 8) })
            {
                float agora = ComposicaoDaOnda.Passo(v, fase, onda);
                Assert.Greater(agora, antes);
                antes = agora;
            }
        }
        Assert.Less(ComposicaoDaOnda.Passo(3f, "natural_1", 1), ComposicaoDaOnda.Passo(14f, "natural_1", 1), "o rapido continua mais rapido");
        Assert.AreEqual(1f, ComposicaoDaOnda.ForcaDaFase("natural_1"));
        Assert.AreEqual(1f, ComposicaoDaOnda.ForcaDaFase(null));
        Assert.Greater(ComposicaoDaOnda.ForcaDaFase("natural_10"), ComposicaoDaOnda.ForcaDaFase("natural_2"));
        Assert.Greater(ComposicaoDaOnda.ForcaDaFase("gelo_1"), 1f);
    }

    [Test]
    public void Should_KnowWorld_FromPhase()
    {
        Assert.AreEqual("Lobo", ComposicaoDaOnda.DaFase("gelo_10").monstros[0]);
        CollectionAssert.AreEqual(ComposicaoDaOnda.DaFase("natural_1").monstros, ComposicaoDaOnda.DaFase(null).monstros, "sem fase vale a primeira");
        CollectionAssert.AreEqual(MenuMapa.Ids, ComposicaoDaOnda.Mundos.Keys);
        Assert.AreEqual((0, 2), ComposicaoDaOnda.Janela(1, 4), "a mais forte do mundo nao vem na primeira onda");
        Assert.AreEqual((1, 3), ComposicaoDaOnda.Janela(8, 4));
        Assert.AreEqual((0, 0), ComposicaoDaOnda.Janela(5, 1));
    }

    [Test]
    public void Should_BringThreeBosses_AndOneNewBoss_EachPhase([Values("natural", "gelo", "magma", "deserto")] string mundo)
    {
        string[] doze = ComposicaoDaOnda.Chefes[mundo];
        Assert.AreEqual(12, doze.Distinct().Count());
        Assert.AreEqual(ComposicaoDaOnda.Mundos[mundo].chefe, doze[^1]);
        for (int fase = 1; fase <= 10; fase++)
            CollectionAssert.AreEqual(new[] { doze[fase - 1], doze[fase], doze[fase + 1] }, ComposicaoDaOnda.DaFase(mundo + "_" + fase).chefes);
        CollectionAssert.AreEquivalent(ComposicaoDaOnda.Mundos[mundo].monstros, ComposicaoDaOnda.DaFase(mundo + "_10").monstros);
    }

    private static string[] SemOsDoze => MenuMapa.Ids.Except(ComposicaoDaOnda.Chefes.Keys).ToArray();

    [Test]
    public void Should_BringExactlyOneNewCreature_EachPhase([ValueSource(nameof(SemOsDoze))] string mundo)
    {
        (string[] todos, string subchefe, string chefe) = ComposicaoDaOnda.Mundos[mundo];
        var vistas = ComposicaoDaOnda.DaFase(mundo + "_1").monstros.ToList();
        Assert.AreEqual(3, vistas.Count);
        for (int fase = 1; fase <= 10; fase++)
        {
            (string[] monstros, string[] chefes) = ComposicaoDaOnda.DaFase(mundo + "_" + fase);
            string[] novas = monstros.Concat(chefes).Except(vistas).Distinct().ToArray();
            if (fase > 1) Assert.AreEqual(1, novas.Length, mundo + "_" + fase);
            if (fase == 5) Assert.AreEqual(subchefe, novas[0]);
            if (fase == 10) Assert.AreEqual(chefe, novas[0]);
            if (fase < 5) Assert.AreEqual(monstros[^1], chefes.Single(), "ate o subchefe, a mais nova vem gigante");
            vistas.AddRange(novas);
        }
        CollectionAssert.AreEquivalent(todos.Append(subchefe).Append(chefe), vistas, "na fase 10 o jogador ja viu as 12");
        Assert.AreEqual(chefe, ComposicaoDaOnda.DaFase(mundo + "_10").chefes[^1], "o chefe do mundo fecha a ultima onda");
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
        string[] cadastrados = Prefabs(so.FindProperty("monstros")).Concat(Prefabs(so.FindProperty("chefesMonstros"))).Select(p => TelaPixel.SimboloDe(p.name)).ToArray();
        CollectionAssert.AllItemsAreUnique(cadastrados);
        CollectionAssert.AreEquivalent(cadastrados, ComposicaoDaOnda.Mundos.Keys.SelectMany(ComposicaoDaOnda.Moradores), "toda criatura mora em um mundo, e em um so");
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
