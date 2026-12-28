#if UNITY_EDITOR
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering.Universal;

/// <summary>Monta a cena de teste do visual isométrico, com todas as criaturas andando pela estrada.</summary>
public static class CenaTesteIsometricaMenu
{
    private const string Cena = "Assets/Scenes/Testes/TesteIsometrico.unity";

    [MenuItem("TD/Montar Cena de Teste Isometrica")]
    public static void Montar()
    {
        AplicarVisualIsometrico.ImportarSprites();

        var cena = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var camera = new GameObject("Main Camera") { tag = "MainCamera" }.AddComponent<Camera>();
        camera.transform.position = new Vector3(0f, 0f, -10f);
        camera.orthographic = true;
        camera.orthographicSize = 16.875f; // igual ao Mapa_1
        camera.clearFlags = CameraClearFlags.SolidColor;
        camera.backgroundColor = Color.black;
        camera.gameObject.AddComponent<AudioListener>();
        new GameObject("Luz").AddComponent<Light2D>().lightType = Light2D.LightType.Global;

        new GameObject("Chao").AddComponent<SpriteRenderer>();
        AplicarVisualIsometrico.MontarTerreno(GameObject.Find("Chao").GetComponent<SpriteRenderer>());

        var prefabCastelo = AssetDatabase.LoadAssetAtPath<GameObject>(AplicarVisualIsometrico.PrefabCastelo);
        var castelo = ((GameObject)PrefabUtility.InstantiatePrefab(prefabCastelo)).GetComponent<CasteloController>();
        castelo.transform.position = AplicarVisualIsometrico.CentroCastelo;
        castelo.faccao = Faccao.Jogador;
        castelo.vidaMaxima = 8000;
        new GameObject("GameManager").AddComponent<GameManager>();

        Transform rotas = new GameObject("Rotas").transform;
        AplicarVisualIsometrico.CriarRota(rotas, "Rota", ImportadorFolhaBlender.Ler(ImportadorFolhaBlender.Pasta + "/MapaNatural.json").rota.Select(p => new Vector2(p.x, p.y)));
        var onda = new SerializedObject(new GameObject("Onda").AddComponent<OndaTesteIsometrico>());
        GameObject[] mobs = AplicarVisualIsometrico.Criaturas.Select(c => AssetDatabase.LoadAssetAtPath<GameObject>(c.prefab))
            .Where(p => p.GetComponent<MobController>() != null).ToArray();
        AplicarVisualIsometrico.Preencher(onda.FindProperty("prefabs"), mobs);
        onda.FindProperty("castelo").objectReferenceValue = castelo.transform;
        onda.FindProperty("rotas").objectReferenceValue = rotas;
        onda.ApplyModifiedPropertiesWithoutUndo();

        Directory.CreateDirectory(Path.GetDirectoryName(Cena));
        EditorSceneManager.SaveScene(cena, Cena);
        Debug.Log("[CenaTesteIsometrica] pronta: " + Cena);
    }
}
#endif
