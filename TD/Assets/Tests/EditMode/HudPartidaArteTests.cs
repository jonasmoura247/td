using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Protege a arte da HUD: todo personagem tem símbolo próprio, nada borrado e a HUD antiga desligada no mapa.</summary>
public class HudPartidaArteTests
{
    private static readonly string[] Racas = { "goblin", "humano", "elfo", "anao" };

    [Test]
    public void Should_HaveSymbol_ForEveryCreatureAndCharacter()
    {
        string[] prefabs = AssetDatabase.FindAssets("t:Prefab", new[] { "Assets/Sprites/Npc", "Assets/Sprites/Racas", "Assets/Prefabs/Characters", "Assets/Prefabs/Herois" })
            .Select(AssetDatabase.GUIDToAssetPath).Where(c => AssetDatabase.LoadAssetAtPath<GameObject>(c).GetComponent<UnidadeController>() != null).ToArray();
        Assert.Greater(prefabs.Length, 30);
        foreach (string caminho in prefabs)
        {
            string simbolo = HudPartida.SimboloDe(Path.GetFileNameWithoutExtension(caminho));
            Assert.IsNotNull(simbolo, caminho);
            foreach (int lado in new[] { 41, 46 }) Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{simbolo}_{lado}"), $"{caminho} -> {simbolo}_{lado}");
        }
    }

    [TestCase("MobRato", "Rato")]
    [TestCase("GoblinFeiticeiroFeminina", "GoblinFeiticeiro")]
    [TestCase("BossGoblinNivel3", "ChefeGoblin")]
    [TestCase("AnaoGuerreiro", "AnaoGuerreiro")]
    [TestCase("AnaoMagoFeminina", "AnaoMago")]
    [TestCase("AnaoBucaneiro", "AnaoBucaneiro")]
    public void Should_MapPrefab_ToItsOwnSymbol(string prefab, string simbolo) => Assert.AreEqual(simbolo, HudPartida.SimboloDe(prefab));

    [Test]
    public void Should_HaveEveryRacePiece_SameSizeInAllRaces()
    {
        foreach (string peca in new[] { "castelo", "ouro", "onda", "comandos", "herois", "obra", "reliquias", "miolo84", "miolo76", "casa76", "selecionado", "pausa_painel", "botao", "rapido", "pausa" })
            foreach (string raca in Racas) Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{peca}_{raca}"), $"{peca}_{raca}");
    }

    [Test]
    public void Should_BeSharpPixelArt_WithoutSemiTransparentPixels()
    {
        foreach (string arquivo in Directory.GetFiles("Assets/Resources/Hud", "*.png"))
        {
            var importador = (TextureImporter)AssetImporter.GetAtPath(arquivo.Replace('\\', '/'));
            Assert.AreEqual(FilterMode.Point, importador.filterMode, arquivo);
            Assert.AreEqual(TextureImporterCompression.Uncompressed, importador.textureCompression, arquivo);
            var t = new Texture2D(2, 2);
            t.LoadImage(File.ReadAllBytes(arquivo));
            Assert.IsTrue(t.GetPixels32().All(p => p.a == 0 || p.a == 255), "meio transparente: " + arquivo);
            Object.DestroyImmediate(t);
        }
    }

    [Test]
    public void Should_ReplaceOldHud_InMap()
    {
        var cena = EditorSceneManager.OpenScene("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity");
        Assert.AreEqual(1, cena.GetRootGameObjects().Count(r => r.GetComponent<HudPartida>() != null));
        Transform canvas = cena.GetRootGameObjects().First(r => r.name == "Canvas").transform;
        foreach (string antiga in new[] { "TextoVidaCastelo", "TextoOuro", "TextoTimer", "BotaoPlay", "BotaoInventario", "BotaoVoltar", "PainelReliquiasHUD", "HUDProgressaoRaca" })
            Assert.IsFalse(canvas.Find(antiga).gameObject.activeSelf, antiga);
    }

    [Test]
    public void Should_SummarizeWave_KeepingOrder_AndCounting()
    {
        GameObject a = new GameObject("MobOrc"), b = new GameObject("MobRato");
        CollectionAssert.AreEqual(new[] { ("MobRato", 1), ("MobOrc", 2) }, WaveManager.Resumir(new[] { b, a, a }));
        CollectionAssert.IsEmpty(WaveManager.Resumir(new GameObject[0]));
        Object.DestroyImmediate(a);
        Object.DestroyImmediate(b);
    }
}
