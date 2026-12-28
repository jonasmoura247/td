using System.Collections.Generic;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Importa as artes dos menus e troca os menus antigos pelos novos nas cenas. Pode rodar de novo.</summary>
public static class AplicarMenus
{
    private const string Cenas = "Assets/Scenes/", Arte = "Assets/Resources/Menus";

    /// <summary>Cenas do jogo, na ordem do build. O arquivo do Unity com esta lista fica fora do git: cada computador tem o seu.</summary>
    public static readonly string[] DoJogo =
    {
        "Menus/SelecaoSlots/SelecaoSlots", "Lobby/LobbyGoblins/LobbyGoblin", "Lobby/LobbyHumanos/LobbyHumano", "Lobby/LobbyElfos/LobbyElfo", "Lobby/LobbyAnoes/LobbyAnoes", "Mapas/Mapamundo_1/Mapa_Natural", "Mapas/Mapa_1/Mapa_1"
    };

    /// <summary>Raízes que eram só dos menus antigos. Os gerentes (saves, itens, heróis, tendas) continuam ligados.</summary>
    public static readonly string[] Antigas = { "Canvas", "UIInventario", "PainelHeroisController", "PainelTendaController" };

    [MenuItem("TD/Visual/Aplicar menus")]
    public static void Aplicar()
    {
        AssetDatabase.Refresh();
        foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Arte }))
        {
            string caminho = AssetDatabase.GUIDToAssetPath(guid);
            var ti = (TextureImporter)AssetImporter.GetAtPath(caminho);
            (ti.textureType, ti.spriteImportMode, ti.filterMode, ti.textureCompression) = (TextureImporterType.Sprite, SpriteImportMode.Single, FilterMode.Point, TextureImporterCompression.Uncompressed);
            (ti.mipmapEnabled, ti.alphaIsTransparency, ti.npotScale, ti.maxTextureSize) = (false, true, TextureImporterNPOTScale.None, 8192);
            ti.SaveAndReimport();
        }
        foreach (string raca in new[] { "goblin", "humano", "elfo", "anao" })
        {
            float b = raca == "goblin" ? 64f : 44f;
            Bordas("pausa_painel_" + raca, new Vector4(b, b, b, b));
            Bordas("botao_" + raca, new Vector4(38f, 24f, 38f, 24f));
        }
        Textos();

        Trocar<MenuInicio>(DoJogo[0]);
        for (int i = 1; i < 5; i++) Trocar<MenuLobby>(DoJogo[i]);
        Trocar<MenuMapa>(DoJogo[5]);
        ListarCenas();
        Debug.Log("[AplicarMenus] ok");
    }

    /// <summary>Sem isto, trocar de tela não funciona num computador que acabou de baixar o projeto. Só acrescenta o que falta.</summary>
    [InitializeOnLoadMethod]
    private static void ListarCenas()
    {
        List<EditorBuildSettingsScene> lista = EditorBuildSettings.scenes.ToList();
        string[] faltam = DoJogo.Select(c => Cenas + c + ".unity").Where(c => lista.All(l => l.path != c)).ToArray();
        if (faltam.Length > 0) EditorBuildSettings.scenes = lista.Concat(faltam.Select(c => new EditorBuildSettingsScene(c, true))).ToArray();
    }

    private static void Bordas(string peca, Vector4 borda)
    {
        var ti = (TextureImporter)AssetImporter.GetAtPath($"Assets/Resources/Hud/{peca}.png");
        ti.spriteBorder = borda;
        ti.SaveAndReimport();
    }

    private static void Trocar<T>(string nome) where T : MenuBase
    {
        var cena = EditorSceneManager.OpenScene(Cenas + nome + ".unity", OpenSceneMode.Single);
        foreach (GameObject raiz in cena.GetRootGameObjects())
        {
            if (Antigas.Contains(raiz.name)) raiz.SetActive(false);
            foreach (PainelBestiario velho in raiz.GetComponentsInChildren<PainelBestiario>(true)) // o lobby goblin ficou salvo no modo de teste: runas de graça
            {
                var painel = new SerializedObject(velho);
                painel.FindProperty("modoTesteRunas").boolValue = false;
                painel.ApplyModifiedPropertiesWithoutUndo();
            }
            if (raiz.name == "Menu") Object.DestroyImmediate(raiz);
        }
        var menu = new GameObject("Menu", typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster), typeof(T));
        var c = menu.GetComponent<Canvas>();
        (c.renderMode, c.pixelPerfect) = (RenderMode.ScreenSpaceOverlay, true);
        var escala = menu.GetComponent<CanvasScaler>();
        (escala.uiScaleMode, escala.referenceResolution, escala.screenMatchMode) = (CanvasScaler.ScaleMode.ScaleWithScreenSize, new Vector2(1920f, 1080f), CanvasScaler.ScreenMatchMode.Expand);
        var so = new SerializedObject(menu.GetComponent<T>());
        so.FindProperty("reliquias").objectReferenceValue = AssetDatabase.LoadAssetAtPath<ReliquiaDatabase>("Assets/Prefabs/Reliquias/ReliquiaDatabase.asset");
        so.FindProperty("herois").objectReferenceValue = AssetDatabase.LoadAssetAtPath<HeroiDatabase>("Assets/Data/Herois/HeroiDatabase.asset");
        so.ApplyModifiedPropertiesWithoutUndo();
        EditorSceneManager.SaveScene(cena);
    }

    /// <summary>Nomes e descrições que estavam vazios ou sem acento nos bancos de dados.</summary>
    private static void Textos()
    {
        var reliquias = AssetDatabase.LoadAssetAtPath<ReliquiaDatabase>("Assets/Prefabs/Reliquias/ReliquiaDatabase.asset");
        ReliquiaDef carvao = reliquias.ObterPorId(ReliquiaIds.CarvaoEnxofreSalitre), olho = reliquias.ObterPorId(ReliquiaIds.OlhoQueNadaVe);
        (carvao.nomeExibicao, carvao.descricao) = ("Carvão, enxofre e salitre", "A explosão de veneno com fogo causa 30 de dano a mais.");
        (olho.nomeExibicao, olho.descricao) = ("Olho que nada vê", "Cobre o mapa de névoa: só dá para ver perto do castelo.");
        EditorUtility.SetDirty(carvao);
        EditorUtility.SetDirty(olho);

        BestiarioDatabase b = BestiarioCatalogoUtil.CarregarOuNull(null);
        b.ObterCriatura("mob_zumbie").nomeExibicao = "Zumbi";
        b.ObterCriatura("ana_guerreiro").nomeExibicao = "Anão Guerreiro";
        void Runa(string id, string nome, string texto) { BestiarioRunaDef r = b.ObterRuna(id); (r.nomeExibicao, r.descricaoCatalogo) = (nome, texto); }
        Runa("runa_eco_guerreiro", "Eco de dor", "A criatura pode sofrer um segundo golpe quando você a atinge.");
        Runa("runa_crit_guerreiro", "Crítico brutal", "Aumenta o dano crítico quando a criatura atinge o castelo.");
        Runa("toque_venenoso", "Toque venenoso", "Cada ataque aliado tem 10% de chance de causar dano de veneno.");
        EditorUtility.SetDirty(b);
        AssetDatabase.SaveAssets();
    }
}
