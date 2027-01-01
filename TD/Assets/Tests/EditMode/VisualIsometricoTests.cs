using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;

/// <summary>Protege as contas do visual isométrico e a importação da folha do Orc.</summary>
public class VisualIsometricoTests
{
    [Test]
    public void Should_FitEveryCreature_InsideBestiaryFrame()
    {
        string[][] linhas = System.IO.File.ReadAllLines("Assets/Resources/Menus/cria.txt").Select(l => l.Split(' ')).Where(l => l[0].EndsWith("_0")).ToArray();
        Assert.Greater(linhas.Length, 70);
        foreach (string[] l in linhas)
        {
            float altura = float.Parse(l[6], System.Globalization.CultureInfo.InvariantCulture);
            Assert.LessOrEqual(altura * MenuLobby.EscalaNoQuadro(altura), 268f, l[0]);
        }
    }

    [TestCase(2, -1, 0)] [TestCase(1, 0, 1)] [TestCase(2, 1, 2)] [TestCase(0, 1, 3)]
    [TestCase(-2, 1, 4)] [TestCase(-1, 0, 5)] [TestCase(-2, -1, 6)] [TestCase(0, -1, 7)]
    public void Should_PickDirection_FromScreenVector(float x, float y, int esperada)
    {
        for (int atual = 0; atual < DirecaoIsometrica.Total; atual++)
            Assert.AreEqual(esperada, DirecaoIsometrica.De(new Vector2(x, y), atual));
    }

    [TestCase(2, -1, 0)] [TestCase(1, 0, 1)] [TestCase(2, 1, 2)] [TestCase(0, 1, 3)]
    [TestCase(-2, 1, 4)] [TestCase(-1, 0, 5)] [TestCase(-2, -1, 6)] [TestCase(0, -1, 7)]
    public void Should_KnowFrontFromBack(float x, float y, int direcao)
    {
        Assert.AreEqual(1f, DirecaoIsometrica.NaFrente(direcao, new Vector2(x, y)), 0.001f);
        Assert.AreEqual(-1f, DirecaoIsometrica.NaFrente(direcao, new Vector2(-x, -y)), 0.001f);
        Assert.AreEqual(0.707f, DirecaoIsometrica.NaFrente((direcao + 1) % 8, new Vector2(x, y)), 0.01f);
    }

    [Test]
    public void Should_KeepDirection_WhenStopped() => Assert.AreEqual(5, DirecaoIsometrica.De(Vector2.zero, 5));

    [Test]
    public void Should_NotFlicker_BetweenNeighbours()
    {
        // 25 graus: passou da metade da fatia (22,5), mas ainda dentro da folga.
        float a = 25f * Mathf.Deg2Rad;
        var v = new Vector2(Mathf.Sin(a) + Mathf.Cos(a), (Mathf.Sin(a) - Mathf.Cos(a)) / 2f);
        Assert.AreEqual(0, DirecaoIsometrica.De(v, 0));
        Assert.AreEqual(1, DirecaoIsometrica.De(v, 1));
    }

    [Test]
    public void Should_DrawLowerObjects_InFront()
        => Assert.Greater(OrdemPorProfundidade.Calcular(-3f), OrdemPorProfundidade.Calcular(-2.9f));

    [Test]
    public void Should_LoopWalk_And_HoldLastFrame_OfAttackAndDeath()
    {
        DadosAnimacaoCriatura d = Orc();
        Assert.AreEqual(d.Indice(AcaoCriatura.Andar, 2, 0f), d.Indice(AcaoCriatura.Andar, 2, d.Obter(AcaoCriatura.Andar).Duracao + 0.001f));
        Assert.AreEqual(2 * 36 + 23, d.Indice(AcaoCriatura.Atacar, 2, 99f));
        Assert.AreEqual(7 * 36 + 35, d.Indice(AcaoCriatura.Morrer, 7, 99f));
    }

