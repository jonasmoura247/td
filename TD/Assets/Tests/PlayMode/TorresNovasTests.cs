using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>O que cada torre de elemento faz: raio salta, gelo congela, vento solta tornado, óleo deixa poça que pega fogo.</summary>
public class TorresNovasTests
{
    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
    }

    private static UnidadeController Inimigo(float x, float y = 0f)
    {
        var go = new GameObject("Inimigo", typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D)) { layer = LayerMask.NameToLayer("Inimigo") };
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = new Vector3(x, y);
        var u = go.AddComponent<UnidadeController>();
        (u.vidaMaxima, u.faccao) = (1000, Faccao.Inimigo);
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static int Perdeu(UnidadeController u) => u.vidaMaxima - u.GetVidaAtual();

    private static IEnumerator Atirar(TipoTorre tipo, UnidadeController alvo, int dano)
    {
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = TorresDaRaca.Dona(tipo, TipoRaca.Goblin) });
        yield return new WaitForFixedUpdate();
        TiroDeTorre t = TiroDeTorre.Criar(alvo.transform.position + new Vector3(-4f, 1f), alvo.transform, tipo, dano, null, 1f);
        for (float s = 0f; s < 3f && t != null; s += Time.deltaTime) yield return null;
        Assert.IsTrue(t == null, "chegou");
    }

    [UnityTest]
    public IEnumerator Should_JumpToTwoNeighbours_Weaker_AndShock()
    {
        UnidadeController a = Inimigo(0f), b = Inimigo(3f), c = Inimigo(6f), d = Inimigo(9f), longe = Inimigo(-9f);
        yield return Atirar(TipoTorre.Raio, a, 30);
        CollectionAssert.AreEqual(new[] { 30, 20, 10, 0, 0 }, new[] { a, b, c, d, longe }.Select(Perdeu));
        Assert.IsTrue(new[] { a, b, c }.All(u => ElementosDaUnidade.Tem(u, Elemento.Choque)));
        Assert.IsFalse(ElementosDaUnidade.Tem(d, Elemento.Choque));
        Assert.Greater(Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Count(e => e.name == "Efeito_raio"), 2, "desenha o raio");
    }

    [UnityTest]
    public IEnumerator Should_ChillArea_AndFreezeOnThirdShot()
    {
        UnidadeController a = Inimigo(0f), perto = Inimigo(1.2f), longe = Inimigo(6f);
        for (int i = 0; i < 2; i++) yield return Atirar(TipoTorre.Gelo, a, 10);
        Assert.IsTrue(ElementosDaUnidade.Tem(a, Elemento.Frio) && ElementosDaUnidade.Tem(perto, Elemento.Frio));
        Assert.IsFalse(ElementosDaUnidade.De(a).Congelada);
        yield return Atirar(TipoTorre.Gelo, a, 10);
        Assert.IsTrue(ElementosDaUnidade.De(a).Congelada && ElementosDaUnidade.De(perto).Congelada);
        Assert.AreEqual(30, Perdeu(a));
        Assert.AreEqual(0, Perdeu(longe));
    }

    [UnityTest]
    public IEnumerator Should_LeaveTornado_ThatKeepsHurting_ThenVanishes()
    {
        UnidadeController a = Inimigo(0f);
        yield return Atirar(TipoTorre.Vento, a, 8);
        Assert.IsTrue(AreaDeEfeito.Ativas.Single().EhTornado);
        yield return new WaitForSeconds(1.2f);
        Assert.Greater(Perdeu(a), 8, "o tornado continua batendo");
        yield return new WaitForSeconds(TiroDeTorre.TempoDoTornado);
        Assert.AreEqual(0, AreaDeEfeito.Ativas.Count);
    }

    [UnityTest]
    public IEnumerator Should_OilWhoStepsOnPuddle_AndIgniteItOnce()
    {
        UnidadeController a = Inimigo(0f), depois = Inimigo(8f);
        yield return Atirar(TipoTorre.Oleo, a, 8);
        yield return null;
        yield return null;
        Assert.AreEqual(TipoArea.Oleo, AreaDeEfeito.Ativas.Single().Tipo);
        Assert.IsTrue(ElementosDaUnidade.Tem(a, Elemento.Oleo));
        depois.transform.position = new Vector3(1f, 0f);
        yield return new WaitForSeconds(0.7f);
        Assert.IsTrue(ElementosDaUnidade.Tem(depois, Elemento.Oleo), "pisou na poca");

        AreaDeEfeito.Criar(TipoArea.Fogo, new Vector2(3f, 0f), 1.6f, 0.8f, fere: false);
        yield return new WaitForSeconds(0.7f);
        Assert.IsFalse(AreaDeEfeito.Ativas.Any(x => x.Tipo == TipoArea.Oleo), "a poca virou fogo");
        Assert.IsTrue(ControladorEfeitosStatusUnidade.De(a).Tem(TipoEfeitoStatusDot.Queimadura));
        Assert.LessOrEqual(AreaDeEfeito.Ativas.Count(x => x.Tipo == TipoArea.Fogo), 4, "acende uma vez, nao a cada passo");
    }

    [UnityTest]
    public IEnumerator Should_AimAndShoot_FromRealTower([Values(TipoTorre.Raio, TipoTorre.Gelo, TipoTorre.Vento, TipoTorre.Oleo)] TipoTorre tipo)
    {
        TipoRaca raca = TorresDaRaca.Dona(tipo, TipoRaca.Goblin);
        PerfilJogadorAtivo.DefinirPerfil(new DadosSlotSave { ocupado = true, raca = raca });
        TorreController torre = Object.Instantiate(TorresDaRaca.Prefab(tipo)).GetComponent<TorreController>();
        UnidadeController a = Inimigo(-6f, -2f);
        a.GetComponent<Collider2D>().isTrigger = false; // a mira so ve colisor solido, como o das criaturas
        Sprite corpo = torre.GetComponent<SpriteRenderer>().sprite;
        Assert.AreEqual($"corpo_{tipo.ToString().ToLowerInvariant()}_0", corpo.name);
        for (float s = 0f; s < 5f && Perdeu(a) == 0; s += Time.deltaTime) yield return null;
        Assert.Greater(Perdeu(a), 0, "acertou");
    }
}
