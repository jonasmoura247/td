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
/// - o trabalhador dá um golpe na porta da mina antes de entrar
/// </summary>
public class AtaquesDasRacasTests
{
    private const string P = "Assets/Prefabs/Characters/", S = "Assets/Sprites/Racas/";

    [TearDown]
    public void Teardown()
    {
        ElementoDaClasse.Chance = 0.2f;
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
        ElementoDaClasse.Chance = 0f; // o óleo do bucaneiro em quem já queima explode e também espalha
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
        float antes = ElementoDaClasse.Chance;
        ElementoDaClasse.Chance = 1f;
        UnidadeController alvo = Alvo(new Vector3(-8f, 0f));
        alvo.vidaMaxima = 1000;
        alvo.SincronizarVidaAposSpawn();
        Criar(S + "Elfos/" + elfo, Vector3.zero, Faccao.Jogador);
        try { for (float t = 0f; t < 4f && !ElementosDaUnidade.Tem(alvo, Elemento.Sangramento); t += Time.deltaTime) yield return null; }
        finally { ElementoDaClasse.Chance = antes; }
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
    public IEnumerator Should_WorkOnce_AtTheMineDoor([Values(
        S + "Anoes/AnaoMineiro", S + "Anoes/AnaoMineiroFeminina", S + "Elfos/ElfoMineiro", S + "Elfos/ElfoMineiroFeminina",
        S + "Goblins/GoblinMineiro", S + "Goblins/GoblinMineiroFeminina", P + "Humanos/HumanoMineiro", P + "Humanos/HumanoMineiroFeminina")] string prefab)
    {
        new GameObject("Mina") { transform = { position = new Vector3(2f, 0f) } }.AddComponent<MinaDeOuro>();
        var anim = Criar(prefab, Vector3.zero, Faccao.Jogador).GetComponent<AnimadorCriatura>();
        for (float t = 0f; t < 2f && anim.Acao != AcaoCriatura.Atacar; t += Time.deltaTime) yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, anim.Acao);
        Assert.AreEqual(3, anim.Direcao, "de costas para nós, virado para a porta");
    }
}
#endif