    [Test]
    public void Should_ImportAllOrcFrames_WithFootPivot()
    {
        DadosAnimacaoCriatura d = Orc();
        Assert.AreEqual(288, d.quadros.Length);
        Assert.IsTrue(d.quadros.All(q => q != null));
        Assert.AreEqual(288, d.quadros.Distinct().Count());
        for (int i = 0; i < d.quadros.Length; i++)
        {
            if (i % 36 >= 14) continue; // so parado e correr
            Sprite q = d.quadros[i];
            float pulinho = i % 36 < 6 ? 0f : -4f; // parado pisa no chao; correndo, a passada tira os pes do chao
            Assert.AreEqual(32f, q.pixelsPerUnit);
            Assert.That(q.pivot.y, Is.InRange(pulinho - 0.01f, q.rect.height * 0.35f), q.name + ": pivo no pe; so a arma pode passar abaixo dele");
            Assert.That(q.pivot.x, Is.InRange(0f, q.rect.width), q.name);
        }
        Assert.That(d.quadroDoGolpe, Is.InRange(1, d.Obter(AcaoCriatura.Atacar).quantidade - 1));
    }

    // ── CRIATURAS, CASTELOS E TORRES ──────────────────────────────────────────

    private static readonly string[] Folhas =
    {
        "Orc", "Ogro", "Tigre", "Minotauro", "Golem", "Formiga", "Espantalho", "Amazona", "Harpia", "Fada",
        "Pirata", "ChefeGoblin", "Lobo", "Esqueleto", "Zumbi", "Rato", "Aranha",
        "Goblin", "GoblinFeminina", "GoblinFeiticeiro", "GoblinFeiticeiroFeminina", "GoblinLanceiro", "GoblinLanceiroFeminina",
        "AnaoGuerreiro", "AnaoGuerreiroFeminina",
        "AnaoMago", "AnaoMagoFeminina", "AnaoBucaneiro", "AnaoBucaneiroFeminina",
        "ElfoMago", "ElfoMagoFeminina", "ElfoAssassino", "ElfoAssassinoFeminina",
        "HumanoGuerreiro", "HumanoGuerreiroFeminina",
        "HumanoArqueiro", "HumanoArqueiroFeminina", "HumanoFeiticeiro", "HumanoFeiticeiroFeminina"
    };

    [Test]
    public void Should_ImportEveryCreature_WithAllFrames([ValueSource(nameof(Folhas))] string folha)
    {
        var d = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>($"Assets/Sprites/Isometrico/{folha}Isometrico.asset");
        Assert.IsNotNull(d);
        Assert.AreEqual(36, d.quadrosPorDirecao);
        Assert.AreEqual(288, d.quadros.Distinct().Count(q => q != null));
        Assert.AreEqual(4, d.acoes.Length);
    }

    private static string[] Trabalhadores => (from raca in new[] { "Humano", "Goblin", "Elfo", "Anao" } from trabalho in new[] { "Mineiro", "Lenhador" }
        from versao in raca is "Humano" or "Anao" ? new[] { "", "Feminina", "Negro", "NegroFeminina" } : new[] { "", "Feminina" } select raca + trabalho + versao).ToArray();

