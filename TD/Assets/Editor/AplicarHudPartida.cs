using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Importa as artes da HUD e troca a HUD antiga do Mapa_1 pela nova. Pode rodar de novo.</summary>
public static class AplicarHudPartida
{
    private const string Pasta = "Assets/Resources/Hud", Mapa = "Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity";

    // Peças antigas que a HUD nova substitui (filhas do Canvas).
    public static readonly string[] Antigas =
    {
        "TextoVidaCastelo", "TextoOuro", "TextoTimer", "BotaoPlay", "BotaoReiniciar", "TextoProximaWave", "BotaoInventario", "BotaoVoltar", "AlertaProximaWave", "PainelReliquiasHUD", "HUDProgressaoRaca",
        "BotaoUnidadesHumano", "BotaoUnidadesGoblin", "BotaoUnidadesElfo", "BotaoUnidadesAnao"
    };

    public static void Importar(string caminho)
    {
        if (AssetImporter.GetAtPath(caminho) is not TextureImporter ti) return; // a textura da fonte não tem importador
        ti.textureShape = TextureImporterShape.Texture2D; // meta só com o guid nasce como cubo
        (ti.textureType, ti.spriteImportMode, ti.filterMode, ti.textureCompression) = (TextureImporterType.Sprite, SpriteImportMode.Single, FilterMode.Point, TextureImporterCompression.Uncompressed);
        (ti.mipmapEnabled, ti.alphaIsTransparency, ti.npotScale) = (false, true, TextureImporterNPOTScale.None);
        ti.SaveAndReimport();
    }

    [MenuItem("TD/Visual/Aplicar HUD da partida")]
    public static void Aplicar()
    {
        AssetDatabase.Refresh();
        foreach (string guid in AssetDatabase.FindAssets("t:Texture2D", new[] { Pasta }))
        {
            Importar(AssetDatabase.GUIDToAssetPath(guid));
        }
        var fonte = (TrueTypeFontImporter)AssetImporter.GetAtPath(Pasta + "/Fonte/Jersey10.ttf");
        fonte.fontRenderingMode = FontRenderingMode.HintedRaster;
        fonte.SaveAndReimport();

        var cena = EditorSceneManager.OpenScene(Mapa, OpenSceneMode.Single);
        GameObject[] raizes = cena.GetRootGameObjects();
        Transform canvas = raizes.First(r => r.name == "Canvas").transform;
        foreach (Transform filho in canvas) if (Antigas.Contains(filho.name)) filho.gameObject.SetActive(false);
        canvas.GetComponent<PainelUnidadesController>().enabled = false;

        // O gerador de minério morava no texto do botão Play: desligado junto, o mineiro ficava sem ouro.
        var minas = canvas.GetComponentInChildren<SpawnOuro>(true);
        if (minas != null)
        {
            EditorUtility.CopySerialized(minas, new GameObject("SpawnOuro").AddComponent<SpawnOuro>());
            Object.DestroyImmediate(minas);
        }

        // O painel antigo de torres guarda o serviço de construção: fica ligado, mas sem aparecer.
        var torres = canvas.GetComponentInChildren<ControladorHUDConstrucaoTorres>(true);
        torres.enabled = false;
        if (torres.TryGetComponent(out HUDDeslizanteBootstrap aba)) Object.DestroyImmediate(aba); // desligada ainda cria a seta
        foreach (Transform filho in torres.transform) filho.gameObject.SetActive(false);
        foreach (Graphic g in torres.GetComponents<Graphic>()) g.enabled = false;
        Definir(canvas.GetComponent<ServicoColocacaoUnidade>(), "bloquearQuandoPonteiroSobreUI", p => p.boolValue = true);

        GameObject hud = raizes.FirstOrDefault(r => r.name == "HudPartida");
        if (hud != null) Object.DestroyImmediate(hud);
        hud = new GameObject("HudPartida", typeof(Canvas), typeof(CanvasScaler), typeof(GraphicRaycaster), typeof(HudPartida), typeof(PauseManager));
        var c = hud.GetComponent<Canvas>();
        (c.renderMode, c.pixelPerfect, c.sortingOrder) = (RenderMode.ScreenSpaceOverlay, true, HudPartida.OrdemNaTela);
        var escala = hud.GetComponent<CanvasScaler>();
        (escala.uiScaleMode, escala.referenceResolution, escala.screenMatchMode) = (CanvasScaler.ScaleMode.ScaleWithScreenSize, new Vector2(1920f, 1080f), CanvasScaler.ScreenMatchMode.Expand);
        Definir(hud.GetComponent<HudPartida>(), "reliquias", p => p.objectReferenceValue = AssetDatabase.LoadAssetAtPath<ReliquiaDatabase>("Assets/Prefabs/Reliquias/ReliquiaDatabase.asset"));
        Definir(hud.GetComponent<PauseManager>(), "usarTeclaEscape", p => p.boolValue = false); // o Esc é da HUD, que antes cancela a colocação

        EditorSceneManager.MarkSceneDirty(cena);
        EditorSceneManager.SaveScene(cena);
        Debug.Log("[AplicarHudPartida] ok");
    }

    private static void Definir(Object alvo, string campo, System.Action<SerializedProperty> muda)
    {
        var so = new SerializedObject(alvo);
        muda(so.FindProperty(campo));
        so.ApplyModifiedPropertiesWithoutUndo();
    }
}
