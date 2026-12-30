using System.IO;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

/// <summary>Protege os preços das torres, a arte das 12 armas nos 4 níveis, os efeitos e a fonte única do jogo.</summary>
public class TorresTests
{
    [Test]
    public void Should_ChargeMoreEachLevel_AndStopAtMaximum()
    {
        int antes = 0;
        for (int n = 0; n < TorreEconomia.NivelMaximo; n++)
        {
            int custo = TorreEconomia.CustoDaMelhoria(60, n);
            Assert.Greater(custo, antes);
            Assert.AreEqual(0, custo % 5);
            antes = custo;
        }
        Assert.AreEqual(0, TorreEconomia.CustoDaMelhoria(60, TorreEconomia.NivelMaximo));
    }

    [Test]
    public void Should_SellForLessThanSpent([Values(60, 80, 90)] int custo, [Values(0, 1, 2, 3)] int nivel)
    {
        int gasto = custo + Enumerable.Range(0, nivel).Sum(n => TorreEconomia.CustoDaMelhoria(custo, n));
        Assert.That(TorreEconomia.ValorDeVenda(custo, nivel), Is.InRange(1, gasto - 1));
    }

    [Test]
    public void Should_HaveEveryWeapon_InAllDirectionsAndLevels([Values] TipoRaca raca)
    {
        string folha = "Torres/" + raca.ToString().ToLowerInvariant();
        var bocas = Resources.Load<TextAsset>(folha).text;
        foreach (string tipo in TorresDaRaca.De(raca).Select(t => t.ToString().ToLowerInvariant()))
            for (int nivel = 0; nivel <= TorreEconomia.NivelMaximo; nivel++)
            {
                Assert.IsNotNull(FolhaDeSprites.Um(folha, $"corpo_{tipo}_{nivel}"));
                StringAssert.Contains($"\"nome\":\"{tipo}_{nivel}\"", bocas);
                for (int d = 0; d < VisualTorre.Direcoes; d++)
                    for (int q = 0; q < (tipo == "besta" ? 2 : 3); q++)
                        Assert.IsNotNull(FolhaDeSprites.Um(folha, $"arma_{tipo}_{nivel}_d{d:00}_q{q}"), $"{raca} {tipo} {nivel} {d} {q}");
            }
    }

    [Test]
    public void Should_HaveShots_OfElementTowers()
    {
        for (int d = 0; d < VisualTorre.Direcoes; d++)
            foreach (string tiro in new[] { "gelo", "oleo" })
                for (int q = 0; q < 2; q++) Assert.IsNotNull(FolhaDeSprites.Um(FolhaDeSprites.Tiros, $"{tiro}_d{d:00}_q{q:00}"));
        foreach (string nome in new[] { "vento", "poca", "splash" }) Assert.IsNotEmpty(FolhaDeSprites.Quadros(FolhaDeSprites.Tiros, nome), nome);
        foreach (string nome in new[] { "raio", "estalo" }) Assert.IsNotEmpty(FolhaDeSprites.Quadros(FolhaDeSprites.Elementos, nome), nome);
        Assert.IsNotEmpty(FolhaDeSprites.Quadros(FolhaDeSprites.Impacto, "jorra_gelo"));
    }

    [Test]
    public void Should_HaveEveryEffect_AndShots()
    {
        foreach (string nome in new[] { "fogo", "chama", "queima", "golpe", "tox", "combo", "gas", "luzfora", "luzdentro", "marcafica", "marcasome" })
            Assert.IsNotEmpty(FolhaDeSprites.Quadros(FolhaDeSprites.Efeitos, nome), nome);
        for (int d = 0; d < VisualTorre.Direcoes; d++)
        {
            foreach (string dardo in new[] { "goblin", "humano", "elfo" }) Assert.IsNotNull(FolhaDeSprites.Um(FolhaDeSprites.Efeitos, $"dardo_{dardo}_d{d:00}_q0"));
            for (int q = 0; q < 4; q++) Assert.IsNotNull(FolhaDeSprites.Um(FolhaDeSprites.Efeitos, $"fogo_d{d:00}_q{q}"));
            for (int q = 0; q < 2; q++) Assert.IsNotNull(FolhaDeSprites.Um(FolhaDeSprites.Efeitos, $"veneno_d{d:00}_q{q}"));
        }
        Assert.IsNotNull(FolhaDeSprites.Um(FolhaDeSprites.Efeitos, "bala_d00_q0"));
        Assert.IsTrue(File.ReadAllText("Assets/Resources/Efeitos/LICENCA-pixelfx.txt").Contains("MIT License"));
    }

