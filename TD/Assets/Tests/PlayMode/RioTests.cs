using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Protege o rio: a pé só se atravessa pela ponte, seja na estrada, perseguindo ou patrulhando; voador passa por cima.</summary>
public class RioTests
{
    private static readonly Vector2 PontaA = new(-4f, 0f), PontaB = new(4f, 0f);

    [SetUp]
    public void Montar()
    {
        var go = new GameObject("Rio") { layer = LayerMask.NameToLayer("Water") };
        go.AddComponent<Rio>().Configurar(new Vector2[] { new(0, 30), new(0, 10), new(0, 1), new(0, -1), new(0, -10), new(0, -30) }, PontaA, PontaB);
        Physics2D.SyncTransforms();
    }

    [TearDown]
    public void Limpar()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) Object.DestroyImmediate(go);
    }

    [Test]
    public void Should_GoThroughBridge_OnlyWhenTargetIsAcross()
    {
        Assert.AreEqual(new Vector2(-9, 3), Rio.Caminho(new(-8, 8), new(-9, 3)), "mesma margem: vai reto");
        Assert.AreEqual(PontaA, Rio.Caminho(new(-8, 8), new(8, 8)), "outra margem: primeiro a entrada da ponte");
        Assert.AreEqual(PontaB, Rio.Caminho(PontaA, new(8, 8)), "na entrada: atravessa");
        Assert.AreEqual(PontaB, Rio.Caminho(new(0.5f, 0), new(8, 8)), "sobre a água: termina de atravessar");
        Assert.AreEqual(new Vector2(8, 8), Rio.Caminho(new(4, 0), new(8, 8)), "do outro lado: vai reto");
        Assert.AreEqual(new Vector2(1, 0), Rio.Caminho(new(-2, 0), new(1, 0)), "luta em cima da ponte");
    }

    private static UnidadeController Criar(Vector2 onde, Faccao faccao)
    {
        var go = new GameObject("Unidade " + faccao) { layer = LayerMask.NameToLayer(faccao == Faccao.Jogador ? "Jogador" : "Inimigo") };
        go.transform.position = onde;
        go.AddComponent<Rigidbody2D>().gravityScale = 0f;
        go.AddComponent<CircleCollider2D>().radius = 0.4f;
        go.AddComponent<MovimentoUnidade>().raioUnidade = 0.4f;
        var u = go.AddComponent<UnidadeController>();
        u.vidaMaxima = 1000;
        u.SincronizarVidaAposSpawn();
        u.faccao = faccao;
        return u;
    }

    // Anda até chegar perto do destino e diz se algum passo caiu na água fora da ponte.
    private static IEnumerator Atravessar(Component quem, Vector2 destino, bool peloRio)
    {
        bool molhou = false;
        Time.timeScale = 4f;
        for (int i = 0; i < 700 && Vector2.Distance(quem.transform.position, destino) > 2.5f; i++)
        {
            yield return new WaitForFixedUpdate();
            Vector2 p = quem.transform.position;
            molhou |= Mathf.Abs(p.x) < 1f && Mathf.Abs(p.y) > 2f;
        }
        Time.timeScale = 1f;
        Assert.LessOrEqual(Vector2.Distance(quem.transform.position, destino), 2.5f, "chega ao destino");
        Assert.AreEqual(peloRio, molhou, "passou pela água");
    }

    [UnityTest]
    public IEnumerator Should_ChaseEnemy_ByTheBridge()
    {
        var alvo = Criar(new(5, 7), Faccao.Jogador);
        var orc = Criar(new(-5, 7), Faccao.Inimigo);
        orc.gameObject.AddComponent<SistemaIAUnidade>().alcanceDeteccao = 30f;
        yield return Atravessar(orc, alvo.transform.position, false);
    }

    [UnityTest]
    public IEnumerator Should_ReturnToRoute_ByTheBridge()
    {
        var orc = Criar(new(-5, 7), Faccao.Inimigo);
        var rota = new GameObject("Rota").transform;
        new GameObject("Ponto").transform.SetParent(rota);
        rota.GetChild(0).position = new Vector2(6, 7);
        orc.GetComponent<MovimentoUnidade>().DefinirRota(rota);
        yield return Atravessar(orc, new(6, 7), false);
    }

    [UnityTest]
    public IEnumerator Should_Patrol_ByTheBridge()
    {
        var aliado = Criar(new(-5, 7), Faccao.Jogador);
        var patrulha = aliado.gameObject.AddComponent<PatrulhaUnidade>();
        patrulha.DefinirPontoA(new(-5, 7));
        patrulha.DefinirPontoB(new(6, 7));
        yield return Atravessar(aliado, new(6, 7), false);
    }

    [UnityTest]
    public IEnumerator Should_FlyOverRiver()
    {
        var harpia = Criar(new(-5, 7), Faccao.Inimigo);
        var castelo = new GameObject("Castelo").transform;
        castelo.position = new Vector2(6, 7);
        harpia.GetComponent<MovimentoUnidade>().DefinirDestino(castelo);
        yield return Atravessar(harpia, castelo.position, true);
    }
}
