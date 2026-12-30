using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>
/// Protege o visual por raça:
/// - o castelo e as torres usam a arte da raça do jogador
/// - o castelo troca de estado com a vida e deixa a ruína ao cair
/// - toda unidade é ordenada pelo pé, sem perder a ordem dos sprites filhos
/// </summary>
public class VisualPorRacaTests
{
    [TearDown]
    public void Teardown()
    {
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    private static Sprite[] Sprites(int n)
    {
        var tex = new Texture2D(4, 4);
        return Enumerable.Range(0, n).Select(_ => Sprite.Create(tex, new Rect(0, 0, 4, 4), Vector2.one * 0.5f, 1f)).ToArray();
    }

    private static void Jogar(TipoRaca raca) => PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = raca });

    [UnityTest]
    public IEnumerator Should_ShowRaceCastle_ThenDamaged_ThenRuin()
    {
        Jogar(TipoRaca.Elfo);
        Sprite[] castelos = Sprites(12), sombras = Sprites(12);
        var go = new GameObject("Castelo");
        go.SetActive(false);
        go.AddComponent<SpriteRenderer>();
        var castelo = go.AddComponent<EstruturasController>();
        castelo.vidaMaxima = 100;
        castelo.faccao = Faccao.Inimigo; // evita o GameOver
        go.AddComponent<VisualCastelo>().Configurar(castelos, sombras, Sprites(6));
        go.SetActive(true);
        yield return null;

        var sr = go.GetComponent<SpriteRenderer>();
        Assert.AreEqual(castelos[6], sr.sprite, "elfo inteiro");
        castelo.AplicarDanoSomenteVida(49);
        Assert.AreEqual(castelos[6], sr.sprite, "51 de vida ainda e inteiro");
        castelo.AplicarDanoSomenteVida(1);
        Assert.AreEqual(castelos[7], sr.sprite, "metade da vida: danificado");
        castelo.AplicarDanoSomenteVida(50);
        yield return null;

        Assert.IsTrue(go == null, "o castelo some como antes");
        GameObject ruina = GameObject.Find("RuinaDoCastelo");
        Assert.IsNotNull(ruina);
        CollectionAssert.IsSubsetOf(new[] { castelos[8], sombras[8] }, ruina.GetComponentsInChildren<SpriteRenderer>().Select(s => s.sprite).ToArray());
    }

    [Test]
    public void Should_ShowRaceTower_InMapAndInHudIcon([Values] TipoRaca raca)
    {
        Jogar(raca);
        var go = new GameObject("Torre");
        go.SetActive(false);
        go.AddComponent<SpriteRenderer>();
        var arma = new GameObject("Arma").AddComponent<SpriteRenderer>();
        arma.transform.SetParent(go.transform);
        var visual = go.AddComponent<VisualTorre>();
        TipoTorre tipo = TorresDaRaca.De(raca)[2];
        visual.Configurar(tipo, arma);
        Sprite corpo = FolhaDeSprites.Um("Torres/" + raca.ToString().ToLowerInvariant(), $"corpo_{tipo.ToString().ToLowerInvariant()}_0");
        Assert.IsNotNull(corpo);
        Assert.AreEqual(corpo, UtilSpritesPrefab.ObterSpritePrincipal(go), "icone e previa");
        go.SetActive(true);
        Assert.AreEqual(corpo, go.GetComponent<SpriteRenderer>().sprite);
        Assert.IsNotNull(arma.sprite);
        visual.Nivel = 3;
        Assert.AreNotEqual(corpo, go.GetComponent<SpriteRenderer>().sprite, "muda ao melhorar");
    }

    [Test]
    public void Should_SortEveryUnitByFeet_KeepingChildOrder()
    {
        var go = new GameObject("Unidade");
        go.SetActive(false);
        go.transform.position = new Vector3(0f, 5f, 0f);
        go.AddComponent<Rigidbody2D>().gravityScale = 0f;
        var raiz = go.AddComponent<SpriteRenderer>();
        raiz.sprite = Sprites(1)[0]; // arte antiga: 4 unidades de altura, pivo no meio
        raiz.sortingOrder = 1;
        var filho = new GameObject("Capa").AddComponent<SpriteRenderer>();
        filho.transform.SetParent(go.transform);
        filho.sortingOrder = 2;
        go.AddComponent<UnidadeController>();
        go.SetActive(true);

        Assert.AreEqual(OrdemPorProfundidade.Calcular(3f), raiz.sortingOrder, "conta pelo pe, nao pelo meio");
        Assert.AreEqual(raiz.sortingOrder + 1, filho.sortingOrder);
    }

#if UNITY_EDITOR
    [UnityTest]
    public IEnumerator Should_ChaseAndHitEnemy_WhenPlayerPlacesWarrior(
        [Values("Goblins/GoblinGuerreiro_Prefab", "Anoes/AnaoGuerreiro")] string guerreiro)
    {
        T Criar<T>(string prefab, Vector3 onde, Faccao faccao) where T : UnidadeController
        {
            var u = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>(prefab), onde, Quaternion.identity).GetComponent<T>();
            u.DefinirFaccaoParaSpawn(faccao);
            return u;
        }
        var goblin = Criar<UnidadeController>($"Assets/Prefabs/Characters/{guerreiro}.prefab", Vector3.zero, Faccao.Jogador);
        var orc = Criar<UnidadeController>("Assets/Sprites/Npc/Orc/MobOrc.prefab", new Vector3(5f, 0f), Faccao.Inimigo);
        Object.Destroy(orc.GetComponent<SistemaIAUnidade>()); // quem vai atras e o goblin
        yield return null;
        int vida = orc.GetVidaAtual();
        for (float t = 0f; t < 6f && orc.GetVidaAtual() == vida; t += Time.deltaTime) yield return null;

        Assert.Greater(goblin.transform.position.x, 1f, "correu ate o inimigo");
        Assert.Less(orc.GetVidaAtual(), vida, "acertou o golpe");
    }
#endif
}
