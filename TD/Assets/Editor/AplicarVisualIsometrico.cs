#if UNITY_EDITOR
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>
/// Põe o visual isométrico nos prefabs e no Mapa_1. Pode rodar de novo a cada nova exportação do Blender:
/// troca só o visual e o colisor, sem mexer em vida, dano, velocidade ou ondas.
/// </summary>
public static class AplicarVisualIsometrico
{
    public const string PrefabCastelo = "Assets/Sprites/Castelo/CasteloGoblin/Castelo.prefab";
    private const string GuerreiroGoblin = "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab";
    private const string GuerreiroAnao = "Assets/Prefabs/Characters/Anoes/AnaoGuerreiro.prefab";
    private const string Harpia = "Assets/Sprites/Npc/Harpia/MobHarpia.prefab";
    private const string Lanca = "Assets/Sprites/Racas/Goblins/LancaProjetil.prefab";
    public static readonly Vector2 CentroCastelo = new Vector2(0f, -1.25f);

    private const string Pasta = ImportadorFolhaBlender.Pasta;
    private const string Mapa = "Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity";
    private static readonly string[] Racas = { "goblin", "humano", "elfo", "anao" }; // ordem de TipoRaca

    /// <summary>Folha, prefab e raio do corpo no chão.</summary>
    public static readonly (string folha, string prefab, float raio)[] Criaturas =
    {
        ("Orc", "Assets/Sprites/Npc/Orc/MobOrc.prefab", 0.65f),
        ("Ogro", "Assets/Sprites/Npc/Ogro/MobOgre.prefab", 0.9f),
        ("Tigre", "Assets/Sprites/Npc/Tigre/MobTigre.prefab", 0.75f),
        ("Minotauro", "Assets/Sprites/Npc/Minotauro/MobMinotauro.prefab", 0.85f),
        ("Golem", "Assets/Sprites/Npc/GolemDePedra/MobGolemPedra.prefab", 0.9f),
        ("Formiga", "Assets/Sprites/Npc/Formiga/MobFormiga.prefab", 0.65f),
        ("Espantalho", "Assets/Sprites/Npc/Espantalho/MobEspantalho.prefab", 0.6f),
        ("Amazona", "Assets/Sprites/Npc/Amazona/MobAmazon.prefab", 0.6f),
        ("Harpia", "Assets/Sprites/Npc/Harpia/MobHarpia.prefab", 0.65f),
        ("Lobo", "Assets/Sprites/Npc/Lobo/MobLobo.prefab", 0.7f),
        ("Esqueleto", "Assets/Sprites/Npc/Esqueleto/MobEsqueleto.prefab", 0.6f),
        ("Zumbi", "Assets/Sprites/Npc/Zumbie/MobZumbie.prefab", 0.6f),
        ("Rato", "Assets/Sprites/Npc/Rato/MobRato.prefab", 0.6f),
        ("Aranha", "Assets/Sprites/Npc/Aranha/MobAranha.prefab", 0.7f),
        ("ChefeGoblin", "Assets/Prefabs/Characters/Goblins/BossGoblinNivel3.prefab", 0.9f),
        ("Pirata", "Assets/Prefabs/Herois/HeroiPirata.prefab", 0.6f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab", 0.55f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiroN.prefab", 0.55f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_AnimTest.prefab", 0.55f),
    };

    private static readonly (string prefab, string tipo)[] Torres =
    {
        ("Assets/Prefabs/Torres/TorreGoblinLanceira.prefab", "besta"),
        ("Assets/Prefabs/Torres/TorreGoblinFogo.prefab", "fogo"),
        ("Assets/Prefabs/Torres/TorreGoblinVeneno.prefab", "veneno"),
    };

    [MenuItem("TD/Aplicar Visual Isometrico")]
    public static void Aplicar()
    {
        ImportarSprites();
        foreach (var c in Criaturas) Editar(c.prefab, raiz => VestirCriatura(raiz, c.folha, c.raio));
        Editar(GuerreiroAnao, raiz => EscolherAlvoPelaFaccao(raiz.GetComponent<SistemaIAUnidade>()));
        Editar(GuerreiroGoblin, LigarCombate);
        Editar(Harpia, ArmarHarpia);
        Editar(PrefabCastelo, VestirCastelo);
        foreach (var t in Torres) Editar(t.prefab, raiz => VestirTorre(raiz, t.tipo));
        OrdenarProjeteisERecursos();
        AplicarNoMapa();
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] pronto");
    }

    public static void ImportarSprites()
    {
        ImportadorFolhaBlender.ImportarTudo();
        ImportadorFolhaBlender.ConfigurarTextura(Pasta + "/ChaoIsometrico.png", 32, SpriteImportMode.Single);
    }

