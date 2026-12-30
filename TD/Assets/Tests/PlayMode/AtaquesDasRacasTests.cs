#if UNITY_EDITOR
using System.Collections;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>
/// Protege o ataque das unidades das raças, nos prefabs do jogo:
/// - quem o jogador coloca no mapa ataca o inimigo ao alcance, com a animação
/// - o tiro só sai no momento do golpe, e fere o alvo ao chegar
/// - o mineiro bate a picareta enquanto minera
/// </summary>
public class AtaquesDasRacasTests
{
    private const string P = "Assets/Prefabs/Characters/", S = "Assets/Sprites/Racas/";

    [TearDown]
    public void Teardown()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    private static UnidadeController Criar(string prefab, Vector3 onde, Faccao faccao)
    {
        var u = Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(prefab + ".prefab"), onde, Quaternion.identity).GetComponent<UnidadeController>();
        u.DefinirFaccaoParaSpawn(faccao);
        return u;
    }

    private static UnidadeController Alvo(Vector3 onde)
    {
        var go = new GameObject("Alvo") { layer = LayerMask.NameToLayer("Inimigo") };
        go.transform.position = onde;
        go.AddComponent<CircleCollider2D>();
        var u = go.AddComponent<UnidadeController>();
        u.faccao = Faccao.Inimigo;
        return u;
    }

    private static int Tiros() => Object.FindObjectsByType<LancaProjetil>(FindObjectsSortMode.None).Length
        + Object.FindObjectsByType<FireballProjetil>(FindObjectsSortMode.None).Length;

    [UnityTest]
    public IEnumerator Should_ShootOnHitFrame_AndHurtEnemy([Values(
        S + "Humanos/HumanoArqueiro", S + "Humanos/HumanoArqueiroFeminina", S + "Humanos/HumanoFeiticeira", S + "Humanos/HumanoFeiticeiraFeminina",
        P + "Goblins/GoblinLanceiro", P + "Goblins/GoblinLanceiroFeminina", P + "Goblins/GoblinFeiticeiro", P + "Goblins/GoblinFeiticeiroFeminina",
        P + "Anoes/AnaoMago", P + "Anoes/AnaoMagoFeminina", P + "Anoes/AnaoBucaneiro", P + "Anoes/AnaoBucaneiroFeminina",
        P + "Elfos/ElfoMago", P + "Elfos/ElfoMagoFeminina", S + "Elfos/ElfoAssassinoAliado", S + "Elfos/ElfoAssassinoFemininaAliado")] string prefab)
    {
        UnidadeController alvo = Alvo(new Vector3(-8f, 0f)), u = Criar(prefab, Vector3.zero, Faccao.Jogador);
        var anim = u.GetComponent<AnimadorCriatura>();
        for (float t = 0f; t < 2f && anim.Acao != AcaoCriatura.Atacar; t += Time.deltaTime) yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, anim.Acao, "comecou a atacar");
        Assert.AreEqual(5, anim.Direcao, "virado para o alvo, a esquerda");
        Assert.AreEqual(0, Tiros(), "ainda armando o golpe");
        for (float t = 0f; t < 1f && Tiros() == 0; t += Time.deltaTime) yield return null;
        Assert.AreEqual(1, Tiros());
        Assert.AreEqual(100, alvo.GetVidaAtual());
        for (float t = 0f; t < 2f && alvo.GetVidaAtual() == 100; t += Time.deltaTime) yield return null;
        Assert.Less(alvo.GetVidaAtual(), 100, "o tiro acertou");
    }

    [UnityTest]
    public IEnumerator Should_SpreadFire_OnlyWhenDwarfMageHits([Values("AnaoMago", "AnaoBucaneiro")] string anao)
    {
        UnidadeController alvo = Alvo(new Vector3(-8f, 0f)), vizinho = Alvo(new Vector3(-8.5f, 0.5f));
        Criar(P + "Anoes/" + anao, Vector3.zero, Faccao.Jogador);
        yield return null;
        var fogo = AssetDatabase.LoadAssetAtPath<DefinicaoDanoPorTempoSO>("Assets/Data/Combate/DefinicaoQueimaduraGoblin.asset");
        ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(fogo, 1f, 20);
        ControladorEfeitosStatusUnidade dele = ControladorEfeitosStatusUnidade.De(vizinho);
        for (float t = 0f; t < 3f && !dele.Tem(TipoEfeitoStatusDot.Queimadura); t += Time.deltaTime) yield return null;
        Assert.AreEqual(anao == "AnaoMago", dele.Tem(TipoEfeitoStatusDot.Queimadura));
    }

    [UnityTest]
    public IEnumerator Should_Bleed_WhenArrowOfRealAssassinHits([Values("ElfoAssassinoAliado", "ElfoAssassinoFemininaAliado")] string elfo)
    {
        float antes = ElementoDaClasse.ChanceDoAssassino;
        ElementoDaClasse.ChanceDoAssassino = 1f;
        UnidadeController alvo = Alvo(new Vector3(-8f, 0f));
        alvo.vidaMaxima = 1000;
        alvo.SincronizarVidaAposSpawn();
        Criar(S + "Elfos/" + elfo, Vector3.zero, Faccao.Jogador);
        try { for (float t = 0f; t < 4f && !ElementosDaUnidade.Tem(alvo, Elemento.Sangramento); t += Time.deltaTime) yield return null; }
        finally { ElementoDaClasse.ChanceDoAssassino = antes; }
        Assert.IsTrue(ElementosDaUnidade.Tem(alvo, Elemento.Sangramento));
    }

    [UnityTest]
    public IEnumerator Should_HitWithAnimation_WhenWarrior([Values("Anoes/AnaoGuerreiro", "Anoes/AnaoGuerreiroFeminina", "Goblins/GoblinGuerreiro_Prefab", "Goblins/GoblinGuerreiroFeminina", "Humanos/HumanoGuerreiro", "Humanos/HumanoGuerreiroFeminina")] string prefab)
    {
        UnidadeController alvo = Alvo(new Vector3(-1.5f, 0f)), u = Criar(P + prefab, Vector3.zero, Faccao.Jogador);
        var anim = u.GetComponent<AnimadorCriatura>();
        for (float t = 0f; t < 2f && anim.Acao != AcaoCriatura.Atacar; t += Time.deltaTime) yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, anim.Acao);
        Assert.AreEqual(100, alvo.GetVidaAtual(), "a arma ainda nao desceu");
        for (float t = 0f; t < 1f && alvo.GetVidaAtual() == 100; t += Time.deltaTime) yield return null;
        Assert.Less(alvo.GetVidaAtual(), 100);
    }

    [UnityTest]
    public IEnumerator Should_SwingPickaxe_WhileMining([Values(
        S + "Anoes/AnaoMineiro", S + "Anoes/AnaoMineiroFeminina", S + "Elfos/ElfoMineiro", S + "Elfos/ElfoMineiroFeminina",
        S + "Goblins/GoblinMineiro", S + "Goblins/GoblinMineiroFeminina", P + "Humanos/HumanoMineiro", P + "Humanos/HumanoMineiroFeminina")] string prefab)
    {
        var ouro = new GameObject("Ouro") { tag = "MinerioDeOuro" };
        ouro.transform.position = new Vector3(2f, 0f);
        ouro.AddComponent<MinerioDeOuro>();
        var anim = Criar(prefab, Vector3.zero, Faccao.Jogador).GetComponent<AnimadorCriatura>();
        for (float t = 0f; t < 2f && anim.Acao != AcaoCriatura.Atacar; t += Time.deltaTime) yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, anim.Acao);
        Assert.AreEqual(1, anim.Direcao, "virado para o ouro, a direita");
    }
}
#endif
