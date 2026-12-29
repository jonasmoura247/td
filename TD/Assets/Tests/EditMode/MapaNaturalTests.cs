using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.SceneManagement;

/// <summary>Protege o mapa Natural: rota única em zigue-zague, castelo à direita, área sem construção e ouro dentro do campo.</summary>
public class MapaNaturalTests
{
    private Scene _cena;

    [OneTimeSetUp]
    public void Abrir() => _cena = EditorSceneManager.OpenScene("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity");

    private T Achar<T>() where T : Component => _cena.GetRootGameObjects().SelectMany(r => r.GetComponentsInChildren<T>(true)).First();

    private Transform Rotas() => (Transform)new SerializedObject(Achar<WaveManager>()).FindProperty("rotasPai").objectReferenceValue;

    [Test]
    public void Should_HaveOneRoute_FromOutsideScreen_ToCastleGate()
    {
        Assert.AreEqual(1, Rotas().childCount);
        Vector2[] p = Rotas().GetChild(0).Cast<Transform>().Select(t => (Vector2)t.position).ToArray();
        Assert.Less(p[0].x, -30f, "nasce fora da tela");
        Vector2 castelo = Achar<CasteloController>().transform.position;
        Assert.That(Vector2.Distance(p[^1], castelo), Is.InRange(4f, 8f), "para na escada, ao alcance do castelo");
        float comprimento = p.Zip(p.Skip(1), Vector2.Distance).Sum();
        Assert.Greater(comprimento, 1.4f * Vector2.Distance(p[0], p[^1]), "da voltas em vez de ir reto");
        Assert.Less(p.Zip(p.Skip(1), Vector2.Distance).Max(), 3f, "pontos proximos: ninguem corta a curva pelo mato");
    }

    [Test]
    public void Should_CrossRiver_OnlyByTheBridge()
    {
        var rio = Achar<Rio>();
        Vector2[] p = Rotas().GetChild(0).Cast<Transform>().Select(t => (Vector2)t.position).ToArray();
        for (int i = 1; i < p.Length; i++) Assert.AreEqual(p[i], rio.Desviar(p[i - 1], p[i]), "a estrada nao desvia: ponto " + i);
        Physics2D.SyncTransforms();
        EdgeCollider2D[] margens = rio.GetComponents<EdgeCollider2D>();
        Assert.AreEqual(2, margens.Length);
        foreach (Vector2 ponto in p) Assert.IsFalse(margens.Any(m => m.OverlapPoint(ponto) || Vector2.Distance(m.ClosestPoint(ponto), ponto) < 0.5f), "ponte livre");
        Vector2 castelo = Achar<CasteloController>().transform.position;
        Assert.AreNotEqual(castelo, rio.Desviar(NoMapa(1100, 330), castelo), "do outro lado vai pela ponte");
    }

    [Test]
    public void Should_KeepCastleInsideScreen()
    {
        Vector2 c = Achar<CasteloController>().transform.position;
        Assert.That(c.x, Is.InRange(15f, 24f));
        Assert.That(c.y, Is.InRange(-5f, 5f));
    }

    [Test]
    public void Should_BlockTowers_OnRoadRiverAndCastle_ButNotOnMeadow()
    {
        var servico = Achar<ServicoColocacaoTorre>();
        Physics2D.SyncTransforms();
        foreach (Transform ponto in Rotas().GetChild(0)) Assert.IsFalse(servico.PosicaoValida(ponto.position), "estrada " + ponto.position);
        Assert.IsFalse(servico.PosicaoValida(Achar<CasteloController>().transform.position), "castelo");
        Assert.IsFalse(servico.PosicaoValida(NoMapa(1270, 330)), "rio");
        Assert.IsTrue(servico.PosicaoValida(NoMapa(420, 420)), "clareira da primeira curva");
        Assert.IsTrue(servico.PosicaoValida(NoMapa(900, 690)), "clareira da segunda curva");
    }

    // Da imagem de 1920x1080 para o mundo (32 pixels por unidade).
    private static Vector2 NoMapa(float x, float y) => new Vector2((x - 960f) / 32f, (540f - y) / 32f);

    [Test]
    public void Should_KeepGold_InsideField()
    {
        var area = Rect.MinMaxRect(12f, -13.5f, 28f, -5.5f);
        for (int i = 0; i < 300; i++)
            Assert.IsTrue(area.Contains(SpawnOuro.Sortear(new Vector2(20.6f, 0.5f), 6f, 50f, area)));
    }

    [Test]
    public void Should_DrawOnlyExistingSides()
    {
        var rotas = new GameObject("Rotas").transform;
        foreach (string nome in new[] { "Rota_Direita", "Rota_Baixo" }) new GameObject(nome).transform.SetParent(rotas);
        var sorteados = Enumerable.Range(0, 100).Select(_ => WaveManager.SortearLado(rotas)).Distinct().ToArray();
        Object.DestroyImmediate(rotas.gameObject);
        CollectionAssert.AreEquivalent(new[] { LadoSpawn.Direita, LadoSpawn.Baixo }, sorteados);
        Assert.AreEqual(LadoSpawn.Esquerda, WaveManager.SortearLado(null));
    }

    [Test]
    public void Should_HaveFlames_ForStandingCastles()
    {
        var chamas = new SerializedObject(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Castelo/CasteloGoblin/Castelo.prefab").GetComponent<VisualCastelo>()).FindProperty("chamas");
        int[] indices = Enumerable.Range(0, chamas.arraySize).Select(i => chamas.GetArrayElementAtIndex(i).FindPropertyRelative("indice").intValue).ToArray();
        foreach (int estado in new[] { 1, 2 })
            for (int raca = 0; raca < 4; raca++) CollectionAssert.Contains(indices, raca * VisualCastelo.Estados + estado, "castelo atingido pega fogo");
    }
}
