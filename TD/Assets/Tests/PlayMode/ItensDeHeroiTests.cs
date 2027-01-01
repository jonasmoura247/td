using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;
using H = HabilidadeDoJogador;
using I = ItensDeHeroi;

/// <summary>Protege o herói na batalha e os itens dele: o que cada um muda, quem usa e o desenho.</summary>
public class ItensDeHeroiTests
{
    private DadosSlotSave _dados;

    [SetUp]
    public void Preparar()
    {
        H.SorteFixa = .99f;
        _dados = new DadosSlotSave { ocupado = true, raca = TipoRaca.Humano };
        PerfilJogadorAtivo.DefinirPerfil(_dados);
    }

    [TearDown]
    public void Limpar()
    {
        H.SorteFixa = null;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private void Levar(bool sim, string id)
    {
        if (!sim) return;
        _dados.itensDeHeroi.Add(new ItemGuardado { id = id });
        Assert.IsTrue(I.Equipar(_dados, id, HeroiIds.Pirata));
    }

    private static T Unidade<T>(float x, Faccao lado) where T : UnidadeController
    {
        var go = new GameObject(typeof(T).Name, typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D), typeof(MovimentoUnidade));
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = new Vector3(x, 0f);
        var u = go.AddComponent<T>();
        (u.vidaMaxima, u.danoBase, u.chanceCritico) = (1000, 100, 0f);
        u.DefinirFaccaoParaSpawn(lado);
        u.enabled = false;
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static int Golpe(UnidadeController autor, UnidadeController alvo) => H.DanoDoGolpe(autor, alvo, 100, out _);

    [Test]
    public void Should_HitSecondEnemy_OnlyWithSword([Values] bool sim)
    {
        Levar(sim, I.Espada);
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), perto = Unidade<UnidadeController>(2f, Faccao.Inimigo), terceiro = Unidade<UnidadeController>(3f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        p.ExecutarAtaqueIA(alvo);
        Assert.AreEqual(sim ? 885 : 900, alvo.GetVidaAtual(), "a maestria que sobra soma 15%");
        Assert.AreEqual(sim ? 900 : 1000, perto.GetVidaAtual());
        Assert.AreEqual(1000, terceiro.GetVidaAtual(), "so 2 inimigos");
    }

    [Test]
    public void Should_NotReachFlyer_WithSecondCut()
    {
        Levar(true, I.Espada);
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), voador = Unidade<UnidadeController>(1.5f, Faccao.Inimigo), chao = Unidade<UnidadeController>(2f, Faccao.Inimigo);
        voador.GetComponent<MovimentoUnidade>().Voar();
        Physics2D.SyncTransforms();
        p.ExecutarAtaqueIA(alvo);
        Assert.AreEqual(1000, voador.GetVidaAtual());
        Assert.AreEqual(900, chao.GetVidaAtual(), "o segundo corte pula o voador");
    }

