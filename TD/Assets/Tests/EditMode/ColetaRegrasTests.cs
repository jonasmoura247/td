using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

public class ColetaRegrasTests
{
    [TestCase(1, 1, 10)]
    [TestCase(2, 5, 15)]
    public void Should_DrawEveryValue_OfTheLevel(int nivel, int min, int max)
    {
        int[] vistos = Enumerable.Range(0, 5000).Select(_ => ColetaRegras.Sortear(nivel)).Distinct().OrderBy(v => v).ToArray();
        CollectionAssert.AreEqual(Enumerable.Range(min, max - min + 1), vistos);
    }

    [TestCase("Assets/Sprites/Racas/Humanos/HumanoArqueiro.prefab", 5)]
    [TestCase("Assets/Resources/Trabalhadores/HumanoMineiro/HumanoMineiro.prefab", 0)]
    [TestCase("Assets/Resources/Trabalhadores/AnaoLenhador/AnaoLenhador.prefab", 0)]
    public void Should_CostWood_OnlyForSpearAndBow(string prefab, int madeira)
    {
        var p = AssetDatabase.LoadAssetAtPath<GameObject>(prefab);
        Assert.IsNotNull(p, prefab);
        Assert.AreEqual(madeira, ColetaRegras.MadeiraPara(p));
    }

    [Test]
    public void Should_HaveEveryDrawing_InEveryWorld([Values("natural", "gelo", "magma", "deserto", "sombria")] string mundo)
    {
        string folha = "Recursos/" + mundo;
        Assert.AreEqual(10, FolhaDeSprites.Quadros(folha, "arvore").Length);
        foreach (string nome in new[] { "toco", "lenha", "mina_goblin", "mina_humano", "mina_elfo", "mina_anao" }) Assert.IsNotNull(FolhaDeSprites.Um(folha, nome), nome);
    }
}
