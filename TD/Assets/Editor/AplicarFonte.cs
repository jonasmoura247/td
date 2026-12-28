using System.IO;
using System.Linq;
using System.Text.RegularExpressions;
using TMPro;
using UnityEditor;
using UnityEngine;
using UnityEngine.TextCore.LowLevel;

/// <summary>Cria a versão TextMeshPro da Jersey 10 e troca todas as fontes das cenas e prefabs por ela. Pode rodar de novo.</summary>
public static class AplicarFonte
{
    private const string Pasta = "Assets/Resources/Hud/Fonte/", Asset = Pasta + "Jersey10 SDF.asset", Contorno = Pasta + "Jersey10 SDF - Contorno.mat";
    private const string Tmp = "Assets/TextMesh Pro/Resources/";
    // Letras do português e pontuação; o que a fonte não tem (setas, estrela) sai da Liberation.
    private const string Letras = "áàâãäéèêëíìîïóòôõöúùûüçñÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇÑºª°–—…•×“”‘’´`¡¿§";

    [MenuItem("TD/Visual/Aplicar fonte do jogo")]
    public static void Aplicar()
    {
        TMP_FontAsset fonte = AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(Asset);
        if (fonte == null) fonte = Criar();

        string idFonte = AssetDatabase.AssetPathToGUID(Asset), idContorno = AssetDatabase.AssetPathToGUID(Contorno), idTtf = AssetDatabase.AssetPathToGUID(Pasta + "Jersey10.ttf");
        AssetDatabase.TryGetGUIDAndLocalFileIdentifier(fonte.material, out _, out long material);
        string[] antigas = AssetDatabase.FindAssets("t:TMP_FontAsset").Where(g => g != idFonte).ToArray();
        string contornoAntigo = AssetDatabase.AssetPathToGUID(Tmp + "Fonts & Materials/LiberationSans SDF - Outline.mat");
        int trocados = 0;
        foreach (string caminho in AssetDatabase.FindAssets("t:Scene t:Prefab", new[] { "Assets" }).Select(AssetDatabase.GUIDToAssetPath).Append(Tmp + "TMP Settings.asset").Distinct())
        {
            string antes = File.ReadAllText(caminho), depois = antes;
            foreach (string id in antigas)
            {
                depois = Regex.Replace(depois, $@"(m_fontAsset|m_defaultFontAsset): \{{fileID: 11400000, guid: {id}", $"$1: {{fileID: 11400000, guid: {idFonte}");
                depois = Regex.Replace(depois, $@"m_sharedMaterial: \{{fileID: -?\d+, guid: {id}", $"m_sharedMaterial: {{fileID: {material}, guid: {idFonte}");
            }
            depois = depois.Replace($"m_sharedMaterial: {{fileID: 2100000, guid: {contornoAntigo}", $"m_sharedMaterial: {{fileID: 2100000, guid: {idContorno}");
            depois = Regex.Replace(depois, @"m_Font: \{fileID: 10102, guid: 0000000000000000[ef]000000000000000, type: 0\}", $"m_Font: {{fileID: 12800000, guid: {idTtf}, type: 3}}");
            if (depois == antes) continue;
            File.WriteAllText(caminho, depois);
            trocados++;
        }
        AssetDatabase.Refresh();
        Debug.Log($"[AplicarFonte] ok, {trocados} arquivos");
    }

    private static TMP_FontAsset Criar()
    {
        var ttf = AssetDatabase.LoadAssetAtPath<Font>(Pasta + "Jersey10.ttf");
        TMP_FontAsset f = TMP_FontAsset.CreateFontAsset(ttf, 80, 8, GlyphRenderMode.SDFAA, 1024, 1024);
        f.name = "Jersey10 SDF";
        f.TryAddCharacters(new string(Enumerable.Range(32, 95).Select(i => (char)i).ToArray()) + Letras, out string faltam);
        if (!string.IsNullOrEmpty(faltam)) Debug.LogError("[AplicarFonte] faltam letras: " + faltam);
        f.atlasPopulationMode = AtlasPopulationMode.Static;
        f.fallbackFontAssetTable = new System.Collections.Generic.List<TMP_FontAsset> { AssetDatabase.LoadAssetAtPath<TMP_FontAsset>(Tmp + "Fonts & Materials/LiberationSans SDF.asset") };
        AssetDatabase.CreateAsset(f, Asset);
        f.atlasTexture.name = "Jersey10 Atlas";
        f.material.name = "Jersey10 Material";
        AssetDatabase.AddObjectToAsset(f.atlasTexture, f);
        AssetDatabase.AddObjectToAsset(f.material, f);

        var contorno = new Material(f.material);
        contorno.SetFloat("_OutlineWidth", 0.2f);
        contorno.SetColor("_OutlineColor", new Color32(32, 24, 15, 255));
        contorno.EnableKeyword("OUTLINE_ON");
        AssetDatabase.CreateAsset(contorno, Contorno);
        AssetDatabase.SaveAssets();
        return f;
    }
}