    [Test]
    public void Should_HurtPlantsAndBeastsMore_OnlyWithAxe([Values] bool sim)
    {
        Levar(sim, I.Machado);
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 160 : 100, Golpe(p, Unidade<MobLobo>(1f, Faccao.Inimigo)));
        Assert.AreEqual(sim ? 160 : 100, Golpe(p, Unidade<MobEnt>(1f, Faccao.Inimigo)));
        Assert.AreEqual(sim ? 110 : 100, Golpe(p, Unidade<MobEsqueleto>(1f, Faccao.Inimigo)));
        Assert.AreEqual(100, Golpe(Unidade<HumanoGuerreiro>(0f, Faccao.Jogador), Unidade<MobLobo>(1f, Faccao.Inimigo)), "so o heroi que leva o item");
    }

    [Test]
    public void Should_ReducePhysicalDamage_OnlyWithHelm([Values] bool sim)
    {
        Levar(sim, I.Elmo);
        int Perdeu(UnidadeController u, TipoDanoCombate tipo)
        {
            int antes = u.GetVidaAtual();
            ServicoAplicacaoDano.Aplicar(u, Vector3.zero, 100, PedidoDanoFlutuante.Criar(100, tipo, false), false);
            return antes - u.GetVidaAtual();
        }
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 80 : 100, Perdeu(p, TipoDanoCombate.Fisico));
        Assert.AreEqual(100, Perdeu(p, TipoDanoCombate.Magico));
        Assert.AreEqual(100, Perdeu(Unidade<HumanoGuerreiro>(5f, Faccao.Jogador), TipoDanoCombate.Fisico));
    }

    [Test]
    public void Should_WeakenNearbyEnemies_OnlyWithMask([Values] bool sim)
    {
        Levar(sim, I.Mascara);
        Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        var g = Unidade<HumanoGuerreiro>(1f, Faccao.Jogador);
        UnidadeController perto = Unidade<UnidadeController>(2f, Faccao.Inimigo), longe = Unidade<UnidadeController>(20f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        Assert.AreEqual(sim ? 85 : 100, Golpe(perto, g));
        Assert.AreEqual(100, Golpe(longe, g));
    }

    [Test]
    public void Should_ShowEveryPiece_OnThePirate([ValueSource(nameof(DoPirata))] string id)
    {
        string[] set = new string[6];
        DadosAnimacaoCriatura sem = VisualDoHeroi.Montar("Pirata", set);
        set[(int)I.Do(id).lugar] = id;
        DadosAnimacaoCriatura d = VisualDoHeroi.Montar("Pirata", set);
        Assert.AreEqual((288, 36, 12), (d.quadros.Length, d.quadrosPorDirecao, d.danca.Length));
        Assert.AreSame(d, VisualDoHeroi.Montar("Pirata", set), "nao monta duas vezes");
        Assert.AreEqual(1, d.quadros.Concat(d.danca).Select(q => q.texture).Distinct().Count());
        Assert.AreNotSame(sem.quadros[0].texture, d.quadros[0].texture);
        Color32[] corpo = Resources.Load<DadosAnimacaoCriatura>("Herois/Pirata/corpo").quadros[0].texture.GetPixels32(), peca = Resources.Load<Texture2D>("Herois/Pirata/" + id).GetPixels32();
        Assert.AreEqual(corpo.Length, peca.Length, "a camada tem o recorte do corpo");
        int largura = d.quadros[0].texture.width;
        foreach (Sprite q in d.quadros.Where((_, i) => i % 36 < 24).Concat(d.danca)) // parado, andando, batendo e dançando
        {
            int vistos = 0;
            for (int y = (int)q.rect.yMin; y < q.rect.yMax; y++) for (int x = (int)q.rect.xMin; x < q.rect.xMax; x++) if (peca[y * largura + x].a > 0) vistos++;
            if (I.Do(id).lugar is not (LugarDoItem.Escudo or LugarDoItem.Arma)) Assert.Greater(vistos, 10, $"{id} some em {q.name}"); // de costas, o corpo pode tapar arma e escudo
        }
    }

    private static string[] DoPirata => I.Todos.Where(t => I.PodeUsar(HeroiIds.Pirata, t.id)).Select(t => t.id).ToArray();

    [Test]
    public void Should_HaveIcon_ForEveryItem()
    {
        var icones = Resources.LoadAll<Sprite>("Herois/itens").ToDictionary(s => s.name, s => s.rect.size);
        CollectionAssert.AreEquivalent(I.Todos.Select(t => t.id), icones.Keys);
        Assert.IsTrue(icones.Values.All(t => t.x <= 54f && t.y <= 54f), "cabe na casa em dobro");
    }

    [Test]
    public void Should_HitHarder_WithSpareMastery()
    {
        Levar(true, I.Espada);
        Assert.AreEqual(115, Golpe(Unidade<HeroiPirataController>(0f, Faccao.Jogador), Unidade<MobEsqueleto>(1f, Faccao.Inimigo)), "Espada 8 e o item pede 5: 3 pontos a mais");
        Levar(true, "tricornio_capitao");
        Assert.AreEqual(125, Golpe(Unidade<HeroiPirataController>(0f, Faccao.Jogador), Unidade<MobEsqueleto>(1f, Faccao.Inimigo)));
    }

    [Test]
    public void Should_FightWithTheSameNumbers_ShownOnScreen([ValueSource(nameof(DoPirata))] string id)
    {
        Levar(true, id);
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        p.GetComponent<MovimentoUnidade>().velocidade = 8f;
        var tela = StatusDoMercenario.De(p, HeroiIds.Pirata, new[] { id }).ToDictionary(s => s.nome, s => s.valor);
        Assert.AreEqual(tela["Dano"], Golpe(p, Unidade<MobEsqueleto>(1f, Faccao.Inimigo)));
        Assert.AreEqual(tela["Contra feras"], Golpe(p, Unidade<MobLobo>(1f, Faccao.Inimigo)));
        Assert.AreEqual(tela["Armadura"], 1f - I.DanoFisicoNo(p), .001f);
        Assert.AreEqual(tela["Bloqueio"], I.ChanceDeBloquear(p), .001f);
        I.Vestir(p);
        Assert.AreEqual((tela["Vida"], tela["Velocidade"]), ((float)p.vidaMaxima, p.GetComponent<MovimentoUnidade>().velocidade));
    }

    [Test]
    public void Should_BlockHit_OnlyWithShield_AndLuck([Values] bool escudo, [Values(.26f, .27f)] float sorte)
    {
        Levar(escudo, "escudo_ferro");
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        ServicoAplicacaoDano.Aplicar(p, Vector3.zero, 100, PedidoDanoFlutuante.Criar(100, TipoDanoCombate.Fisico, false), false);
        Assert.AreEqual(escudo && sorte < .2625f ? 1000 : 900, p.GetVidaAtual(), "25% e 5% a mais pelo ponto que sobra");
    }

    [Test]
    public void Should_AddLifeAndStep_WhenDressed()
    {
        Levar(true, "peitoral_ferro");
        Levar(true, "bota_conves");
        Levar(true, "calca_listrada");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        p.GetComponent<MovimentoUnidade>().velocidade = 8f;
        I.Vestir(p);
        Assert.AreEqual(1250, p.vidaMaxima);
        Assert.AreEqual(10f, p.GetComponent<MovimentoUnidade>().velocidade, .01f);
        var g = Unidade<HumanoGuerreiro>(5f, Faccao.Jogador);
        I.Vestir(g);
        Assert.AreEqual(1000, g.vidaMaxima, "so o mercenario que leva");
    }

    [UnityTest]
    public IEnumerator Should_BringHiredHero_ToTheRoad_WearingItems()
    {
        Levar(true, I.Elmo);
        Levar(true, I.Machado);
        var rotas = new GameObject("Rotas").transform;
        var rota = new GameObject("Rota").transform;
        rota.SetParent(rotas);
        foreach (float x in new[] { 0f, 20f, 26f }) { var ponto = new GameObject("P").transform; ponto.SetParent(rota); ponto.position = new Vector3(x, 0f); }

        var go = new GameObject("Herois");
        go.SetActive(false);
        var m = go.AddComponent<HeroisManager>();
        var so = new SerializedObject(m);
        so.FindProperty("heroiDatabase").objectReferenceValue = AssetDatabase.LoadAssetAtPath<HeroiDatabase>("Assets/Data/Herois/HeroiDatabase.asset");
        so.ApplyModifiedPropertiesWithoutUndo();
        go.SetActive(true);

        m.EntrarNaPartida(rotas);
        Assert.AreEqual(0, Object.FindObjectsByType<HeroiPirataController>(FindObjectsSortMode.None).Length, "sem contrato nao vem");
        _dados.heroisContratados.Add(HeroiIds.Pirata);
        m.EntrarNaPartida(rotas);
        HeroiPirataController p = Object.FindObjectsByType<HeroiPirataController>(FindObjectsSortMode.None).Single();
        Assert.AreEqual(17f, p.transform.position.x, .01f, "9 antes do fim da estrada");
        Assert.AreEqual(Faccao.Jogador, p.faccao);
        Assert.IsTrue(p.GetComponent<PatrulhaUnidade>().EstaPatrulhando, "aceita ordens como as outras tropas");
        yield return null;
        yield return null;
        Assert.AreEqual("Pirata|elmo_ferro||||machado_lenha|", p.GetComponent<SpriteRenderer>().sprite.texture.name);
    }
}
