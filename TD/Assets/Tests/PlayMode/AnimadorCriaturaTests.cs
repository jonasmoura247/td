using System.Collections;
using System.Linq;
using System.Reflection;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>
/// Protege AnimadorCriatura e o momento do golpe:
/// - anda, ataca e volta a ficar parado, na direção certa
/// - com atraso, o dano só sai quando a arma acerta; sem atraso, continua imediato
/// - atacante morto ou alvo morto antes do golpe: sem dano
/// - ao morrer, deixa um corpo que some sozinho, sem segurar a unidade
/// </summary>
public class AnimadorCriaturaTests
{
    [TearDown]
    public void Teardown()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    private static DadosAnimacaoCriatura Dados()
    {
        var d = ScriptableObject.CreateInstance<DadosAnimacaoCriatura>();
        var tex = new Texture2D(1, 1);
        d.quadrosPorDirecao = 8;
        d.quadros = Enumerable.Range(0, 64).Select(_ => Sprite.Create(tex, new Rect(0, 0, 1, 1), Vector2.zero)).ToArray();
        d.acoes = Enumerable.Range(0, 4).Select(i => new DadosAnimacaoCriatura.Acao { inicio = i * 2, quantidade = 2, tempo = 0.2f }).ToArray();
        d.quadroDoGolpe = 1;
        return d;
    }

    private static UnidadeController Criar(Faccao faccao, DadosAnimacaoCriatura dados = null)
    {
        var go = new GameObject("Unidade");
        go.AddComponent<Rigidbody2D>().gravityScale = 0f;
        go.AddComponent<SpriteRenderer>();
        var u = go.AddComponent<UnidadeController>();
        u.faccao = faccao;
        u.vidaMaxima = 100;
        u.danoBase = 10;
        if (dados != null) go.AddComponent<AnimadorCriatura>().Configurar(dados);
        return u;
    }

    [UnityTest]
    public IEnumerator Should_WalkFacingVelocity_ThenStop()
    {
        DadosAnimacaoCriatura d = Dados();
        UnidadeController u = Criar(Faccao.Inimigo, d);
        var anim = u.GetComponent<AnimadorCriatura>();
        u.GetComponent<Rigidbody2D>().linearVelocity = Vector2.left * 3f;
        yield return null;
        yield return null;
        Assert.AreEqual(AcaoCriatura.Andar, anim.Acao);
        Assert.AreEqual(5, anim.Direcao);
        CollectionAssert.Contains(new[] { d.quadros[42], d.quadros[43] }, u.GetComponent<SpriteRenderer>().sprite);

        u.GetComponent<Rigidbody2D>().linearVelocity = Vector2.zero;
        yield return null;
        yield return null;
        Assert.AreEqual(AcaoCriatura.Parado, anim.Acao);
        Assert.AreEqual(5, anim.Direcao, "parado continua olhando para o mesmo lado");
    }

    [UnityTest]
    public IEnumerator Should_DealDamage_OnlyWhenWeaponHits()
    {
        UnidadeController atacante = Criar(Faccao.Inimigo, Dados()), alvo = Criar(Faccao.Jogador);
        yield return null;
        atacante.ExecutarAtaqueIA(alvo);
        yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, atacante.GetComponent<AnimadorCriatura>().Acao);
        Assert.AreEqual(100, alvo.GetVidaAtual(), "a arma ainda nao desceu");
        yield return new WaitForSeconds(0.25f);
        Assert.AreEqual(90, alvo.GetVidaAtual());
        yield return new WaitForSeconds(0.3f);
        Assert.AreEqual(90, alvo.GetVidaAtual(), "um golpe, um dano");
        Assert.AreEqual(AcaoCriatura.Parado, atacante.GetComponent<AnimadorCriatura>().Acao);
    }

    [UnityTest]
    public IEnumerator Should_DealDamageImmediately_WithoutNewAnimator()
    {
        UnidadeController atacante = Criar(Faccao.Inimigo), alvo = Criar(Faccao.Jogador);
        yield return null;
        atacante.ExecutarAtaqueIA(alvo);
        Assert.AreEqual(90, alvo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_NotDealDamage_WhenAttackerDiesBeforeHit()
    {
        UnidadeController atacante = Criar(Faccao.Inimigo, Dados()), alvo = Criar(Faccao.Jogador);
        yield return null;
        atacante.ExecutarAtaqueIA(alvo);
        atacante.ReceberDanoSemProcs(999);
        yield return new WaitForSeconds(0.3f);
        Assert.AreEqual(100, alvo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_NotThrow_WhenTargetIsGoneBeforeHit()
    {
        UnidadeController atacante = Criar(Faccao.Inimigo, Dados()), alvo = Criar(Faccao.Jogador);
        yield return null;
        atacante.ExecutarAtaqueIA(alvo);
        Object.Destroy(alvo.gameObject);
        yield return new WaitForSeconds(0.3f);
        LogAssert.NoUnexpectedReceived();
    }

    [UnityTest]
    public IEnumerator Should_SpeedUpAttack_ForFastAttackers()
    {
        UnidadeController u = Criar(Faccao.Inimigo, Dados());
        typeof(UnidadeController).GetField("intervaloAtaque", BindingFlags.NonPublic | BindingFlags.Instance).SetValue(u, 0.2f);
        yield return null;
        u.NotificarAtaque();
        Assert.AreEqual(0.1f, u.AtrasoDoGolpe, 0.001f, "a animacao de 0,4 s precisa caber em 0,2 s");
    }

    [UnityTest]
    public IEnumerator Should_LeaveBody_ThatDisappears_WithoutHoldingUnit()
    {
        UnidadeController u = Criar(Faccao.Inimigo, Dados());
        yield return null;
        u.ReceberDanoSemProcs(999);
        Assert.IsNotNull(Object.FindFirstObjectByType<CorpoCaindo>());
        yield return new WaitForSeconds(0.2f);
        Assert.IsTrue(u == null, "a unidade some no tempo de sempre (a onda depende disso)");
        Assert.IsNotNull(Object.FindFirstObjectByType<CorpoCaindo>(), "o corpo continua");
        yield return new WaitForSeconds(2f);
        Assert.IsNull(Object.FindFirstObjectByType<CorpoCaindo>());
    }

    [UnityTest]
    public IEnumerator Should_DamageCastle_OnHitFrame()
    {
        var castelo = new GameObject("Castelo").AddComponent<CasteloController>();
        castelo.faccao = Faccao.Jogador;
        castelo.vidaMaxima = 1000;
        UnidadeController u = Criar(Faccao.Inimigo, Dados());
        u.chanceCritico = 0f;
        u.gameObject.AddComponent<CircleCollider2D>();
        u.gameObject.layer = LayerMask.NameToLayer("Inimigo");
        var anim = u.GetComponent<AnimadorCriatura>();
        float limite = Time.time + 1f;
        while (anim.Acao != AcaoCriatura.Atacar && Time.time < limite) yield return null;
        Assert.AreEqual(AcaoCriatura.Atacar, anim.Acao);
        Assert.AreEqual(1000, castelo.GetVidaAtual());
        yield return new WaitForSeconds(0.3f);
        Assert.AreEqual(990, castelo.GetVidaAtual());
    }
}
