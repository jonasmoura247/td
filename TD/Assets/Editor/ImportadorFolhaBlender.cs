#if UNITY_EDITOR
using System;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.U2D.Sprites;
using UnityEngine;

/// <summary>
/// Lê os pares folha .png + .json exportados do Blender, recorta os sprites com o pivô no pé
/// e, se o json tiver ações, cria o DadosAnimacaoCriatura ao lado.
/// </summary>
public static class ImportadorFolhaBlender
{
    public const string Pasta = "Assets/Sprites/Isometrico";

    [Serializable] public class Recorte { public string nome; public int x, y, w, h; public float pivoX, pivoY; }
    [Serializable] public class Posicao { public string nome; public float x, y, pe; }
    [Serializable]
    public class Folha
    {
        public int pixelsPorUnidade;
        public Recorte[] sprites;
        public Posicao[] posicoes, rota, rotaB, rotaC, rotaD, rotaE, rotaF, rio, lago, lago2, lago3, penhasco, ponte, fogos;
        public string[] lados;
        public int quadrosPorDirecao, quadroDoGolpe;
        public float velocidadeDoPasso;
        public DadosAnimacaoCriatura.Acao[] acoes;
    }
    /// <summary>Unity -executeMethod ImportadorFolhaBlender.PeloTerminal -folhas ElfoMineiroIsometrico,OrcIsometrico</summary>
    public static void PeloTerminal()
    {
        AssetDatabase.Refresh();
        string[] args = Environment.GetCommandLineArgs();
        foreach (string folha in args[Array.IndexOf(args, "-folhas") + 1].Split(',')) Importar($"{Pasta}/{folha}.json");
        AssetDatabase.SaveAssets();
    }


    [MenuItem("TD/Importar Folhas do Blender")]
    public static void ImportarTudo()
    {
        AssetDatabase.Refresh();
        int n = 0;
        foreach (string json in Directory.GetFiles(Pasta, "*.json"))
        {
            Importar(json.Replace('\\', '/'));
            if (++n % 8 == 0) EditorUtility.UnloadUnusedAssetsImmediate(); // sem isto, a memória só sobe
        }
        AssetDatabase.SaveAssets();
    }

    public static Folha Ler(string json) => JsonUtility.FromJson<Folha>(File.ReadAllText(json));

    public static void Importar(string json)
    {
        Folha folha = Ler(json);
        string png = Path.ChangeExtension(json, ".png");
        ConfigurarTextura(png, folha.pixelsPorUnidade, SpriteImportMode.Multiple);
        Recortar(png, folha);

        if (json.EndsWith("Danca.json"))
        {
            var dono = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>(json.Replace("Danca.json", "Isometrico.asset"));
            Sprite[] passos = AssetDatabase.LoadAllAssetsAtPath(png).OfType<Sprite>().ToArray();
            dono.danca = folha.sprites.Select(r => passos.First(s => s.name == r.nome)).ToArray();
            EditorUtility.SetDirty(dono);
            return;
        }

        if (folha.acoes == null || folha.acoes.Length == 0) return;

        var porNome = AssetDatabase.LoadAllAssetsAtPath(png).OfType<Sprite>().ToDictionary(s => s.name);
        string caminho = Path.ChangeExtension(json, ".asset");
        var dados = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>(caminho);
        if (dados == null)
        {
            dados = ScriptableObject.CreateInstance<DadosAnimacaoCriatura>();
            AssetDatabase.CreateAsset(dados, caminho);
        }
        Sprite[] Parte(string comeco) => folha.sprites.Where(r => r.nome.StartsWith(comeco)).Select(r => porNome[r.nome]).ToArray();
        Sprite[] danca = Parte("danca");
        dados.duasMaos = Parte("maos");
        dados.quadros = folha.sprites.Where(r => !r.nome.StartsWith("danca") && !r.nome.StartsWith("maos")).Select(r => porNome[r.nome]).ToArray();
        if (danca.Length > 0) dados.danca = danca;
        dados.quadrosPorDirecao = folha.quadrosPorDirecao;
        dados.quadroDoGolpe = folha.quadroDoGolpe;
        dados.velocidadeDoPasso = folha.velocidadeDoPasso;
        dados.acoes = folha.acoes;
        EditorUtility.SetDirty(dados);
        Debug.Log($"[ImportadorFolhaBlender] {caminho}: {dados.quadros.Length} quadros");
    }

