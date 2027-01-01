using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>Cadastra no Mapa_1 as tropas de cada raça, os monstros do mais fraco ao mais forte e os chefes. Pode rodar de novo.</summary>
public static class AplicarOndas
{
    private const string Mapa = "Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", P = "Prefabs/Characters/", S = "Sprites/Racas/", N = "Sprites/Npc/";

    private static readonly string[][] Tropas =
    {
        new[] { P + "Goblins/GoblinGuerreiro_Prefab", P + "Goblins/GoblinLanceiro", P + "Goblins/GoblinFeiticeiro" },
        new[] { P + "Humanos/HumanoGuerreiro", S + "Humanos/HumanoArqueiro", S + "Humanos/HumanoFeiticeira" },
        new[] { P + "Elfos/ElfoMago", S + "Elfos/ElfoAssassinoAliado" },
        new[] { P + "Anoes/AnaoGuerreiro", P + "Anoes/AnaoBucaneiro", P + "Anoes/AnaoMago" }
    };

    private static readonly string[][] Femininas =
    {
        new[] { P + "Goblins/GoblinGuerreiroFeminina", P + "Goblins/GoblinLanceiroFeminina", P + "Goblins/GoblinFeiticeiroFeminina" },
        new[] { P + "Humanos/HumanoGuerreiroFeminina", S + "Humanos/HumanoArqueiroFeminina", S + "Humanos/HumanoFeiticeiraFeminina" },
        new[] { P + "Elfos/ElfoMagoFeminina", S + "Elfos/ElfoAssassinoFemininaAliado" },
        new[] { P + "Anoes/AnaoGuerreiroFeminina", P + "Anoes/AnaoBucaneiroFeminina", P + "Anoes/AnaoMagoFeminina" }
    };

    private static readonly string[] Monstros =
    {
        N + "Rato/MobRato", N + "Formiga/MobFormiga", N + "Aranha/MobAranha", N + "Lobo/MobLobo", N + "Tigre/MobTigre", N + "Harpia/MobHarpia",
        N + "Esqueleto/MobEsqueleto", N + "Amazona/MobAmazon", N + "Fada/MobFada", N + "Espantalho/MobEspantalho", N + "Zumbie/MobZumbie", N + "Orc/MobOrc"
    };

    private static readonly string[] Chefes = { N + "Ogro/MobOgre", N + "Minotauro/MobMinotauro", N + "GolemDePedra/MobGolemPedra" };

    [MenuItem("TD/Aplicar Ondas")]
    public static void Aplicar()
    {
        AplicarVisualIsometrico.CriarFada();
        AplicarVisualIsometrico.CriarNovas();
        var cena = EditorSceneManager.OpenScene(Mapa, OpenSceneMode.Single);
        var so = new SerializedObject(cena.GetRootGameObjects().SelectMany(r => r.GetComponentsInChildren<WaveManager>(true)).First());
        so.FindProperty("configuracoesWaves").arraySize = 0; // vale a tabela do projeto: 5, 7, 10, 15, 15, 20, 25, 30
        so.FindProperty("intervaloEntreSpawns").floatValue = 0.8f;
        Preencher(so.FindProperty("monstros"), Monstros.Concat(AplicarVisualIsometrico.Novas.Select(c => $"{N}{c.folha}/Mob{c.folha}")).ToArray()); // quem é chefe em qual fase está na ComposicaoDaOnda
        Preencher(so.FindProperty("chefesMonstros"), Chefes);
        SerializedProperty racas = so.FindProperty("configuracoesRacas");
        racas.arraySize = Tropas.Length;
        for (int i = 0; i < Tropas.Length; i++)
        {
            SerializedProperty r = racas.GetArrayElementAtIndex(i);
            r.FindPropertyRelative("raca").enumValueIndex = i;
            Preencher(r.FindPropertyRelative("prefabs"), Tropas[i]);
            Preencher(r.FindPropertyRelative("prefabsFemininos"), Femininas[i]);
            r.FindPropertyRelative("bossPrefab").objectReferenceValue = Carregar($"{N}{ComposicaoDaOnda.ChefesDeRaca[i]}/Mob{ComposicaoDaOnda.ChefesDeRaca[i]}");
        }
        so.ApplyModifiedPropertiesWithoutUndo();
        EditorSceneManager.MarkSceneDirty(cena);
        EditorSceneManager.SaveScene(cena);
        Debug.Log("[AplicarOndas] ok");
    }

    private static void Preencher(SerializedProperty lista, string[] caminhos)
    {
        lista.arraySize = caminhos.Length;
        for (int i = 0; i < caminhos.Length; i++) lista.GetArrayElementAtIndex(i).objectReferenceValue = Carregar(caminhos[i]);
    }

    private static GameObject Carregar(string caminho) =>
        AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/{caminho}.prefab") ?? throw new System.IO.FileNotFoundException(caminho);
}