    /// <summary>Do chão isométrico (castelo no zero) para o mundo.</summary>
    public static Vector2 NaTela(Vector2 chao)
        => CentroCastelo + new Vector2((chao.x + chao.y) * 1.5025f, (chao.y - chao.x) * 0.7513f);

    private static void Editar(string caminho, System.Action<GameObject> mudanca)
    {
        GameObject raiz = PrefabUtility.LoadPrefabContents(caminho);
        mudanca(raiz);
        PrefabUtility.SaveAsPrefabAsset(raiz, caminho);
        PrefabUtility.UnloadPrefabContents(raiz);
    }

    private static T Garantir<T>(GameObject go) where T : Component => go.TryGetComponent(out T c) ? c : go.AddComponent<T>();

    private static void VestirCriatura(GameObject raiz, string folha, float raio)
    {
        Object.DestroyImmediate(raiz.GetComponent<AnimacaoAtaqueSprite>());
        Object.DestroyImmediate(raiz.GetComponent<AnimacaoSpritePorVelocidade2D>());
        raiz.transform.localScale = Vector3.one;

        var dados = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>($"{Pasta}/{folha}Isometrico.asset");
        Garantir<AnimadorCriatura>(raiz).Configurar(dados);
        Garantir<OrdemPorProfundidade>(raiz);
        var sprite = raiz.GetComponent<SpriteRenderer>();
        sprite.sprite = dados.quadros[0];
        sprite.flipX = false;

        var colisor = raiz.GetComponent<CapsuleCollider2D>();
        colisor.direction = CapsuleDirection2D.Horizontal;
        colisor.offset = new Vector2(0f, 0.25f);
        colisor.size = new Vector2(raio * 1.85f, raio * 1.08f);
        raiz.GetComponent<MovimentoUnidade>().raioUnidade = raio;
    }

    // Arremessa de longe e não recua.
    private static void ArmarHarpia(GameObject raiz)
    {
        var so = new SerializedObject(raiz.GetComponent<MobHarpia>());
        so.FindProperty("lancaPrefab").objectReferenceValue = AssetDatabase.LoadAssetAtPath<GameObject>(Lanca);
        so.ApplyModifiedPropertiesWithoutUndo();
        var ia = raiz.GetComponent<SistemaIAUnidade>();
        ia.alcanceAtaque = 7f;
        ia.ehRanged = true;
        ia.distanciaSegurancaKite = 0f;
    }

    // O guerreiro goblin não tinha IA e ficava parado; luta com os mesmos valores do anão guerreiro.
    private static void LigarCombate(GameObject raiz)
    {
        var modelo = AssetDatabase.LoadAssetAtPath<GameObject>(GuerreiroAnao);
        var ia = Garantir<SistemaIAUnidade>(raiz);
        EditorUtility.CopySerialized(modelo.GetComponent<SistemaIAUnidade>(), ia);
        EscolherAlvoPelaFaccao(ia);
    }

    // Os guerreiros vinham com as camadas de monstro (alvo = Jogador/Castelo) e ficavam parados do lado do jogador.
    // Vazio = a IA escolhe pela facção.
    private static void EscolherAlvoPelaFaccao(SistemaIAUnidade ia)
    {
        ia.layerAlvos = 0;
        ia.layerUnidades = 0;
    }

    private static void VestirCastelo(GameObject raiz)
    {
        Dictionary<string, Sprite> s = Sprites("Castelos"), t = Sprites("Torres");
        Sprite[] Por(string tipo) => Racas.SelectMany(r => Enumerable.Range(0, VisualCastelo.Estados).Select(e => s[$"{tipo}_{r}_{e}"])).ToArray();

        raiz.transform.localScale = Vector3.one;
        raiz.GetComponent<SpriteRenderer>().sprite = s["castelo_goblin_0"];
        Garantir<VisualCastelo>(raiz).Configurar(Por("castelo"), Por("sombra"), Enumerable.Range(0, 6).Select(i => t["fogo_" + i]).ToArray());

        // Losango da muralha no chão. As unidades do jogador nascem no centro e precisam atravessar.
        var muralha = raiz.GetComponent<EdgeCollider2D>();
        muralha.points = new[] { new Vector2(9.6f, 0f), new Vector2(0f, 4.8f), new Vector2(-9.6f, 0f), new Vector2(0f, -4.8f), new Vector2(9.6f, 0f) };
        muralha.excludeLayers = LayerMask.GetMask("Jogador");
        DefinirRaio(raiz.GetComponent<CasteloController>());
    }

