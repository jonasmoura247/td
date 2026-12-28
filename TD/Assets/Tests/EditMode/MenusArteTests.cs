using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Protege a montagem dos menus: cenas trocadas sem perder os gerentes e arte completa, sem borrar.</summary>
public class MenusArteTests
{
    private static readonly string[] Cenas = { "Menus/SelecaoSlots/SelecaoSlots", "Lobby/LobbyGoblins/LobbyGoblin", "Lobby/LobbyHumanos/LobbyHumano", "Lobby/LobbyElfos/LobbyElfo", "Lobby/LobbyAnoes/LobbyAnoes", "Mapas/Mapamundo_1/Mapa_Natural" };

    [TestCaseSource(nameof(Cenas))]
    public void Should_ReplaceOldMenu_AndKeepManagers(string nome)
    {
        UnityEngine.TestTools.LogAssert.ignoreFailingMessages = true; // duas cenas abertas juntas: o Unity reclama das duas luzes globais
        var cena = EditorSceneManager.OpenScene($"Assets/Scenes/{nome}.unity", OpenSceneMode.Additive);
        try
        {
            GameObject[] raizes = cena.GetRootGameObjects();
            Assert.AreEqual(1, raizes.Count(r => r.activeSelf && r.GetComponent<MenuBase>() != null));
            Assert.AreEqual(1, raizes.Count(r => r.activeSelf && r.GetComponent<Canvas>() != null), "o canvas antigo fica desligado");
            Assert.AreEqual(1, raizes.Count(r => r.activeSelf && r.GetComponent<UnityEngine.EventSystems.EventSystem>() != null));
            if (nome.StartsWith("Lobby")) foreach (System.Type t in new[] { typeof(LootManager), typeof(HeroisManager), typeof(SistemaTendasManager) }) Assert.IsTrue(raizes.Any(r => r.activeSelf && r.GetComponent(t) != null), t.Name);
            if (nome.StartsWith("Mapas")) Assert.IsTrue(raizes.Any(r => r.activeSelf && r.GetComponent<TendaMapaBootstrap>() != null));
        }
        finally { EditorSceneManager.CloseScene(cena, true); }
    }

    [Test]
    public void Should_ListEveryMenuScene_InBuild()
    {
        foreach (string c in Cenas.Append("Mapas/Mapa_1/Mapa_1")) Assert.IsTrue(EditorBuildSettings.scenes.Any(s => s.enabled && s.path == $"Assets/Scenes/{c}.unity"), c);
    }

    [Test]
    public void Should_HaveArt_ForEveryTroopAndCreature()
    {
        Folha f = Folha.Abrir("cria");
        foreach (TipoRaca raca in System.Enum.GetValues(typeof(TipoRaca)))
            foreach ((string criatura, string _) in RacasDoMenu.De(raca).tropas)
                foreach (string quem in new[] { criatura, criatura + "Feminina" })
                    foreach (int q in Enumerable.Range(0, 6).Concat(Enumerable.Range(14, 10))) Assert.IsTrue(f.Tem(quem + "_" + q), quem + "_" + q);
        foreach (BestiarioCriaturaDef c in BestiarioCatalogoUtil.CarregarOuNull(null).criaturas)
        {
            string desenho = MenuLobby.DesenhoDoBicho(c.id);
            Assert.IsNotNull(desenho, c.id + " sumiria do bestiario");
            Assert.IsTrue(f.Tem(desenho + "_0"), desenho);
            Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{RacasDoMenu.Simbolo(desenho)}_46"), desenho);
        }
    }

    [Test]
    public void Should_ImportMenuArt_WithoutBlur()
    {
        foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { "Assets/Resources/Menus" }))
        {
            var t = AssetDatabase.LoadAssetAtPath<Texture2D>(AssetDatabase.GUIDToAssetPath(guid));
            Assert.AreEqual(FilterMode.Point, t.filterMode, t.name);
            Assert.AreEqual(1, t.mipmapCount, t.name);
        }
        Assert.AreEqual(4090, Folha.Abrir("titulo").Textura.width, "folha encolhida na importacao");
    }

    [TestCase(TipoRaca.Goblin, "veneno", "fogo")]
    [TestCase(TipoRaca.Humano, "dano físico", "magia")]
    [TestCase(TipoRaca.Elfo, "magia", "dano físico")]
    [TestCase(TipoRaca.Anao, "fogo", "veneno")]
    public void Should_ShowSameArmorAsBattle(TipoRaca raca, string resiste, string fraca) => Assert.AreEqual((resiste, fraca), RacasDoMenu.Defesa(raca));
}
