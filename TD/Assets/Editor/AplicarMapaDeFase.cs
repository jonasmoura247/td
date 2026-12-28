#if UNITY_EDITOR
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Monta o mapa próprio de uma fase (Resources/Mapas/fase.prefab) a partir das folhas do Blender. Pode rodar de novo.</summary>
public static class AplicarMapaDeFase
{
    private const string Pasta = ImportadorFolhaBlender.Pasta, Mapa1 = "Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", FaseDeTeste = "TD_FaseDeTeste";

    [MenuItem("TD/Aplicar Mapa Gelo")]
    public static void AplicarGelo() => Montar("Gelo", "gelo_1");

    [MenuItem("TD/Jogar o Mapa de Gelo")]
    public static void JogarGelo()
    {
        if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
        EditorSceneManager.OpenScene(Mapa1);
        SessionState.SetString(FaseDeTeste, "gelo_1");
        EditorApplication.EnterPlaymode();
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    private static void EscolherFaseDeTeste()
    {
        string fase = SessionState.GetString(FaseDeTeste, "");
        SessionState.EraseString(FaseDeTeste);
        if (fase != "") FaseIdentificacao.FaseAtualId = fase;
    }

    private static void Montar(string mundo, string fase)
    {
        AssetDatabase.Refresh();
        foreach (string folha in new[] { "Mapa" + mundo, "Castelos" + mundo }) ImportadorFolhaBlender.Importar($"{Pasta}/{folha}.json");
        string chaoPng = $"{Pasta}/Chao{mundo}.png";
        ImportadorFolhaBlender.ConfigurarTextura(chaoPng, 32, SpriteImportMode.Single);

        var cena = EditorSceneManager.OpenScene(Mapa1, OpenSceneMode.Single);
        Material material = cena.GetRootGameObjects().First(r => r.name == "SpriteChao").GetComponent<SpriteRenderer>().sharedMaterial;
        ImportadorFolhaBlender.Folha dados = ImportadorFolhaBlender.Ler($"{Pasta}/Mapa{mundo}.json");
        var castelos = AplicarVisualIsometrico.Sprites("Castelos" + mundo);

        var raiz = new GameObject(fase);
        var mapa = raiz.AddComponent<MapaDaFase>();
        var chao = new GameObject("Chao").AddComponent<SpriteRenderer>();
        chao.transform.SetParent(raiz.transform);
        chao.sharedMaterial = material;
        chao.sprite = AssetDatabase.LoadAssetAtPath<Sprite>(chaoPng);
        AplicarVisualIsometrico.CriarEnfeites("Mapa" + mundo, material).SetParent(raiz.transform);

        mapa.tamanho = chao.sprite.bounds.size;
        mapa.castelo = AplicarVisualIsometrico.Lugar(ImportadorFolhaBlender.Ler($"{Pasta}/Castelos{mundo}.json").posicoes[0]);
        mapa.areaDoOuro = new Rect(mapa.castelo + new Vector2(-1.6f, -8.8f), new Vector2(3.5f, 1.7f)); // na frente do castelo, fora da estrada
        mapa.castelos = AplicarVisualIsometrico.PorRaca(castelos, "castelo");
        mapa.sombras = AplicarVisualIsometrico.PorRaca(castelos, "sombra");
        mapa.chamas = AplicarVisualIsometrico.Chamas("Castelos" + mundo);

        mapa.rotas = new GameObject("Rotas").transform;
        mapa.rotas.SetParent(raiz.transform);
        // Ordem de LadoSpawn: a de baixo vem da esquerda; a outra, de cima.
        AplicarVisualIsometrico.CriarRota(mapa.rotas, "Rota_Esquerda", dados.rotaB.Select(AplicarVisualIsometrico.Lugar));
        AplicarVisualIsometrico.CriarRota(mapa.rotas, "Rota_Cima", dados.rota.Select(AplicarVisualIsometrico.Lugar));
        ProibirConstrucao(raiz.transform, dados, mapa);

        Directory.CreateDirectory("Assets/Resources/Mapas");
        PrefabUtility.SaveAsPrefabAsset(raiz, $"Assets/Resources/Mapas/{fase}.prefab");
        Object.DestroyImmediate(raiz);
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarMapaDeFase] pronto " + fase);
    }

    // Torre não fica na estrada, no gelo, no penhasco nem no castelo. Andar por cima do gelo pode: não há barreira.
    private static void ProibirConstrucao(Transform pai, ImportadorFolhaBlender.Folha dados, MapaDaFase mapa)
    {
        var area = new GameObject("SemConstrucao") { layer = LayerMask.NameToLayer("Water") };
        area.transform.SetParent(pai);
        foreach (var (linha, meiaLargura) in new[] { (dados.rota, 1.5f), (dados.rotaB, 1.5f), (dados.rio, 1.9f) })
        {
            var faixa = area.AddComponent<EdgeCollider2D>();
            (faixa.points, faixa.edgeRadius, faixa.isTrigger) = (linha.Select(AplicarVisualIsometrico.Lugar).ToArray(), meiaLargura, true);
        }
        float alto = mapa.tamanho.y / 2f + 5f;
        Vector2[] pe = dados.penhasco.Select(AplicarVisualIsometrico.Lugar).ToArray();
        foreach (Vector2[] forma in new[]
        {
            dados.lago.Select(AplicarVisualIsometrico.Lugar).ToArray(),
            pe.Append(new Vector2(pe[^1].x, alto)).Append(new Vector2(pe[0].x, alto)).ToArray(),
            AplicarVisualIsometrico.Losango(9.1f).Take(4).Select(p => p + mapa.castelo).ToArray()
        })
        {
            var poligono = area.AddComponent<PolygonCollider2D>();
            (poligono.points, poligono.isTrigger) = (forma, true);
        }
    }
}
#endif