    // A face da muralha fica a até 6,6 unidades do centro.
    private static void DefinirRaio(CasteloController castelo)
    {
        var so = new SerializedObject(castelo);
        so.FindProperty("raioDeteccao").floatValue = 8f;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    private static void VestirTorre(GameObject raiz, string tipo)
    {
        Dictionary<string, Sprite> s = Sprites("Torres");
        raiz.transform.localScale = Vector3.one;
        raiz.GetComponent<SpriteRenderer>().sprite = s["torre_goblin_" + tipo];
        Garantir<VisualTorre>(raiz).Configurar(Racas.Select(r => s[$"torre_{r}_{tipo}"]).ToArray());
        Garantir<OrdemPorProfundidade>(raiz);
        raiz.transform.Find("PontoDisparo").localPosition = new Vector3(0f, 4f, 0f);
    }

    private static void OrdenarProjeteisERecursos()
    {
        foreach (string guid in AssetDatabase.FindAssets("t:Prefab", new[] { "Assets" }))
        {
            string caminho = AssetDatabase.GUIDToAssetPath(guid);
            string nome = Path.GetFileNameWithoutExtension(caminho);
            if (nome is "Fireball" or "Flecha" or "LancaProjetil")
                Editar(caminho, raiz =>
                {
                    raiz.GetComponentInChildren<SpriteRenderer>(true).sortingOrder = OrdemPorProfundidade.AcimaDeTudo;
                    if (nome == "LancaProjetil") raiz.transform.localScale = new Vector3(0.9f, 0.9f, 1f); // 3 unidades, na proporção nova
                });
            else if (nome is "Ouro" or "LootAdaga")
                Editar(caminho, raiz => Garantir<OrdemPorProfundidade>(raiz.GetComponentInChildren<SpriteRenderer>(true).gameObject));
        }
    }

    private static void AplicarNoMapa()
    {
        var cena = EditorSceneManager.OpenScene(Mapa, OpenSceneMode.Single);
        MontarTerreno(GameObject.Find("SpriteChao").GetComponent<SpriteRenderer>());

        var castelo = Object.FindFirstObjectByType<CasteloController>();
        castelo.transform.position = CentroCastelo;
        DefinirRaio(castelo);

        // As estradas são diagonais: cada lado gira 45 graus no sentido do relógio.
        MoverRota("Rota_Esquerda", Vector2.left);
        MoverRota("Rota_Cima", Vector2.up);
        MoverRota("Rota_Direita", Vector2.right);
        MoverRota("Rota_Baixo", Vector2.down);

        EditorSceneManager.MarkSceneDirty(cena);
        EditorSceneManager.SaveScene(cena);
    }

    private static void MoverRota(string nome, Vector2 lado)
    {
        Transform rota = GameObject.Find(nome).transform;
        float[] distancias = { 22f, 11f, 3.9f }; // começa fora da tela e termina na frente do portão
        for (int i = 0; i < distancias.Length; i++) rota.GetChild(i).position = NaTela(lado * distancias[i]);
    }

    public static void MontarTerreno(SpriteRenderer chao)
    {
        chao.sprite = AssetDatabase.LoadAssetAtPath<Sprite>(Pasta + "/ChaoIsometrico.png");
        chao.transform.localScale = Vector3.one;
        chao.transform.position = Vector3.zero;
        chao.sortingOrder = 0;

        GameObject antigos = GameObject.Find("Enfeites");
        if (antigos != null) Object.DestroyImmediate(antigos);
        Transform enfeites = new GameObject("Enfeites").transform;
        Dictionary<string, Sprite> sprites = Sprites("CenarioIsometrico");
        foreach (var p in ImportadorFolhaBlender.Ler(Pasta + "/CenarioIsometrico.json").posicoes)
        {
            var sr = new GameObject(p.nome).AddComponent<SpriteRenderer>();
            sr.transform.SetParent(enfeites);
            sr.transform.position = new Vector2(p.x, p.y);
            sr.sharedMaterial = chao.sharedMaterial;
            sr.sprite = sprites[p.nome];
            sr.sortingOrder = OrdemPorProfundidade.Calcular(p.y);
        }
    }

    private static Dictionary<string, Sprite> Sprites(string folha)
        => AssetDatabase.LoadAllAssetsAtPath($"{Pasta}/{folha}.png").OfType<Sprite>().ToDictionary(x => x.name);

    public static void Preencher(SerializedProperty lista, Object[] itens)
    {
        lista.arraySize = itens.Length;
        for (int i = 0; i < itens.Length; i++) lista.GetArrayElementAtIndex(i).objectReferenceValue = itens[i];
    }
}
#endif
