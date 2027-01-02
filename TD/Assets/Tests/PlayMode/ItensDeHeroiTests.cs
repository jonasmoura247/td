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
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.transform.position = new Vector3(x, 0f);
        go.SetActive(false); // a IA que vem junto precisa achar a unidade ao acordar
        var u = go.AddComponent<T>();
        go.SetActive(true);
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
        Assert.AreEqual(sim ? 160 : 100, Golpe(p, Unidade<MobAbutreRei>(1f, Faccao.Inimigo)), "chefe fera tambem");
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
        Assert.AreEqual(tela["Desvio"], I.ChanceDeDesviar(p), .001f);
        Assert.AreEqual(tela["Alcance"], p.AlcanceDeTiro > 0f ? p.AlcanceDeTiro : p.GetComponent<SistemaIAUnidade>().alcanceAtaque);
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

    // ─── Itens do Magma, do Deserto e da Sombria ───

    /// <summary>Põe no Pirata mesmo o que ele não sabe usar: a regra da peça vale para quem vier depois.</summary>
    private void Forcar(bool sim, string id)
    {
        if (sim) _dados.itensDeHeroi.Add(new ItemGuardado { id = id, heroi = HeroiIds.Pirata });
    }

    private static ControladorEfeitosStatusUnidade Males(UnidadeController u) => ControladorEfeitosStatusUnidade.De(u);
    private static void Pegar(UnidadeController u, TipoEfeitoStatusDot mal) => Males(u).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(mal));

    [Test]
    public void Should_DodgeHit_OnlyWithPants_AndLuck([Values] bool calca, [Values(.14f, .15f)] float sorte)
    {
        Levar(calca, "calca_nevoa");
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        ServicoAplicacaoDano.Aplicar(p, Vector3.zero, 100, PedidoDanoFlutuante.Criar(100, TipoDanoCombate.Fisico, false), false);
        Assert.AreEqual(calca && sorte < .15f ? 1000 : 900, p.GetVidaAtual());
    }

    [Test]
    public void Should_ResistPoison_OnlyWithScorpionBoots([Values] bool sim)
    {
        Levar(sim, "bota_escorpiao");
        UnidadeController p = Unidade<HeroiPirataController>(0f, Faccao.Jogador), amigo = Unidade<HumanoGuerreiro>(5f, Faccao.Jogador);
        Pegar(p, TipoEfeitoStatusDot.Veneno);
        Pegar(amigo, TipoEfeitoStatusDot.Veneno);
        Assert.AreEqual(!sim, Males(p).Tem(TipoEfeitoStatusDot.Veneno));
        Assert.IsTrue(Males(amigo).Tem(TipoEfeitoStatusDot.Veneno), "so quem calca");
        Males(p).Limpar();
        Pegar(p, TipoEfeitoStatusDot.Queimadura);
        Assert.IsTrue(Males(p).Tem(TipoEfeitoStatusDot.Queimadura), "fogo ainda pega");
    }

    [Test]
    public void Should_ResistFire_OnlyWithScorchedPants([Values] bool sim)
    {
        Forcar(sim, "calca_chamuscada");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Pegar(p, TipoEfeitoStatusDot.Queimadura);
        Assert.AreEqual(!sim, Males(p).Tem(TipoEfeitoStatusDot.Queimadura));
    }

    [Test]
    public void Should_Explode_AroundTarget_ByChance([Values] bool martelo, [Values(.19f, .2f)] float sorte)
    {
        Levar(martelo, "martelo_vulcao");
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), perto = Unidade<UnidadeController>(1.5f, Faccao.Inimigo), amigo = Unidade<HumanoGuerreiro>(1.2f, Faccao.Jogador);
        Physics2D.SyncTransforms();
        p.ExecutarAtaqueIA(alvo);
        Assert.AreEqual(900, alvo.GetVidaAtual());
        Assert.AreEqual(martelo && sorte < .2f ? 900 : 1000, perto.GetVidaAtual());
        Assert.AreEqual(1000, amigo.GetVidaAtual(), "a explosao nao fere os nossos");
    }

    [Test]
    public void Should_Heal_TenPercentOfDamage_OnlyWithSabre([Values] bool sim)
    {
        Levar(sim, "sabre_maldito");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        p.ReceberDanoSemProcs(500);
        p.ExecutarAtaqueIA(Unidade<UnidadeController>(1f, Faccao.Inimigo));
        Assert.AreEqual(sim ? 511 : 500, p.GetVidaAtual(), "105 de dano, 1 ponto de maestria a mais");
    }

    [Test]
    public void Should_HurtWeakEnemiesMore_OnlyWithGreatsword([Values] bool sim)
    {
        Levar(sim, "espadao_lich");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        var alvo = Unidade<MobEsqueleto>(1f, Faccao.Inimigo);
        alvo.ReceberDanoSemProcs(690);
        Assert.AreEqual(100, Golpe(p, alvo), "31% ainda nao conta");
        alvo.ReceberDanoSemProcs(20);
        Assert.AreEqual(sim ? 140 : 100, Golpe(p, alvo));
    }

    [Test]
    public void Should_ScareAttacker_ByChance([Values] bool elmo, [Values(.14f, .15f)] float sorte)
    {
        Levar(elmo, "elmo_abobora");
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController inimigo = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        inimigo.ExecutarAtaqueIA(p);
        Assert.AreEqual(elmo && sorte < .15f, EstadoDaUnidade.De(inimigo).Presa);
    }

    [UnityTest]
    public IEnumerator Should_LeaveEmbers_WhereHeWalks_OnlyWithLavaBoots([Values] bool sim)
    {
        Levar(sim, "bota_lava");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        I.Vestir(p);
        yield return null;
        Assert.AreEqual(0, AreaDeEfeito.Ativas.Count, "parado nao deixa nada");
        p.transform.position = new Vector3(RastroDeBrasas.Passo + .1f, 0f);
        yield return null;
        Assert.AreEqual(sim ? 1 : 0, AreaDeEfeito.Ativas.Count);
        if (!sim) yield break;
        UnidadeController pisou = Unidade<UnidadeController>(p.transform.position.x, Faccao.Inimigo), fora = Unidade<UnidadeController>(30f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        yield return new WaitForSeconds(.7f);
        Assert.IsTrue(Males(pisou).Tem(TipoEfeitoStatusDot.Queimadura));
        Assert.IsFalse(Males(fora).Tem(TipoEfeitoStatusDot.Queimadura));
        Assert.IsFalse(Males(p).Tem(TipoEfeitoStatusDot.Queimadura), "ele nao se queima");
    }

    private static HeroiPirataController PirataDoJogo()
    {
        var p = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Herois/HeroiPirata.prefab")).GetComponent<HeroiPirataController>();
        p.DefinirFaccaoParaSpawn(Faccao.Jogador);
        PatrulhaUnidade.Preparar(p);
        I.Vestir(p);
        return p;
    }

    [UnityTest]
    public IEnumerator Should_ShootFlyerFromAfar_OnlyWithPistol([Values] bool sim)
    {
        Levar(sim, I.Pistola);
        HeroiPirataController p = PirataDoJogo();
        Assert.AreEqual((sim, sim ? 12f : 0f), (p.AtacaDeLonge, p.AlcanceDeTiro));
        var voador = Unidade<UnidadeController>(8f, Faccao.Inimigo);
        voador.gameObject.layer = LayerMask.NameToLayer("Inimigo");
        voador.GetComponent<Collider2D>().isTrigger = false; // a mira so ve corpo de verdade
        voador.GetComponent<MovimentoUnidade>().Voar();
        Physics2D.SyncTransforms();
        float ate = Time.time + 4f;
        while (Time.time < ate && voador.GetVidaAtual() == 1000) yield return null;
        Assert.AreEqual(sim, voador.GetVidaAtual() < 1000);
        if (sim) Assert.Less(Mathf.Abs(p.transform.position.x), 1f, "atira de onde esta");
    }

    [Test]
    public void Should_HoldWithBothHands_OnlyTwoHandedWeapons()
    {
        var corpo = Resources.Load<DadosAnimacaoCriatura>("Herois/Pirata/corpo");
        Assert.AreEqual(272, corpo.duasMaos.Length, "6 parado, 8 andar, 10 corte e 10 tiro em 8 direcoes");
        DadosAnimacaoCriatura Com(string arma) => VisualDoHeroi.Montar("Pirata", new[] { null, null, null, null, arma, null });
        int inicio = corpo.Obter(AcaoCriatura.Atacar).inicio;
        Assert.AreEqual(10, corpo.Obter(AcaoCriatura.Atacar).quantidade);
        for (int d = 0; d < 8; d++)
            for (int i = 0; i < 36; i++)
            {
                bool queda = i >= inicio + 10; // caindo, larga a arma como qualquer outra
                Assert.AreEqual(queda ? corpo.quadros[d * 36 + i].rect : corpo.duasMaos[d * 34 + i].rect, Com(I.Espadao).quadros[d * 36 + i].rect, "corta");
                Assert.AreEqual(queda ? corpo.quadros[d * 36 + i].rect : corpo.duasMaos[d * 34 + (i < inicio ? i : i + 10)].rect, Com(I.Pistola).quadros[d * 36 + i].rect, "aponta");
                Assert.AreEqual(corpo.quadros[d * 36 + i].rect, Com(I.Espada).quadros[d * 36 + i].rect);
            }
    }

    [Test]
    public void Should_BurnTwoSecondsLonger_OnlyWithFlameBook([Values] bool sim)
    {
        Forcar(sim, "livro_chamas");
        Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 2 : 0, I.MaisFogo(Unidade<UnidadeController>(1f, Faccao.Inimigo)));
        Assert.AreEqual(0, I.MaisFogo(Unidade<HumanoGuerreiro>(2f, Faccao.Jogador)), "nos nossos nao");
    }

    [Test]
    public void Should_SetOnFire_ByChance([Values] bool cajado, [Values(.29f, .3f)] float sorte)
    {
        Forcar(cajado, "cajado_brasa");
        H.SorteFixa = sorte;
        var alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        Unidade<HeroiPirataController>(0f, Faccao.Jogador).ExecutarAtaqueIA(alvo);
        Assert.AreEqual(cajado && sorte < .3f, Males(alvo).Tem(TipoEfeitoStatusDot.Queimadura));
    }

    [Test]
    public void Should_PierceThree_InLine_OnlyWithScepter([Values] bool sim)
    {
        Forcar(sim, "cetro_sol");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        p.GetComponent<MovimentoUnidade>().Voar(); // alcanca todos
        UnidadeController alvo = Unidade<UnidadeController>(2f, Faccao.Inimigo), atras1 = Unidade<UnidadeController>(3f, Faccao.Inimigo), atras2 = Unidade<UnidadeController>(4f, Faccao.Inimigo), quarto = Unidade<UnidadeController>(5f, Faccao.Inimigo);
        UnidadeController antes = Unidade<UnidadeController>(1f, Faccao.Inimigo), aoLado = Unidade<UnidadeController>(2.5f, Faccao.Inimigo);
        aoLado.transform.position += Vector3.up * 1.5f;
        Physics2D.SyncTransforms();
        p.ExecutarAtaqueIA(alvo);
        Assert.Less(alvo.GetVidaAtual(), 1000);
        Assert.AreEqual(sim ? (900, 900) : (1000, 1000), (atras1.GetVidaAtual(), atras2.GetVidaAtual()));
        Assert.AreEqual((1000, 1000, 1000), (quarto.GetVidaAtual(), antes.GetVidaAtual(), aoLado.GetVidaAtual()), "so quem esta na fila, e so 3");
    }

    [Test]
    public void Should_RaiseSkeleton_OnlyFromKill_ByChance([Values] bool livro, [Values] bool matou, [Values(.14f, .15f)] float sorte)
    {
        Forcar(livro, "livro_mortos");
        new GameObject("Unidades").AddComponent<UnidadesManager>();
        H.SorteFixa = sorte;
        var alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        if (matou) alvo.ReceberDanoSemProcs(950);
        Unidade<HeroiPirataController>(0f, Faccao.Jogador).ExecutarAtaqueIA(alvo);
        Assert.AreEqual(livro && matou && sorte < .15f ? 1 : 0, Object.FindObjectsByType<MobEsqueleto>(FindObjectsSortMode.None).Count(e => e.faccao == Faccao.Jogador));
    }

    [Test]
    public void Should_GiveOneMoreGold_PerKill_OnlyWithSandals([Values] bool sim)
    {
        Forcar(sim, "sandalia_dourada");
        Assert.AreEqual(5, H.OuroPorMorte(5), "ele precisa estar na batalha");
        Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 6 : 5, H.OuroPorMorte(5));
        Assert.AreEqual(0, H.OuroPorMorte(0), "quem nao vale ouro continua sem valer");
    }

    [UnityTest]
    public IEnumerator Should_Regenerate_OnlyWithWraps([Values] bool sim)
    {
        Forcar(sim, "faixas_mumia");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        I.Vestir(p);
        p.ReceberDanoSemProcs(500);
        yield return new WaitForSeconds(1f);
        Assert.AreEqual(sim ? 510 : 500, p.GetVidaAtual(), sim ? 2 : 0);
    }

    // ─── Itens do Gelo ───

    private static ElementosDaUnidade Gelos(UnidadeController u) => ElementosDaUnidade.De(u);

    [Test]
    public void Should_HurtSlowOrFrozenMore_OnlyWithWolfHood([Values] bool sim)
    {
        Levar(sim, "capuz_lobo");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController normal = Unidade<MobEsqueleto>(1f, Faccao.Inimigo), lento = Unidade<MobEsqueleto>(1f, Faccao.Inimigo), frio = Unidade<MobEsqueleto>(1f, Faccao.Inimigo), congelado = Unidade<MobEsqueleto>(1f, Faccao.Inimigo);
        EstadoDaUnidade.De(lento).Desacelerar(.6f, 3f);
        Gelos(frio).Aplicar(Elemento.Frio);
        Assert.IsTrue(Gelos(congelado).Congelar());
        Assert.AreEqual(100, Golpe(p, normal));
        foreach (UnidadeController u in new[] { lento, frio, congelado }) Assert.AreEqual(sim ? 125 : 100, Golpe(p, u));
    }

    [Test]
    public void Should_IgnoreSlowAndIce_OnlyWithSealPants([Values] bool sim)
    {
        Levar(sim, "calca_foca");
        UnidadeController p = Unidade<HeroiPirataController>(0f, Faccao.Jogador), amigo = Unidade<HumanoGuerreiro>(5f, Faccao.Jogador);
        foreach (UnidadeController u in new[] { p, amigo })
        {
            bool livre = sim && u == p;
            EstadoDaUnidade e = EstadoDaUnidade.De(u);
            e.Desacelerar(.6f, 3f);
            Assert.AreEqual(livre ? 1f : .6f, e.Ritmo, .001f, "teia");
            Gelos(u).Aplicar(Elemento.Oleo);
            Assert.AreEqual(livre ? 1f : ElementosDaUnidade.RitmoComOleo, e.RitmoDosElementos, .001f, "oleo");
            Gelos(u).Aplicar(Elemento.Frio);
            Assert.AreEqual(!livre, Gelos(u).Tem(Elemento.Frio));
            Assert.AreEqual(!livre, e.Atordoar(1f, "gelo"), "o sopro do Dragao e o golpe do Cavaleiro");
        }
        Assert.AreEqual(sim, EstadoDaUnidade.De(p).Atordoar(1f), "tonto ainda fica: a calca so segura o gelo");
    }

    [Test]
    public void Should_FreezeTarget_OnlyWithBow_ByChance([Values] bool arco, [Values(.19f, .2f)] float sorte)
    {
        Forcar(arco, I.Arco);
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), perto = Unidade<UnidadeController>(1.5f, Faccao.Inimigo);
        Physics2D.SyncTransforms();
        I.AoPegar(p, alvo);
        Assert.AreEqual(arco && sorte < .2f, Gelos(alvo).Congelada);
        Assert.IsFalse(Gelos(perto).Congelada, "so o alvo");
    }

    [Test]
    public void Should_FreezeAround_OnlyWithStaff_ByChance([Values] bool cajado, [Values(.14f, .15f)] float sorte)
    {
        Forcar(cajado, "cajado_inverno");
        H.SorteFixa = sorte;
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), perto = Unidade<UnidadeController>(2f, Faccao.Inimigo), longe = Unidade<UnidadeController>(20f, Faccao.Inimigo), amigo = Unidade<HumanoGuerreiro>(1.5f, Faccao.Jogador);
        Physics2D.SyncTransforms();
        I.AoPegar(p, alvo);
        bool pegou = cajado && sorte < .15f;
        Assert.AreEqual((pegou, pegou, false, false), (Gelos(alvo).Congelada, Gelos(perto).Congelada, Gelos(longe).Congelada, Gelos(amigo).Congelada));
    }

    [Test]
    public void Should_SlowAttacker_OnlyWithMantle([Values] bool sim)
    {
        Forcar(sim, "manto_nevasca");
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController inimigo = Unidade<UnidadeController>(1f, Faccao.Inimigo), outro = Unidade<UnidadeController>(1f, Faccao.Inimigo);
        inimigo.ExecutarAtaqueIA(p);
        Assert.AreEqual(sim ? .6f : 1f, EstadoDaUnidade.De(inimigo).Ritmo, .001f);
        Assert.AreEqual(1f, EstadoDaUnidade.De(outro).Ritmo, "quem nao bateu segue normal");
    }

    [UnityTest]
    public IEnumerator Should_KeepIceTwoSecondsLonger_OnlyWithFrozenBook([Values] bool sim)
    {
        Forcar(sim, "livro_congelado");
        Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        UnidadeController alvo = Unidade<UnidadeController>(1f, Faccao.Inimigo), frio = Unidade<UnidadeController>(9f, Faccao.Inimigo);
        Assert.AreEqual(0, I.MaisGelo(Unidade<HumanoGuerreiro>(5f, Faccao.Jogador)), "nos nossos nao");
        Gelos(alvo).Congelar();
        Gelos(frio).Aplicar(Elemento.Frio);
        yield return new WaitForSeconds(ElementosDaUnidade.TempoCongelada + .5f);
        Assert.AreEqual(sim, Gelos(alvo).Congelada);
        yield return new WaitForSeconds(ElementosDaUnidade.Duracao - ElementosDaUnidade.TempoCongelada);
        Assert.AreEqual((sim, false), (Gelos(frio).Tem(Elemento.Frio), Gelos(alvo).Congelada), "5,5 s: o frio dura 7 e o congelamento 4,5");
    }

    [Test]
    public void Should_ShootTwice_OnlyWithQuiver_ByChance([Values] bool aljava, [Values(.19f, .2f)] float sorte)
    {
        Forcar(aljava, "aljava_gelo");
        H.SorteFixa = sorte;
        Assert.AreEqual(aljava && sorte < .2f, H.RepeteOTiro(Unidade<HeroiPirataController>(0f, Faccao.Jogador)));
        Assert.IsFalse(H.RepeteOTiro(Unidade<HumanoGuerreiro>(5f, Faccao.Jogador)));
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
