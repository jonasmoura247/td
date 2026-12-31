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

    [MenuItem("TD/Aplicar Mapa Natural 1")]
    public static void AplicarNatural1() => Montar("Natural1", "natural_1");

    /// <summary>Unity -executeMethod AplicarMapaDeFase.PeloTerminal -fases natural_2,magma_1</summary>
    public static void PeloTerminal()
    {
        string[] args = System.Environment.GetCommandLineArgs();
        foreach (string fase in args[System.Array.IndexOf(args, "-fases") + 1].Split(',')) Montar(fase == "gelo_1" ? "Gelo" : char.ToUpper(fase[0]) + fase.Substring(1).Replace("_", ""), fase);
    }

    [MenuItem("TD/Jogar o Mapa de Gelo")]
    public static void JogarGelo() => Jogar("gelo_1");

    [MenuItem("TD/Jogar o Mapa Natural 1")]
    public static void JogarNatural1() => Jogar("natural_1");

    [MenuItem("TD/Jogar o Mapa Gelo 2")]
    public static void JogarGelo2() => Jogar("gelo_2");

    [MenuItem("TD/Jogar o Mapa Magma 1")]
    public static void JogarMagma1() => Jogar("magma_1");

    [MenuItem("TD/Jogar o Mapa Deserto 1")]
    public static void JogarDeserto1() => Jogar("deserto_1");

    [MenuItem("TD/Jogar o Mapa Sombria 1")]
    public static void JogarSombria1() => Jogar("sombria_1");

    private const string Liberar = "TD/Liberar todas as fases (teste)";

    [MenuItem(Liberar)]
    private static void LiberarFases() => SessionState.SetBool("TD_TudoLiberado", !BandeiraFaseController.TudoLiberado);

    [MenuItem(Liberar, true)]
    private static bool MarcarLiberadas()
    {
        Menu.SetChecked(Liberar, BandeiraFaseController.TudoLiberado);
        return true;
    }

    private static void Jogar(string fase)
    {
        if (!EditorSceneManager.SaveCurrentModifiedScenesIfUserWantsTo()) return;
        EditorSceneManager.OpenScene(Mapa1);
        SessionState.SetString(FaseDeTeste, fase);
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
        bool temAgua = File.Exists($"{Pasta}/Agua{mundo}.json");
        // O castelo é o mesmo nas fases de um mundo: a primeira traz a folha, as outras só a sombra no próprio chão.
        bool soSombra = File.Exists($"{Pasta}/Sombras{mundo}.json");
        string folhaCastelo = soSombra ? mundo.StartsWith("Gelo") ? "CastelosGelo" : "CastelosNatural1" : "Castelos" + mundo, folhaSombra = soSombra ? "Sombras" + mundo : folhaCastelo;
        foreach (string folha in new[] { "Mapa" + mundo, folhaSombra, temAgua ? "Agua" + mundo : null })
            if (folha != null) ImportadorFolhaBlender.Importar($"{Pasta}/{folha}.json");
        string chaoPng = $"{Pasta}/Chao{mundo}.png";
        ImportadorFolhaBlender.ConfigurarTextura(chaoPng, 32, SpriteImportMode.Single);

        var cena = EditorSceneManager.OpenScene(Mapa1, OpenSceneMode.Single);
        Material material = cena.GetRootGameObjects().First(r => r.name == "SpriteChao").GetComponent<SpriteRenderer>().sharedMaterial;
        ImportadorFolhaBlender.Folha dados = ImportadorFolhaBlender.Ler($"{Pasta}/Mapa{mundo}.json");

        var raiz = new GameObject(fase);
        var mapa = raiz.AddComponent<MapaDaFase>();
        var chao = new GameObject("Chao").AddComponent<SpriteRenderer>();
        chao.transform.SetParent(raiz.transform);
        chao.sharedMaterial = material;
        chao.sprite = AssetDatabase.LoadAssetAtPath<Sprite>(chaoPng);
        Transform enfeites = AplicarVisualIsometrico.CriarEnfeites("Mapa" + mundo, material);
        enfeites.SetParent(raiz.transform);
        if (temAgua)
        {
            var quadros = AplicarVisualIsometrico.Sprites("Agua" + mundo);
            foreach (var trecho in ImportadorFolhaBlender.Ler($"{Pasta}/Agua{mundo}.json").posicoes)
                enfeites.gameObject.AddComponent<CenarioAnimado>().Configurar(AplicarVisualIsometrico.Quadros(quadros, trecho.nome + "_"), AplicarVisualIsometrico.Lugar(trecho), null, new Vector3[0]);
        }

        // As pás ficam fora do desenho do mapa e giram por cima dele.
        var moinho = File.Exists(Pasta + "/Moinho.json") ? ImportadorFolhaBlender.Ler(Pasta + "/Moinho.json").posicoes.FirstOrDefault(p => p.nome == fase) : null;
        if (moinho != null)
        {
            ImportadorFolhaBlender.Importar(Pasta + "/Moinho.json");
            enfeites.gameObject.AddComponent<CenarioAnimado>().ConfigurarMoinho(AplicarVisualIsometrico.Sprites("Moinho").OrderBy(s => s.Key).Select(s => s.Value).ToArray(), new Vector3(moinho.x, moinho.y, moinho.pe));
        }

        mapa.tamanho = chao.sprite.bounds.size;
        mapa.castelo = AplicarVisualIsometrico.Lugar(ImportadorFolhaBlender.Ler($"{Pasta}/{folhaSombra}.json").posicoes[0]);
        mapa.areaDoOuro = new Rect(mapa.castelo + new Vector2(-1.6f, -8.8f), new Vector2(3.5f, 1.7f)); // na frente do castelo, fora da estrada
        mapa.castelos = AplicarVisualIsometrico.PorRaca(AplicarVisualIsometrico.Sprites(folhaCastelo), "castelo");
        mapa.sombras = AplicarVisualIsometrico.PorRaca(AplicarVisualIsometrico.Sprites(folhaSombra), "sombra");
        mapa.chamas = AplicarVisualIsometrico.Chamas(folhaCastelo);

        mapa.rotas = new GameObject("Rotas").transform;
        mapa.rotas.SetParent(raiz.transform);
        for (int i = 0; i < Estradas(dados).Length; i++)
            AplicarVisualIsometrico.CriarRota(mapa.rotas, "Rota_" + dados.lados[i], Estradas(dados)[i].Select(AplicarVisualIsometrico.Lugar));
        ProibirConstrucao(raiz.transform, dados, mapa, mundo);

        Directory.CreateDirectory("Assets/Resources/Mapas");
        PrefabUtility.SaveAsPrefabAsset(raiz, $"Assets/Resources/Mapas/{fase}.prefab");
        Object.DestroyImmediate(raiz);
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarMapaDeFase] pronto " + fase);
    }

    private static ImportadorFolhaBlender.Posicao[][] Estradas(ImportadorFolhaBlender.Folha dados) => new[] { dados.rota, dados.rotaB, dados.rotaC, dados.rotaD, dados.rotaE, dados.rotaF }.Where(Tem).ToArray();

    private static bool Tem(ImportadorFolhaBlender.Posicao[] linha) => linha != null && linha.Length > 0;

    // Torre não fica na estrada, na água, no gelo, no penhasco nem no castelo. Andar por cima do gelo pode; rio com ponte só se atravessa por ela, e lago de água se contorna.
    private static void ProibirConstrucao(Transform pai, ImportadorFolhaBlender.Folha dados, MapaDaFase mapa, string mundo)
    {
        var area = new GameObject("SemConstrucao") { layer = LayerMask.NameToLayer("Water") };
        area.transform.SetParent(pai);
        foreach (var (linha, meiaLargura) in Estradas(dados).Select(e => (e, 1.5f)).Append((dados.rio, 1.9f)).Where(f => Tem(f.Item1)))
        {
            var faixa = area.AddComponent<EdgeCollider2D>();
            (faixa.points, faixa.edgeRadius, faixa.isTrigger) = (linha.Select(AplicarVisualIsometrico.Lugar).ToArray(), meiaLargura, true);
        }
        if (Tem(dados.ponte))
        {
            var rio = new GameObject("Rio") { layer = area.layer };
            rio.transform.SetParent(pai);
            rio.AddComponent<Rio>().Configurar(dados.rio.Select(AplicarVisualIsometrico.Lugar).ToArray(), dados.ponte.Select(AplicarVisualIsometrico.Lugar).ToArray());
        }
        if (Tem(dados.lago) && File.Exists($"{Pasta}/Agua{mundo}.json"))
        {
            Vector2[] beira = dados.lago.Select(AplicarVisualIsometrico.Lugar).ToArray();
            Vector2 min = beira.Aggregate(Vector2.Min), max = beira.Aggregate(Vector2.Max);
            max.y += 0.8f; // a água fica num buraco: a borda de cima aparece mais alta que ela
            new GameObject("Lago") { transform = { parent = pai } }.AddComponent<Lago>().Configurar((min + max) / 2f, (max - min) / 2f);
        }
        float alto = mapa.tamanho.y / 2f + 5f;
        Vector2[] pe = dados.penhasco.Select(AplicarVisualIsometrico.Lugar).ToArray();
        foreach (Vector2[] forma in new[]
        {
            Tem(dados.lago) ? dados.lago.Select(AplicarVisualIsometrico.Lugar).ToArray() : null,
            Tem(dados.lago2) ? dados.lago2.Select(AplicarVisualIsometrico.Lugar).ToArray() : null,
            Tem(dados.lago3) ? dados.lago3.Select(AplicarVisualIsometrico.Lugar).ToArray() : null,
            pe.Append(new Vector2(pe[^1].x, alto)).Append(new Vector2(pe[0].x, alto)).ToArray(),
            AplicarVisualIsometrico.Losango(9.1f).Take(4).Select(p => p + mapa.castelo).ToArray()
        }.Where(f => f != null))
        {
            var poligono = area.AddComponent<PolygonCollider2D>();
            (poligono.points, poligono.isTrigger) = (forma, true);
        }
    }
}
#endif