    [Test]
    public void Should_BeSharp_WithoutSemiTransparentPixels()
    {
        foreach (string png in Directory.GetFiles("Assets/Resources/Torres", "*.png").Append("Assets/Resources/Efeitos/efeitos.png"))
        {
            Assert.AreEqual(FilterMode.Point, ((TextureImporter)AssetImporter.GetAtPath(png.Replace('\\', '/'))).filterMode);
            var t = new Texture2D(2, 2);
            t.LoadImage(File.ReadAllBytes(png));
            Assert.IsTrue(t.GetPixels32().All(p => p.a == 0 || p.a == 255), png);
            Object.DestroyImmediate(t);
        }
    }

    [Test]
    public void Should_ShowBiggerNumbers_ForCriticalAndWeakness()
    {
        var normal = PedidoDanoFlutuante.Criar(10, TipoDanoCombate.Fisico);
        PedidoDanoFlutuante fraco = normal, resistiu = normal;
        (fraco.Armadura, resistiu.Armadura) = (1, -1);
        Assert.Greater(ServicoDanoFlutuante.Tamanho(PedidoDanoFlutuante.Criar(10, TipoDanoCombate.Fisico, true)), ServicoDanoFlutuante.Tamanho(fraco));
        Assert.Greater(ServicoDanoFlutuante.Tamanho(fraco), ServicoDanoFlutuante.Tamanho(normal));
        Assert.Greater(ServicoDanoFlutuante.Tamanho(normal), ServicoDanoFlutuante.Tamanho(resistiu));
    }

    [Test]
    public void Should_UseOneFont_InEveryScreen()
    {
        string certa = AssetDatabase.AssetPathToGUID("Assets/Resources/Hud/Fonte/Jersey10 SDF.asset");
        Assert.IsNotEmpty(certa);
        string[] outras = AssetDatabase.FindAssets("t:TMP_FontAsset").Where(g => g != certa).ToArray();
        foreach (string caminho in AssetDatabase.FindAssets("t:Scene t:Prefab", new[] { "Assets" }).Select(AssetDatabase.GUIDToAssetPath))
        {
            string texto = File.ReadAllText(caminho);
            foreach (string id in outras) Assert.IsFalse(texto.Contains("m_fontAsset: {fileID: 11400000, guid: " + id), caminho);
            Assert.IsFalse(texto.Contains("m_Font: {fileID: 10102"), caminho);
        }
    }

    [Test]
    public void Should_PreferChosenKind_AndFallBackToFirst()
    {
        var alvos = Enumerable.Range(0, 5).Select(i => new GameObject("alvo" + i).transform).ToArray();
        // O 0 é o mais avançado. 2 e 3 voam, 4 é chefe, ninguém ataca de longe.
        CandidatoAlvo[] Todos() => alvos.Select((a, i) => new CandidatoAlvo { pontoAcerto = a, distanciaRestanteTrajeto = 10 + i, voa = i == 2 || i == 3, chefe = i == 4 }).ToArray();
        Transform Escolhe(PrioridadeAlvoTorre p) => EstrategiaAlvoFactory.Criar(p).SelecionarAlvo(null, Todos(), 5);
        Assert.AreEqual(alvos[2], Escolhe(PrioridadeAlvoTorre.Voadores), "o voador mais avançado");
        Assert.AreEqual(alvos[4], Escolhe(PrioridadeAlvoTorre.Chefes));
        Assert.AreEqual(alvos[0], Escolhe(PrioridadeAlvoTorre.DeLonge), "sem nenhum do tipo, vale o primeiro");
        foreach (Transform a in alvos) Object.DestroyImmediate(a.gameObject);
    }
}
