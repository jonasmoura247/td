#if UNITY_EDITOR
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;
using UnityEngine.Rendering.Universal;

/// <summary>Gera o prefab MobOrcIsometrico (a partir do MobOrc, que não muda) e a cena de teste do visual isométrico.</summary>
public static class CenaTesteIsometricaMenu
{
    private const string PrefabAtual = "Assets/Sprites/Npc/Orc/MobOrc.prefab";
    private const string PrefabNovo = ImportadorFolhaBlender.Pasta + "/MobOrcIsometrico.prefab";
    private const string Cena = "Assets/Scenes/Testes/TesteIsometrico.unity";
    private static readonly Vector2 CentroCastelo = new Vector2(0f, -1.25f);

    [MenuItem("TD/Montar Cena de Teste Isometrica")]
    public static void Montar()
    {
        ImportadorFolhaBlender.ImportarTudo();
        string chao = ImportadorFolhaBlender.Pasta + "/ChaoIsometrico.png";
        ImportadorFolhaBlender.ConfigurarTextura(chao, 32, SpriteImportMode.Single);
        GameObject orc = CriarPrefab();

        var cena = EditorSceneManager.NewScene(NewSceneSetup.EmptyScene, NewSceneMode.Single);
        var camera = new GameObject("Main Camera") { tag = "MainCamera" }.AddComponent<Camera>();
        camera.transform.position = new Vector3(0f, 0f, -10f);
        camera.orthographic = true;
        camera.orthographicSize = 16.875f; // igual ao Mapa_1
        camera.clearFlags = CameraClearFlags.SolidColor;
        camera.backgroundColor = Color.black;
        camera.gameObject.AddComponent<AudioListener>();
        new GameObject("Luz").AddComponent<Light2D>().lightType = Light2D.LightType.Global;

        Sprite spriteChao = AssetDatabase.LoadAssetAtPath<Sprite>(chao);
        Desenhar("Chao", spriteChao, Vector2.zero, null).sortingOrder = -5000;

        string json = ImportadorFolhaBlender.Pasta + "/CenarioIsometrico.json";
        var sprites = AssetDatabase.LoadAllAssetsAtPath(Path.ChangeExtension(json, ".png")).OfType<Sprite>().ToDictionary(s => s.name);
        var enfeites = new GameObject("Enfeites").transform;
        foreach (var p in ImportadorFolhaBlender.Ler(json).posicoes)
            Desenhar(p.nome, sprites[p.nome], new Vector2(p.x, p.y), enfeites);

        var castelo = Desenhar("Castelo", sprites["castelo"], CentroCastelo, null).gameObject.AddComponent<CasteloController>();
        castelo.faccao = Faccao.Jogador;
        castelo.vidaMaxima = 8000;
        new GameObject("GameManager").AddComponent<GameManager>();
        Definir(castelo, "raioDeteccao", 7f);

        var onda = new GameObject("Onda").AddComponent<OndaTesteIsometrico>();
        Definir(onda, "prefab", orc);
        Definir(onda, "castelo", castelo.transform);
        Definir(onda, "rotas", CriarRotas());

        Directory.CreateDirectory(Path.GetDirectoryName(Cena));
        EditorSceneManager.SaveScene(cena, Cena);
        Debug.Log("[CenaTesteIsometrica] pronta: " + Cena);
    }

    private static GameObject CriarPrefab()
    {
        GameObject raiz = PrefabUtility.LoadPrefabContents(PrefabAtual);
        raiz.name = "MobOrcIsometrico";
        raiz.transform.localPosition = Vector3.zero;
        raiz.transform.localScale = Vector3.one;
        Object.DestroyImmediate(raiz.GetComponent<AnimacaoSpritePorVelocidade2D>());

        var dados = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>(ImportadorFolhaBlender.Pasta + "/OrcIsometrico.asset");
        raiz.AddComponent<AnimadorCriatura>().Configurar(dados);
        raiz.AddComponent<OrdemPorProfundidade>();
        raiz.GetComponent<SpriteRenderer>().sprite = dados.quadros[0];

        var colisor = raiz.GetComponent<CapsuleCollider2D>();
        colisor.direction = CapsuleDirection2D.Horizontal;
        colisor.offset = new Vector2(0f, 0.25f);
        colisor.size = new Vector2(1.2f, 0.7f);
        raiz.GetComponent<MovimentoUnidade>().raioUnidade = 0.65f;


        GameObject salvo = PrefabUtility.SaveAsPrefabAsset(raiz, PrefabNovo);
        PrefabUtility.UnloadPrefabContents(raiz);
        return salvo;
    }

    // 4 rotas pelas estradas (diagonais da tela) e 4 pelo campo (cima, baixo e lados), para ver as 8 direcoes.
    private static Transform CriarRotas()
    {
        var raiz = new GameObject("Rotas").transform;
        foreach (Vector2 lado in new[] { Vector2.right, Vector2.up, Vector2.left, Vector2.down })
        {
            var outro = new Vector2(-lado.y, lado.x);
            CriarRota(raiz, lado * 19f, lado * 3.9f);
            Vector2 canto = lado + outro;
            float longe = canto.x * canto.y > 0f ? 13.5f : 10.5f;
            CriarRota(raiz, canto * longe, canto * 4.8f, lado * 3.9f + outro);
        }
        return raiz;
    }

    // Pontos em unidades do chao isometrico, com o castelo no zero.
    private static void CriarRota(Transform raiz, params Vector2[] pontos)
    {
        var rota = new GameObject("Rota").transform;
        rota.SetParent(raiz);
        foreach (Vector2 p in pontos)
        {
            var ponto = new GameObject("Ponto").transform;
            ponto.SetParent(rota);
            ponto.position = CentroCastelo + new Vector2((p.x + p.y) * 1.5025f, (p.y - p.x) * 0.7513f);
        }
    }

    private static SpriteRenderer Desenhar(string nome, Sprite sprite, Vector2 posicao, Transform pai)
    {
        var sr = new GameObject(nome).AddComponent<SpriteRenderer>();
        sr.transform.SetParent(pai);
        sr.transform.position = posicao;
        sr.sprite = sprite;
        sr.sortingOrder = OrdemPorProfundidade.Calcular(posicao.y);
        return sr;
    }

    private static void Definir(Object alvo, string campo, object valor)
    {
        var so = new SerializedObject(alvo);
        SerializedProperty p = so.FindProperty(campo);
        if (valor is float f) p.floatValue = f; else p.objectReferenceValue = (Object)valor;
        so.ApplyModifiedPropertiesWithoutUndo();
    }
}
#endif
