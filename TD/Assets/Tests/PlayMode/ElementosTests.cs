using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Protege os 5 elementos, as 16 combinações novas e as habilidades que soltam cada um.</summary>
public class ElementosTests
{
    private const TipoEfeitoStatusDot Fogo = TipoEfeitoStatusDot.Queimadura, Veneno = TipoEfeitoStatusDot.Veneno;

    [SetUp]
    public void Preparar() => Combinacoes.ChanceDeAtordoar = 0f;

    [TearDown]
    public void Limpar()
    {
        Combinacoes.ChanceDeAtordoar = 0.25f;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private static UnidadeController Inimigo(float x, int vida = 1000, float y = 0f)
    {
        var go = new GameObject("Inimigo", typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D));
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = new Vector3(x, y);
        var u = go.AddComponent<UnidadeController>();
        (u.vidaMaxima, u.faccao) = (vida, Faccao.Inimigo);
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static void Por(UnidadeController u, params Elemento[] es) { foreach (Elemento e in es) ElementosDaUnidade.De(u).Aplicar(e); }
    private static void Por(UnidadeController u, TipoEfeitoStatusDot t) => ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(t));
    private static bool Tem(UnidadeController u, Elemento e) => ElementosDaUnidade.Tem(u, e);
    private static bool Tem(UnidadeController u, TipoEfeitoStatusDot t) => u.TryGetComponent(out ControladorEfeitosStatusUnidade c) && c.Tem(t);
    private static bool Gelada(UnidadeController u) => ElementosDaUnidade.De(u).Congelada;
    private static void Bater(UnidadeController u, TipoDanoCombate tipo, int dano = 10) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, tipo), false);
    private static int Perdeu(UnidadeController u) => u.vidaMaxima - u.GetVidaAtual();
    private static IEnumerator Ate(System.Func<bool> ok, float limite) { for (float t = 0f; t < limite && !ok(); t += Time.deltaTime) yield return null; }

    [UnityTest]
    public IEnumerator Should_SlowThenFreeze_OnThirdCold()
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Por(u, Elemento.Frio, Elemento.Frio);
        Assert.IsFalse(Gelada(u));
        Assert.AreEqual(ElementosDaUnidade.RitmoComFrio, EstadoDaUnidade.De(u).Ritmo, .001f);
        Por(u, Elemento.Frio);
        Assert.IsTrue(Gelada(u) && EstadoDaUnidade.De(u).Presa);
        Assert.AreEqual(1f, EstadoDaUnidade.De(u).Ritmo, .001f, "congelar gasta o frio");
        yield return new WaitForSeconds(ElementosDaUnidade.TempoCongelada + .2f);
        Assert.IsFalse(Gelada(u) || EstadoDaUnidade.De(u).Presa, "descongela sozinha");
    }

    [UnityTest]
    public IEnumerator Should_FreezeAtOnce_WhenWetMeetsCold([Values] bool aguaPrimeiro)
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Por(u, aguaPrimeiro ? Elemento.Molhado : Elemento.Frio, aguaPrimeiro ? Elemento.Frio : Elemento.Molhado);
        Assert.IsTrue(Gelada(u));
        Assert.IsFalse(Tem(u, Elemento.Molhado));
    }

    [UnityTest]
    public IEnumerator Should_TakeMoreDamage_WhenShocked()
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Por(u, Elemento.Choque);
        Bater(u, TipoDanoCombate.Fisico, 12);
        Assert.AreEqual(15, Perdeu(u));
    }

    [UnityTest]
    public IEnumerator Should_Stun_WhenShockedAndHitByPhysical([Values(0f, 1f)] float chance)
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Bater(u, TipoDanoCombate.Fisico);
        Assert.IsFalse(EstadoDaUnidade.De(u).Presa, "sem choque nao atordoa");
        Combinacoes.ChanceDeAtordoar = chance;
        Por(u, Elemento.Choque);
        Bater(u, TipoDanoCombate.Fisico);
        Assert.AreEqual(chance == 1f, EstadoDaUnidade.De(u).Presa);
    }

    [UnityTest]
    public IEnumerator Should_HitTwice_WhenMagicMeetsShock()
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Por(u, Elemento.Choque);
        Bater(u, TipoDanoCombate.Magico, 20);
        Assert.AreEqual(25 + 20, Perdeu(u));
        Bater(u, TipoDanoCombate.Magico, 20);
        Assert.AreEqual(65, Perdeu(u), "so o proximo golpe e dobrado");
    }

    [UnityTest]
    public IEnumerator Should_BleedMore_WhileWalking([Values] bool andando)
    {
        UnidadeController u = Inimigo(0f);
        Por(u, Elemento.Sangramento);
        for (float t = 0f; t < 1.3f; t += Time.deltaTime)
        {
            u.GetComponent<Rigidbody2D>().linearVelocity = andando ? Vector2.right : Vector2.zero;
            yield return null;
        }
        Assert.AreEqual(ElementosDaUnidade.DanoDoCorte * (andando ? ElementosDaUnidade.CorteAndando : 1), Perdeu(u));
    }

    [UnityTest]
    public IEnumerator Should_PoisonTwiceAsFast_WhenBleeding()
    {
        UnidadeController so = Inimigo(0f), ferida = Inimigo(20f);
        Por(ferida, Elemento.Sangramento);
        Por(so, Veneno);
        Por(ferida, Veneno);
        yield return new WaitForSeconds(1.7f);
        Assert.AreEqual(6, Perdeu(so));
        Assert.AreEqual(18 + ElementosDaUnidade.DanoDoCorte, Perdeu(ferida));
    }

    [UnityTest]
    public IEnumerator Should_CloseWoundWithOneBigHit_WhenBleedingMeetsFire([Values] bool fogoPrimeiro)
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        if (fogoPrimeiro) Por(u, Fogo);
        Por(u, Elemento.Sangramento);
        if (!fogoPrimeiro) Por(u, Fogo);
        Assert.AreEqual(ElementosDaUnidade.DanoAoCauterizar, Perdeu(u));
        Assert.IsFalse(Tem(u, Elemento.Sangramento) || Tem(u, Fogo), "um dano so");
    }

    [UnityTest]
    public IEnumerator Should_PutOutFire_WhenWet([Values] bool aguaPrimeiro)
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        if (aguaPrimeiro) Por(u, Elemento.Molhado);
        Por(u, Fogo);
        if (!aguaPrimeiro) Por(u, Elemento.Molhado);
        Assert.IsFalse(Tem(u, Fogo));
    }

    [UnityTest]
    public IEnumerator Should_MeltIntoWet_WhenFrozenMeetsFire()
    {
        UnidadeController u = Inimigo(0f);
        yield return new WaitForFixedUpdate();
        Por(u, Elemento.Molhado, Elemento.Frio);
        Por(u, Fogo);
        Assert.IsFalse(Gelada(u) || Tem(u, Fogo));
        Assert.IsTrue(Tem(u, Elemento.Molhado));
        yield return null;
        Assert.IsFalse(EstadoDaUnidade.De(u).Presa, "volta a andar");
    }

    [UnityTest]
    public IEnumerator Should_SetGroundOnFire_WhenOilMeetsFireOrShock([Values("fogo", "choque", "oleo por ultimo")] string caso)
    {
        UnidadeController u = Inimigo(0f), perto = Inimigo(1.5f), longe = Inimigo(8f);
        yield return new WaitForFixedUpdate();
        if (caso == "oleo por ultimo") Por(u, Fogo);
        Por(u, Elemento.Oleo);
        if (caso == "fogo") Por(u, Fogo);
        if (caso == "choque") Por(u, Elemento.Choque);
        Assert.IsFalse(Tem(u, Elemento.Oleo), "o oleo queimou");
        yield return Ate(() => Tem(perto, Fogo), 1f);
        Assert.IsTrue(Tem(u, Fogo) && Tem(perto, Fogo), "queima quem esta em cima");
        Assert.IsFalse(Tem(longe, Fogo));
    }

    [UnityTest]
    public IEnumerator Should_JumpBetweenWetEnemies_WhenShocked()
    {
        UnidadeController a = Inimigo(0f), b = Inimigo(4f), c = Inimigo(8f), seco = Inimigo(2f), longe = Inimigo(20f);
        yield return new WaitForFixedUpdate();
        foreach (UnidadeController u in new[] { a, b, c, longe }) Por(u, Elemento.Molhado);
        Por(a, Elemento.Choque);
        foreach (UnidadeController u in new[] { a, b, c })
        {
            Assert.AreEqual(Combinacoes.DanoDaCorrente, Perdeu(u), "pula de um para o outro");
            Assert.IsTrue(Tem(u, Elemento.Choque) && !Tem(u, Elemento.Molhado));
        }
        Assert.AreEqual(0, Perdeu(seco));
        Assert.AreEqual(0, Perdeu(longe));
    }

    [UnityTest]
    public IEnumerator Should_Shatter_OnlyWhenHitIsStrong()
    {
        UnidadeController u = Inimigo(0f), perto = Inimigo(2f);
        yield return new WaitForFixedUpdate();
        Bater(u, TipoDanoCombate.Fisico, Combinacoes.GolpeForte);
        Assert.AreEqual(0, Perdeu(perto), "sem gelo nao estilhaca");
        Por(u, Elemento.Molhado, Elemento.Frio);
        Bater(u, TipoDanoCombate.Fisico, Combinacoes.GolpeForte - 1);
        Assert.IsTrue(Gelada(u), "golpe fraco nao quebra");
        Bater(u, TipoDanoCombate.Fisico, Combinacoes.GolpeForte);
        Assert.IsFalse(Gelada(u));
        Assert.AreEqual(Combinacoes.DanoDoEstilhaco + 3 * Combinacoes.GolpeForte - 1, Perdeu(u));
        Assert.AreEqual(Combinacoes.DanoDoEstilhaco / 2, Perdeu(perto));
    }

    private static TiroDeTorre Atirar(TipoRaca raca, float de, UnidadeController alvo, int dano = 10)
    {
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = raca });
        return TiroDeTorre.Criar(new Vector3(de, 1f), alvo.transform, TipoTorre.Besta, dano, null, 1f);
    }

    [UnityTest]
    public IEnumerator Should_PierceNeighbourArmor_WhenCannonHitsFrozen([Values(TipoRaca.Anao, TipoRaca.Goblin)] TipoRaca raca)
    {
        UnidadeController u = Inimigo(0f), perto = Inimigo(2f);
        var armadura = perto.gameObject.AddComponent<ResistenciaDano>();
        armadura.resistenciaFisica = .5f;
        yield return new WaitForFixedUpdate();
        Por(u, Elemento.Molhado, Elemento.Frio);
        TiroDeTorre tiro = Atirar(raca, -3f, u);
        yield return Ate(() => tiro == null, 2f);
        Assert.AreEqual(raca == TipoRaca.Anao, armadura.Rachada, "so o canhao");
        Assert.AreEqual(raca == TipoRaca.Anao, !Gelada(u));
    }

    [UnityTest]
    public IEnumerator Should_SpreadArrow_WhenItCrossesTornado()
    {
        UnidadeController alvo = Inimigo(12f), atras = Inimigo(-3f, 1000, .62f);
        yield return new WaitForFixedUpdate();
        AreaDeEfeito.Criar(TipoArea.Tornado, Vector2.zero, 1.6f, 6f, fere: false);
        TiroDeTorre tiro = Atirar(TipoRaca.Goblin, -6f, alvo, 10);
        int copias = 0;
        yield return Ate(() => (copias = Mathf.Max(copias, Object.FindObjectsByType<FlechaNoMapa>(FindObjectsSortMode.None).Count(f => f.name == "CopiaDeFlecha"))) == 0 == false, 2f);
        Assert.AreEqual(FlechaNoMapa.Copias, copias);
        yield return Ate(() => Object.FindFirstObjectByType<FlechaNoMapa>() == null, 3f);
        Assert.AreEqual(10, Perdeu(alvo), "a flecha original segue");
        Assert.Greater(Perdeu(atras), 0, "uma copia pega quem estava fora da mira");
        Assert.IsTrue(tiro == null);
    }

    [UnityTest]
    public IEnumerator Should_CarryFireOrPoison_WhenArrowCrossesArea([Values(TipoArea.Fogo, TipoArea.Veneno, TipoArea.TornadoDeFogo, TipoArea.TornadoDeVeneno)] TipoArea area)
    {
        UnidadeController alvo = Inimigo(8f);
        yield return new WaitForFixedUpdate();
        AreaDeEfeito.Criar(area, Vector2.zero, 1.6f, 6f, fere: false);
        TiroDeTorre tiro = Atirar(TipoRaca.Humano, -6f, alvo);
        yield return Ate(() => tiro == null, 2f);
        bool fogo = area is TipoArea.Fogo or TipoArea.TornadoDeFogo;
        Assert.AreEqual(fogo, Tem(alvo, Fogo));
        Assert.AreEqual(!fogo, Tem(alvo, Veneno));
    }

    [UnityTest]
    public IEnumerator Should_TurnTornado_WhenItTouchesFireOrPoison([Values] bool fogo, [Values] bool noChao)
    {
        UnidadeController u = Inimigo(1f);
        yield return new WaitForFixedUpdate();
        if (noChao) AreaDeEfeito.Criar(fogo ? TipoArea.Fogo : TipoArea.Veneno, Vector2.zero, 1.6f, 1f, fere: false);
        else Por(u, fogo ? Fogo : Veneno);
        AreaDeEfeito t = AreaDeEfeito.Criar(TipoArea.Tornado, Vector2.zero, 1.6f, 4f);
        yield return null;
        yield return null;
        Assert.AreEqual(fogo ? TipoArea.TornadoDeFogo : TipoArea.TornadoDeVeneno, t.Tipo);
        Assert.IsTrue(Tem(u, fogo ? Fogo : Veneno));
        Assert.Greater(Perdeu(u), 0);
    }

    [UnityTest]
    public IEnumerator Should_ChaseEnemies_AndVanish()
    {
        UnidadeController u = Inimigo(5f);
        yield return new WaitForFixedUpdate();
        AreaDeEfeito t = AreaDeEfeito.Criar(TipoArea.Tornado, Vector2.zero, 1f, 1f);
        yield return new WaitForSeconds(.7f);
        Assert.Greater(t.transform.position.x, .5f);
        yield return new WaitForSeconds(.6f);
        Assert.IsTrue(t == null);
        Assert.IsEmpty(AreaDeEfeito.Ativas);
        Assert.AreEqual(0, Perdeu(u), "nao chegou");
    }

    [UnityTest]
    public IEnumerator Should_WalkToNextEnemy_AfterPassingFirst()
    {
        Inimigo(.5f);
        UnidadeController segundo = Inimigo(3f);
        yield return new WaitForFixedUpdate();
        AreaDeEfeito.Criar(TipoArea.TornadoDeFogo, Vector2.zero, 1f, 6f);
        yield return Ate(() => Tem(segundo, Fogo), 4f);
        Assert.IsTrue(Tem(segundo, Fogo), "nao fica parado no primeiro");
    }

    [UnityTest]
    public IEnumerator Should_ReleaseElement_WhenAbilityRolls([Values] bool sorte, [Values(StatTalento.ChanceQueimar, StatTalento.ChanceEnvenenar, StatTalento.ChanceFrio, StatTalento.ChanceChoque, StatTalento.ChanceOleo, StatTalento.ChanceSangrar, StatTalento.ChanceMolhar, StatTalento.ChanceTornado, StatTalento.ChanceSangrarEmVolta)] StatTalento stat)
    {
        UnidadeController u = Inimigo(0f), perto = Inimigo(1.5f);
        yield return new WaitForFixedUpdate();
        UnidadeModificadores.Sortear(new TalentEffectEntry { stat = stat, valorPercentual = sorte ? 100f : 0f }, u);
        bool saiu = stat switch
        {
            StatTalento.ChanceQueimar => Tem(u, Fogo),
            StatTalento.ChanceEnvenenar => Tem(u, Veneno),
            StatTalento.ChanceFrio => Tem(u, Elemento.Frio),
            StatTalento.ChanceChoque => Tem(u, Elemento.Choque),
            StatTalento.ChanceOleo => Tem(u, Elemento.Oleo),
            StatTalento.ChanceSangrar => Tem(u, Elemento.Sangramento),
            StatTalento.ChanceMolhar => Tem(u, Elemento.Molhado),
            StatTalento.ChanceTornado => AreaDeEfeito.Ativas.Any(a => a.Tipo == TipoArea.Tornado),
            _ => Tem(u, Elemento.Sangramento) && Tem(perto, Elemento.Sangramento)
        };
        Assert.AreEqual(sorte, saiu);
    }

    [UnityTest]
    public IEnumerator Should_GiveLearnedAbility_ToBoughtTroopsAndTowers()
    {
        var d = new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin };
        d.NormalizarTalentos();
        d.talentos.nosDesbloqueados.AddRange(new[] { "gob_boca_suja", "gob_barril" });
        PerfilJogadorAtivo.DefinirPerfil(d);
        UnidadeController tropa = Inimigo(-20f), alvo = Inimigo(0f, 100000), rival = Inimigo(20f);
        var id = tropa.gameObject.AddComponent<UnidadeIdentidade>();
        (id.raca, id.subtipo) = (TipoRaca.Goblin, UnidadeSubtipo.Lanceiro);
        tropa.DefinirFaccaoParaSpawn(Faccao.Jogador);
        yield return new WaitForFixedUpdate();
        for (int i = 0; i < 200 && !Tem(alvo, Veneno); i++) tropa.GolpePegou(alvo);
        Assert.IsTrue(Tem(alvo, Veneno), "a tropa comprada nasce com a habilidade");
        for (int i = 0; i < 200 && !Tem(rival, Elemento.Oleo); i++) ModificadoresPartidaTalentos.NoTiroDeTorre(rival);
        Assert.IsTrue(Tem(rival, Elemento.Oleo));
        Assert.IsFalse(Tem(rival, Veneno), "habilidade de tropa nao vale na torre");
    }

    [UnityTest]
    public IEnumerator Should_Bleed_WhenAnyAssassinHits([Values] TipoRaca raca, [Values] Faccao lado, [Values(UnidadeSubtipo.Assassino, UnidadeSubtipo.Guerreiro)] UnidadeSubtipo classe)
    {
        UnidadeController autor = Inimigo(-20f), alvo = Inimigo(0f);
        autor.faccao = lado;
        var id = autor.gameObject.AddComponent<UnidadeIdentidade>();
        (id.raca, id.subtipo) = (raca, classe);
        yield return new WaitForFixedUpdate();
        float antes = ElementoDaClasse.Chance;
        try
        {
            ElementoDaClasse.Chance = 0f;
            autor.GolpePegou(alvo);
            Assert.IsFalse(Tem(alvo, Elemento.Sangramento), "e chance, nao certeza");
            ElementoDaClasse.Chance = 1f;
            autor.GolpePegou(alvo);
        }
        finally { ElementoDaClasse.Chance = antes; }
        Assert.AreEqual(classe == UnidadeSubtipo.Assassino, Tem(alvo, Elemento.Sangramento), "so o assassino, de qualquer raca");
    }

    private static readonly object[] ElementoPorClasse =
    {
        new object[] { TipoRaca.Goblin, UnidadeSubtipo.Mago, null, Veneno }, new object[] { TipoRaca.Goblin, UnidadeSubtipo.Feiticeira, null, Veneno },
        new object[] { TipoRaca.Humano, UnidadeSubtipo.Feiticeira, Elemento.Choque, null }, new object[] { TipoRaca.Elfo, UnidadeSubtipo.Mago, Elemento.Frio, null },
        new object[] { TipoRaca.Anao, UnidadeSubtipo.Mago, null, TipoEfeitoStatusDot.Queimadura }, new object[] { TipoRaca.Goblin, UnidadeSubtipo.Lanceiro, null, Veneno },
        new object[] { TipoRaca.Humano, UnidadeSubtipo.Arqueiro, null, TipoEfeitoStatusDot.Queimadura }, new object[] { TipoRaca.Anao, UnidadeSubtipo.Bucaneiro, Elemento.Oleo, null },
        new object[] { TipoRaca.Humano, UnidadeSubtipo.Guerreiro, null, null }, new object[] { TipoRaca.Elfo, UnidadeSubtipo.Mineiro, null, null }
    };

    [Test]
    public void Should_GiveOnlyTheElementOfTheClass([ValueSource(nameof(ElementoPorClasse))] object[] caso)
    {
        UnidadeController autor = Inimigo(-20f), alvo = Inimigo(0f);
        var id = autor.gameObject.AddComponent<UnidadeIdentidade>();
        (id.raca, id.subtipo) = ((TipoRaca)caso[0], (UnidadeSubtipo)caso[1]);
        float antes = ElementoDaClasse.Chance;
        try
        {
            ElementoDaClasse.Chance = 0f;
            autor.GolpePegou(alvo);
            ElementoDaClasse.Chance = 1f;
            UnidadeController limpo = Inimigo(5f);
            foreach (Elemento e in System.Enum.GetValues(typeof(Elemento))) Assert.IsFalse(Tem(alvo, e), "sem sorte, nada");
            autor.GolpePegou(limpo);
            foreach (Elemento e in System.Enum.GetValues(typeof(Elemento))) Assert.AreEqual(e.Equals(caso[2]), Tem(limpo, e), $"{e}");
            foreach (TipoEfeitoStatusDot t in new[] { Veneno, TipoEfeitoStatusDot.Queimadura }) Assert.AreEqual(t.Equals(caso[3]), Tem(limpo, t), $"{t}");
        }
        finally { ElementoDaClasse.Chance = antes; }
    }

    [Test]
    public void Should_HaveIconAndTextForEveryAbility([Values] TipoRaca raca)
    {
        TalentNodeEntry[] nos = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null).ObterNos(raca);
        Assert.IsNotEmpty(nos);
        CollectionAssert.AllItemsAreUnique(nos.Select(n => n.id));
        foreach (TalentNodeEntry n in nos)
        {
            Assert.IsNotNull(n.icone, n.id);
            Assert.IsNotEmpty(n.descricaoTooltip, n.id);
            foreach (TalentEffectEntry e in n.efeitos.Where(e => e.stat >= StatTalento.ChanceQueimar))
                StringAssert.Contains(e.valorPercentual + "%", n.descricaoTooltip, "o texto diz a chance certa");
        }
    }

    [Test]
    public void Should_HaveDrawing_ForEveryNewEffect([Values("frio", "gelado", "choque", "oleo", "sangra", "molhado", "tornado", "tornadofogo", "tornadoveneno", "estilhaco", "vapor", "estalo", "raio")] string nome)
        => Assert.Greater(FolhaDeSprites.Quadros(FolhaDeSprites.Elementos, nome).Length, 3);
}