    [Test]
    public void Should_HaveEveryWorker_WithLoadFrames([ValueSource(nameof(Trabalhadores))] string folha)
    {
        bool lenhador = folha.Contains("Lenhador");
        string trabalho = lenhador ? "Lenhador" : "Mineiro", raca = folha[..folha.IndexOf(trabalho)];
        var p = Resources.Load<GameObject>($"Trabalhadores/{raca}{trabalho}/{folha}");
        Assert.IsNotNull(p);
        var d = (DadosAnimacaoCriatura)new SerializedObject(p.GetComponent<AnimadorCriatura>()).FindProperty("dados").objectReferenceValue;
        Assert.AreEqual(folha + "Isometrico", d.name);
        Assert.AreEqual((51, 7), (d.quadrosPorDirecao, d.acoes.Length));
        Assert.AreEqual(408, d.quadros.Distinct().Count(q => q != null));
        Assert.AreEqual(d.Indice(AcaoCriatura.Carregar, 2, 0f), d.Indice(AcaoCriatura.Carregar, 2, d.Obter(AcaoCriatura.Carregar).Duracao + 0.001f), "carregar repete");
        Assert.AreEqual(2 * 51 + 49, d.Indice(AcaoCriatura.Largar, 2, 99f), "largar segura o fim");
        Assert.AreEqual(2 * 51 + 50, d.Indice(AcaoCriatura.Carga, 2, 99f));
        Assert.AreEqual(lenhador ? MineiroAliadoController.Trabalho.Madeira : MineiroAliadoController.Trabalho.Ouro, p.GetComponent<MineiroAliadoController>().Fazendo);
        UnidadeIdentidadeResolver.ObterOuInferir(p.GetComponent<UnidadeController>(), out TipoRaca dona, out UnidadeSubtipo classe);
        Assert.AreEqual((raca, UnidadeSubtipo.Mineiro), (dona.ToString(), classe));
        Assert.AreEqual(Vector3.one, p.transform.localScale);
        Assert.AreEqual(1, p.GetComponents<Collider2D>().Length);
        foreach (int lado in new[] { 41, 46 }) Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{TelaPixel.SimboloDe(folha)}_{lado}"), "simbolo");
    }

    /// <summary>A compra sorteia entre estas: homem e mulher, e a versão negra só em humanos e anões.</summary>
    [Test]
    public void Should_OfferEveryVersion_OfWorker([Values] TipoRaca raca, [Values("Mineiro", "Lenhador")] string trabalho)
    {
        string[] cores = raca is TipoRaca.Humano or TipoRaca.Anao ? new[] { "", "Feminina", "Negro", "NegroFeminina" } : new[] { "", "Feminina" };
        CollectionAssert.AreEquivalent(cores.Select(c => raca + trabalho + c), BotaoUnidadesMineiroHumanoController.Versoes(raca + trabalho).Select(p => p.name));
    }

    private static string[] QuemDanca => Folhas.Where(f => TabelaDeRacas.Any(f.StartsWith)).Concat(Trabalhadores).ToArray();
    private static readonly string[] TabelaDeRacas = { "Humano", "Goblin", "Elfo", "Anao" };

    [Test]
    public void Should_HaveVictoryDance([ValueSource(nameof(QuemDanca))] string folha)
    {
        var d = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>($"Assets/Sprites/Isometrico/{folha}Isometrico.asset");
        Assert.AreEqual(12, d.danca.Distinct().Count(q => q != null));
        StringAssert.EndsWith($"/{folha}Danca.png", AssetDatabase.GetAssetPath(d.danca[0]));
        Assert.AreEqual(32f, d.danca[0].pixelsPerUnit);
        Assert.AreEqual(d.danca[1], d.Danca(d.tempoDaDanca * 13.5f), "repete");
        foreach (Sprite q in d.danca) Assert.That(q.pivot.y, Is.InRange(-40f, q.rect.height * .4f), q.name + ": pivo no chao, mesmo no pulo");
    }

    private static string[] Novas => ComposicaoDaOnda.Mundos.Keys.SelectMany(ComposicaoDaOnda.Moradores).Except(Folhas).Concat(ComposicaoDaOnda.ChefesDeRaca).ToArray();

    [Test]
    public void Should_HaveEveryNewCreature_Complete([ValueSource(nameof(Novas))] string nome)
    {
        Should_ImportEveryCreature_WithAllFrames(nome);
        var p = AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Sprites/Npc/{nome}/Mob{nome}.prefab");
        Assert.AreEqual("Mob" + nome, p.GetComponent<MobController>().GetType().Name);
        if (p.TryGetComponent(out MobAtirador a)) Assert.IsNotNull(new SerializedObject(a).FindProperty("tiroPrefab").objectReferenceValue, "tem o que atirar");
        Assert.AreEqual(nome, TelaPixel.SimboloDe(p.name + "(Clone)"));
        foreach (int lado in new[] { 41, 46 }) Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{nome}_{lado}"), "simbolo de " + lado);
        string id = p.GetComponent<IdentificadorBestiarioInimigo>().CriaturaId;
        Assert.AreEqual(nome, MenuLobby.DesenhoDoBicho(id));
        var livro = AssetDatabase.LoadAssetAtPath<BestiarioDatabase>("Assets/Resources/Bestiario/BestiarioDatabase.asset");
        Assert.AreEqual(1, livro.criaturas.Count(c => c.id == id));
    }

