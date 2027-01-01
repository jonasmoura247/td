#if UNITY_EDITOR
using System.Collections;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>A Harpia nasce longe do castelo: tem de voar reto ate ele, sem seguir a estrada.</summary>
public class ComportamentoVoadorTests
{
    private GameObject _castelo, _harpia, _rota;

    [TearDown]
    public void Limpar()
    {
        Object.Destroy(_castelo);
        Object.Destroy(_harpia);
        Object.Destroy(_rota);
    }

    [UnityTest]
    public IEnumerator Should_FlyStraightToCastle_WhenSpawnedFarAway()
    {
        _castelo = new GameObject("Castelo", typeof(CasteloController));
        _rota = new GameObject("Rota");
        new GameObject("P0").transform.SetParent(_rota.transform);
        _rota.transform.GetChild(0).position = new Vector3(30f, 30f);
        _harpia = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Sprites/Npc/Harpia/MobHarpia.prefab"), new Vector3(30f, 0f), Quaternion.identity);
        _harpia.GetComponent<MovimentoUnidade>().DefinirRota(_rota.transform);

        for (float t = 0f; t < 1.5f; t += Time.deltaTime) yield return null;

        Assert.Less(_harpia.transform.position.x, 22f, "voou na direcao do castelo");
        Assert.AreEqual(0f, _harpia.transform.position.y, 1f, "em linha reta, sem seguir a rota");
    }
}

/// <summary>Quem luta de perto não acerta quem está no ar, dos dois lados; só por um instante, quando o voador desce para morder.</summary>
public class CorpoACorpoNoVoadorTests
{
    [SetUp]
    public void Preparar()
    {
        LogAssert.ignoreFailingMessages = true;
        new GameObject("Castelo", typeof(CasteloController)).transform.position = new Vector3(80f, 0f); // é para onde o voador vai
    }

    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
    }

    private static UnidadeController Mob(string nome, float x, bool ia = false)
    {
        UnidadeController u = HabilidadesTests.Mob($"{nome}/Mob{nome}", x, 0f, ia);
        u.DefinirFaccaoParaSpawn(Faccao.Inimigo); // como as ondas fazem: põe na camada do inimigo
        return u;
    }

    private static UnidadeController Guerreiro(float x)
    {
        const string caminho = "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab";
        var u = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(caminho), new Vector3(x, 0f), Quaternion.identity).GetComponent<UnidadeController>();
        u.vidaMaxima = 5000;
        u.DefinirFaccaoParaSpawn(Faccao.Jogador);
        PatrulhaUnidade.Preparar(u);
        return u;
    }

    [UnityTest]
    public IEnumerator Should_KnowWhoReallyFlies()
    {
        foreach (string nome in new[] { "Morcego", "MorcegoRei", "Abutre", "Gargula", "Vespa", "RainhaVespa", "Harpia", "RainhaHarpia", "Bruxa", "Dragao" })
        {
            UnidadeController u = Mob(nome, 0f);
            yield return null;
            yield return null;
            Assert.IsTrue(u.Voa, nome);
        }
        foreach (string nome in new[] { "Sapo", "Salamandra" })
        {
            UnidadeController u = Mob(nome, 0f);
            yield return null;
            yield return null;
            Assert.IsTrue(u.GetComponent<MovimentoUnidade>().Voa, nome + " ainda atravessa a agua");
            Assert.IsFalse(u.Voa, nome + " vai pelo chao");
        }
    }

    [UnityTest]
    public IEnumerator Should_MissFlyer_UnlessItJustBit([Values(Faccao.Jogador, Faccao.Inimigo)] Faccao lado)
    {
        UnidadeController deBaixo = HabilidadesTests.Tropa(0f), voador = Mob("MorcegoRei", 1f);
        yield return null;
        yield return null;
        deBaixo.faccao = lado;
        voador.faccao = lado == Faccao.Jogador ? Faccao.Inimigo : Faccao.Jogador;
        voador.enabled = false; // sem a habilidade, só a mordida
        int cheia = voador.GetVidaAtual();

        deBaixo.ExecutarAtaqueIA(voador);
        Assert.AreEqual(cheia, voador.GetVidaAtual(), "no ar a espada passa por baixo");

        voador.ExecutarAtaqueIA(deBaixo);
        yield return HabilidadesTests.Ate(() => deBaixo.GetVidaAtual() < 1000, 3f);
        Assert.IsTrue(deBaixo.Alcanca(voador), "desceu para morder");
        deBaixo.ExecutarAtaqueIA(voador);
        Assert.Less(voador.GetVidaAtual(), cheia, "da para revidar");

        yield return new WaitForSeconds(0.6f);
        int depois = voador.GetVidaAtual();
        deBaixo.ExecutarAtaqueIA(voador);
        Assert.AreEqual(depois, voador.GetVidaAtual(), "ja subiu de novo");
    }

    [UnityTest]
    public IEnumerator Should_FightBack_OnlyAgainstFlyerThatBites([Values("Morcego", "Vespa")] string nome)
    {
        UnidadeController guerreiro = Guerreiro(0f), voador = Mob(nome, 1.5f, ia: true);
        voador.vidaMaxima = 5000;
        yield return null;
        voador.vidaMaxima = 5000;
        voador.SincronizarVidaAposSpawn();
        yield return new WaitForSeconds(5f);
        Assert.Less(guerreiro.GetVidaAtual(), guerreiro.vidaMaxima, "o voador ataca");
        if (nome == "Morcego") Assert.Less(voador.GetVidaAtual(), 5000, "morde de perto: leva o troco");
        else Assert.AreEqual(5000, voador.GetVidaAtual(), "atira de cima: a espada nunca pega");
    }

    [UnityTest]
    public IEnumerator Should_LeaveFlyerAlone_AndFightWhoIsOnTheGround()
    {
        UnidadeController voador = Mob("Vespa", 1f), chao = Mob("Rato", 2.5f), guerreiro = Guerreiro(0f);
        yield return null;
        chao.vidaMaxima = 5000;
        chao.SincronizarVidaAposSpawn();
        var ia = guerreiro.GetComponent<SistemaIAUnidade>();
        yield return HabilidadesTests.Ate(() => ia.AlvoAtual == chao, 3f);
        yield return HabilidadesTests.Ate(() => chao.GetVidaAtual() < 5000, 4f);
        Assert.AreEqual(voador.vidaMaxima, voador.GetVidaAtual());
    }
}
#endif