    /// <summary>O herói em camadas: corpo (recortado, com as ações) e um desenho do mesmo tamanho para cada arma e cabeça.</summary>
    [MenuItem("TD/Importar Heróis em Camadas")]
    public static void ImportarHerois()
    {
        AssetDatabase.Refresh();
        if (File.Exists("Assets/Resources/Herois/itens.json")) Importar("Assets/Resources/Herois/itens.json");
        foreach (string pasta in Directory.GetDirectories("Assets/Resources/Herois"))
            foreach (string png in Directory.GetFiles(pasta, "*.png").Select(p => p.Replace('\\', '/')))
            {
                bool corpo = Path.GetFileName(png) == "corpo.png";
                if (corpo) Importar(Path.ChangeExtension(png, ".json"));
                else ConfigurarTextura(png, 32, SpriteImportMode.Single);
                var importador = (TextureImporter)AssetImporter.GetAtPath(png);
                (importador.isReadable, importador.mipmapEnabled) = (true, corpo); // a mistura é feita na memória
                importador.SaveAndReimport();
            }
        AssetDatabase.SaveAssets();
    }

    public static void ConfigurarTextura(string png, int pixelsPorUnidade, SpriteImportMode modo)
    {
        var importador = (TextureImporter)AssetImporter.GetAtPath(png);
        importador.textureShape = TextureImporterShape.Texture2D; // meta só com o guid nasce como cubo
        importador.textureType = TextureImporterType.Sprite;
        importador.spriteImportMode = modo;
        importador.spritePixelsPerUnit = pixelsPorUnidade;
        importador.filterMode = FilterMode.Point;
        importador.textureCompression = TextureImporterCompression.Uncompressed;
        importador.mipmapEnabled = true; // câmera longe: a versão menor da arte, já com a média dos pixels, em vez de pular pixels
        importador.mipMapBias = -0.25f;  // só troca perto da metade do tamanho; tela um pouco menor que 1080 continua nítida
        importador.maxTextureSize = 4096;
        var ajustes = new TextureImporterSettings();
        importador.ReadTextureSettings(ajustes);
        ajustes.spriteMeshType = SpriteMeshType.FullRect;
        ajustes.spriteGenerateFallbackPhysicsShape = false;
        importador.SetTextureSettings(ajustes);
        importador.SaveAndReimport();
    }

    private static void Recortar(string png, Folha folha)
    {
        AssetImporter importador = AssetImporter.GetAtPath(png);
        ((TextureImporter)importador).GetSourceTextureWidthAndHeight(out _, out int altura);
        var fabrica = new SpriteDataProviderFactories();
        fabrica.Init();
        ISpriteEditorDataProvider provedor = fabrica.GetSpriteEditorDataProviderFromObject(importador);
        provedor.InitSpriteEditorDataProvider();

        // Reaproveita o id de quem já existe: reimportar não quebra prefabs.
        var ids = provedor.GetSpriteRects().ToDictionary(r => r.name, r => r.spriteID);
        SpriteRect[] rects = folha.sprites.Select(r => new SpriteRect
        {
            name = r.nome,
            spriteID = ids.TryGetValue(r.nome, out GUID id) ? id : GUID.Generate(),
            rect = new Rect(r.x, altura - r.y - r.h, r.w, r.h),
            alignment = SpriteAlignment.Custom,
            pivot = new Vector2(r.pivoX / r.w, 1f - r.pivoY / r.h)
        }).ToArray();
        provedor.SetSpriteRects(rects);
        provedor.GetDataProvider<ISpriteNameFileIdDataProvider>()
            .SetNameFileIdPairs(rects.Select(r => new SpriteNameFileIdPair(r.name, r.spriteID)));
        provedor.Apply();
        importador.SaveAndReimport();
    }
}
#endif