    [Test]
    public void Should_HideRaceChief_FromItsOwnRace_InBestiary([Values] TipoRaca raca)
    {
        var livro = AssetDatabase.LoadAssetAtPath<BestiarioDatabase>("Assets/Resources/Bestiario/BestiarioDatabase.asset");
        string[] ve = livro.ObterCriaturasParaBestiarioDoJogador(raca).Select(c => c.id).ToArray();
        for (int i = 0; i < 4; i++)
            Assert.AreEqual(i != (int)raca, ve.Contains("mob_" + ComposicaoDaOnda.ChefesDeRaca[i].ToLowerInvariant()), ComposicaoDaOnda.ChefesDeRaca[i]);
    }

    [Test]
    public void Should_HaveEggAndNest_Breakable_OutOfBestiary([Values("Ovo", "Ninho", "CanhaoAnao")] string nome)
    {
        Should_ImportEveryCreature_WithAllFrames(nome);
        var p = AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Prefabs/Largados/Mob{nome}.prefab");
        Assert.IsInstanceOf<MobParado>(p.GetComponent<UnidadeController>());
        Assert.IsNull(p.GetComponent<SistemaIAUnidade>(), "nao luta");
        Assert.IsNull(p.GetComponent<IdentificadorBestiarioInimigo>(), "nao conta no bestiario");
        Assert.IsNull(MenuLobby.DesenhoDoBicho("mob_" + nome.ToLowerInvariant()));
    }

