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
        Assert.AreEqual(900, alvo.GetVidaAtual());
        Assert.AreEqual(sim ? 900 : 1000, perto.GetVidaAtual());
        Assert.AreEqual(1000, terceiro.GetVidaAtual(), "so 2 inimigos");
    }

    [Test]
    public void Should_HurtPlantsAndBeastsMore_OnlyWithAxe([Values] bool sim)
    {
        Levar(sim, I.Machado);
        var p = Unidade<HeroiPirataController>(0f, Faccao.Jogador);
        Assert.AreEqual(sim ? 150 : 100, Golpe(p, Unidade<MobLobo>(1f, Faccao.Inimigo)));
        Assert.AreEqual(sim ? 150 : 100, Golpe(p, Unidade<MobEnt>(1f, Faccao.Inimigo)));
        Assert.AreEqual(100, Golpe(p, Unidade<MobEsqueleto>(1f, Faccao.Inimigo)));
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
    public void Should_ComposeHero_WithEveryWeaponAndHead([Values(null, I.Elmo, I.Mascara)] string cabeca, [Values(null, I.Espada, I.Machado)] string arma)
    {
        DadosAnimacaoCriatura d = VisualDoHeroi.Montar("Pirata", cabeca, arma);
        Assert.AreEqual((288, 36, 12), (d.quadros.Length, d.quadrosPorDirecao, d.danca.Length));
        Assert.AreSame(d, VisualDoHeroi.Montar("Pirata", cabeca, arma), "nao monta duas vezes");
        Assert.AreEqual(1, d.quadros.Concat(d.danca).Select(q => q.texture).Distinct().Count());
        Assert.AreNotSame(VisualDoHeroi.Montar("Pirata", I.Elmo, null).quadros[0].texture, VisualDoHeroi.Montar("Pirata", I.Mascara, null).quadros[0].texture);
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
        Assert.AreEqual("Pirata|elmo_ferro|machado_lenha", p.GetComponent<SpriteRenderer>().sprite.texture.name);
    }
}