    [TestCase("ReiRato", "MobRato")] [TestCase("FormigaRainha", "MobOvo")] [TestCase("RainhaVespa", "MobNinho")] [TestCase("Farao", "MobMumia")] [TestCase("ChefeDosAnoes", "MobCanhaoAnao")]
    public void Should_KnowWhomToCall(string chefe, string servo) =>
        Assert.AreEqual(servo, new SerializedObject(AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Sprites/Npc/{chefe}/Mob{chefe}.prefab").GetComponent<MobController>()).FindProperty("servo").objectReferenceValue.name);

    [Test]
    public void Should_DressEveryCreaturePrefab()
    {
        var prefabs = AssetDatabase.FindAssets("t:Prefab", new[] { "Assets/Sprites/Npc", "Assets/Prefabs/Herois" })
            .Append(AssetDatabase.AssetPathToGUID("Assets/Prefabs/Characters/Goblins/BossGoblinNivel3.prefab"))
            .Select(g => AssetDatabase.LoadAssetAtPath<GameObject>(AssetDatabase.GUIDToAssetPath(g)))
            .Where(p => p.GetComponent<UnidadeController>() != null).ToArray();
        Assert.AreEqual(116, prefabs.Length);
        CollectionAssert.AllItemsAreUnique(prefabs.Where(p => p.GetComponent<MobController>() != null).Select(p => p.GetComponent<IdentificadorBestiarioInimigo>().CriaturaId), "cada criatura conta a propria morte");
        foreach (GameObject p in prefabs)
        {
            Assert.IsNotNull(p.GetComponent<AnimadorCriatura>(), p.name);
            Assert.IsNull(p.GetComponent<AnimacaoSpritePorVelocidade2D>(), p.name + ": duas animacoes brigando");
            Assert.IsNull(p.GetComponent<AnimacaoAtaqueSprite>(), p.name);
        }
        string[] usadas = prefabs.Select(p => AssetDatabase.GetAssetPath(p.GetComponent<SpriteRenderer>().sprite)).ToArray();
        Assert.AreEqual(116, usadas.Distinct().Count(), "cada criatura com a sua folha");
        Assert.IsTrue(usadas.All(u => u.EndsWith("Isometrico.png")));
    }

    [TestCase("GoblinGuerreiro_Prefab")] [TestCase("GoblinGuerreiroN")] [TestCase("GoblinGuerreiro_AnimTest")]
    public void Should_DressGoblinWarrior(string nome)
    {
        var p = AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Prefabs/Characters/Goblins/{nome}.prefab");
        Assert.IsNotNull(p.GetComponent<AnimadorCriatura>());
        Assert.IsNull(p.GetComponent<AnimacaoSpritePorVelocidade2D>(), "duas animacoes brigando");
        Assert.AreEqual(Vector3.one, p.transform.localScale);
        StringAssert.EndsWith("/GoblinIsometrico.png", AssetDatabase.GetAssetPath(p.GetComponent<SpriteRenderer>().sprite));
    }

    /// <summary>Toda unidade que o jogador compra ou que está no Mapa_1 usa a arte nova, com homem e mulher.</summary>
    [Test]
    public void Should_DressEveryUnit_UsedInMap()
    {
        var unidades = AssetDatabase.GetDependencies("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", true).Where(c => c.EndsWith(".prefab"))
            .Select(AssetDatabase.LoadAssetAtPath<GameObject>).Where(p => p.GetComponent<UnidadeController>() != null).ToArray();
        Assert.GreaterOrEqual(unidades.Length, 16);
        foreach (GameObject p in unidades)
        {
            Assert.IsNotNull(p.GetComponent<AnimadorCriatura>(), p.name);
            Assert.IsNull(p.GetComponent<AnimacaoSpritePorVelocidade2D>(), p.name + ": duas animacoes brigando");
            Assert.AreEqual(1, p.GetComponents<Collider2D>().Length, p.name);
            Assert.AreEqual(Vector3.one, p.transform.localScale, p.name);
            StringAssert.EndsWith("Isometrico.png", AssetDatabase.GetAssetPath(p.GetComponent<SpriteRenderer>().sprite), p.name);
        }
    }

    [Test]
    public void Should_OfferManAndWoman_OfSameClass_InEverySlot()
    {
        var cena = UnityEditor.SceneManagement.EditorSceneManager.OpenScene("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity");
        foreach (var hud in cena.GetRootGameObjects().SelectMany(r => r.GetComponentsInChildren<ControladorHUDColocacaoUnidades>(true)))
        {
            var so = new SerializedObject(hud);
            SerializedProperty slots = so.FindProperty("definicoesSlots"), botoes = so.FindProperty("botoesSlots");
            Assert.AreEqual(hud.name == "GrupoUnidadesElfo" ? 2 : 3, slots.arraySize, hud.name);
            Assert.AreEqual(slots.arraySize, Enumerable.Range(0, botoes.arraySize).Select(i => botoes.GetArrayElementAtIndex(i).objectReferenceValue).Where(b => b != null).Distinct().Count());
            for (int i = 0; i < slots.arraySize; i++)
            {
                var homem = (GameObject)slots.GetArrayElementAtIndex(i).FindPropertyRelative("prefabUnidade").objectReferenceValue;
                var mulher = (GameObject)slots.GetArrayElementAtIndex(i).FindPropertyRelative("prefabUnidadeFeminina").objectReferenceValue;
                Assert.AreEqual(homem.GetComponent<UnidadeController>().GetType(), mulher.GetComponent<UnidadeController>().GetType(), hud.name + i);
                string h = Folha(homem), m = Folha(mulher);
                Assert.AreEqual(h.Replace("Isometrico.png", "FemininaIsometrico.png"), m);
            }
        }
    }

    private static string Folha(GameObject p) => AssetDatabase.GetAssetPath(p.GetComponent<SpriteRenderer>().sprite);

    [TestCase(1f, 0)] [TestCase(0.51f, 0)] [TestCase(0.5f, 1)] [TestCase(0.01f, 1)] [TestCase(0f, 2)]
    public void Should_PickCastleState_FromHealth(float fracao, int estado) => Assert.AreEqual(estado, VisualCastelo.EstadoPara(fracao));

    [Test]
    public void Should_HaveCastleAndTowerSprites_ForEveryRace()
    {
        var so = new SerializedObject(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Castelo/CasteloGoblin/Castelo.prefab").GetComponent<VisualCastelo>());
        TodosDiferentes(so.FindProperty("castelos"), 12);
        TodosDiferentes(so.FindProperty("sombras"), 12);
        TodosDiferentes(so.FindProperty("fogo"), 8);
        foreach ((string t, TipoTorre tipo) in new[] { ("Lanceira", TipoTorre.Besta), ("Fogo", TipoTorre.Fogo), ("Veneno", TipoTorre.Veneno) })
        {
            var visual = new SerializedObject(AssetDatabase.LoadAssetAtPath<GameObject>($"Assets/Prefabs/Torres/TorreGoblin{t}.prefab").GetComponent<VisualTorre>());
            Assert.AreEqual((int)tipo, visual.FindProperty("tipo").enumValueIndex);
            Assert.IsNotNull(visual.FindProperty("arma").objectReferenceValue);
            var dados = AssetDatabase.LoadAssetAtPath<TorreDadosSO>($"Assets/Prefabs/Torres/TorreGoblin{t}Dados.asset");
            Assert.AreEqual(tipo, dados.tipo);
            Assert.Greater(dados.custoConstrucao, 0);
        }
    }

    [Test]
    public void Should_HaveThreeTowers_FullyDrawn_ForEveryRace([Values] TipoRaca raca)
    {
        TipoTorre[] tipos = TorresDaRaca.De(raca);
        Assert.AreEqual(3, tipos.Distinct().Count());
        string folha = "Torres/" + raca.ToString().ToLowerInvariant();
        foreach (TipoTorre tipo in tipos)
        {
            string t = tipo.ToString().ToLowerInvariant();
            Assert.AreEqual(raca, TorresDaRaca.Dona(tipo, raca));
            Assert.AreNotEqual(tipo.ToString(), TorresDaRaca.Nome(raca, tipo), "tem nome proprio");
            for (int n = 0; n <= TorreEconomia.NivelMaximo; n++)
            {
                Assert.IsNotNull(FolhaDeSprites.Um(folha, $"corpo_{t}_{n}"), $"{raca} {t} {n}");
                for (int d = 0; d < VisualTorre.Direcoes; d++)
                    for (int q = 0; q < (tipo == TipoTorre.Besta ? 2 : 3); q++) Assert.IsNotNull(FolhaDeSprites.Um(folha, $"arma_{t}_{n}_d{d:00}_q{q}"), $"{raca} {t} {n} {d} {q}");
            }
            if (tipo <= TipoTorre.Veneno) continue;
            GameObject prefab = TorresDaRaca.Prefab(tipo);
            TorreDadosSO dados = prefab.GetComponent<TorreController>().Dados;
            Assert.AreEqual((tipo, raca), (dados.tipo, dados.raca));
            Assert.IsTrue(dados.custoConstrucao > 0 && dados.danoBase > 0);
            Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{TelaPixel.SimboloDe(prefab.name)}_46"));
            Assert.IsNotNull(Resources.Load<Sprite>($"Hud/{TelaPixel.SimboloDe(prefab.name)}_41"));
        }
    }

    private static void TodosDiferentes(SerializedProperty lista, int total)
    {
        var itens = Enumerable.Range(0, lista.arraySize).Select(i => lista.GetArrayElementAtIndex(i).objectReferenceValue).ToArray();
        Assert.AreEqual(total, itens.Distinct().Count(i => i != null), lista.propertyPath);
    }

    [Test]
    public void Should_KeepCreatures_BetweenGroundAndHealthBar()
    {
        Assert.Greater(OrdemPorProfundidade.Calcular(200f), 0);
        Assert.Less(OrdemPorProfundidade.Calcular(-200f), OrdemPorProfundidade.AcimaDeTudo);
    }

    private static DadosAnimacaoCriatura Orc()
        => AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>("Assets/Sprites/Isometrico/OrcIsometrico.asset");
}
