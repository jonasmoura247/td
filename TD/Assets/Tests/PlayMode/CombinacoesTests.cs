using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using UnityEngine.UI;

/// <summary>Protege as 4 combinações de dano, o número que sobe e o ouro por inimigo.</summary>
public class CombinacoesTests
{
    private DefinicaoDanoPorTempoSO _fogo, _veneno;

    [SetUp]
    public void Preparar() => (_fogo, _veneno) = (Dot(TipoEfeitoStatusDot.Queimadura), Dot(TipoEfeitoStatusDot.Veneno));

    [TearDown]
    public void Limpar()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private static DefinicaoDanoPorTempoSO Dot(TipoEfeitoStatusDot tipo)
    {
        var d = ScriptableObject.CreateInstance<DefinicaoDanoPorTempoSO>();
        (d.tipoEfeito, d.danoPorTick, d.intervaloSegundos, d.quantidadeTicks, d.corTint) = (tipo, 5, 60f, 3, Color.white); // sem tick durante o teste
        return d;
    }

    private static UnidadeController Inimigo(float x, int vida = 200, Faccao lado = Faccao.Inimigo)
    {
        var go = new GameObject("Inimigo", typeof(SpriteRenderer), typeof(CircleCollider2D));
        go.transform.position = new Vector3(x, 0f);
        var u = go.AddComponent<UnidadeController>();
        (u.vidaMaxima, u.faccao) = (vida, lado);
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static void Por(UnidadeController u, DefinicaoDanoPorTempoSO d) => ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(d);
    private static bool Tem(UnidadeController u, TipoEfeitoStatusDot t) => u.TryGetComponent(out ControladorEfeitosStatusUnidade c) && c.Tem(t);
    private static void Bater(UnidadeController u, TipoDanoCombate tipo) => ServicoAplicacaoDano.Aplicar(u, u.transform.position, 10, PedidoDanoFlutuante.Criar(10, tipo), false);

    [UnityTest]
    public IEnumerator Should_ExplodeInArea_WhenPoisonMeetsFire([Values] bool venenoPrimeiro)
    {
        UnidadeController alvo = Inimigo(0f), perto = Inimigo(2f), longe = Inimigo(9f), aliado = Inimigo(1f, 200, Faccao.Jogador);
        yield return new WaitForFixedUpdate();
        Por(perto, _veneno);
        Por(alvo, venenoPrimeiro ? _veneno : _fogo);
        Assert.AreEqual(200, alvo.GetVidaAtual(), "um efeito so nao explode");
        Por(alvo, venenoPrimeiro ? _fogo : _veneno);
        Assert.AreEqual(200 - Combinacoes.DanoDaExplosao, alvo.GetVidaAtual());
        Assert.AreEqual(200 - Combinacoes.DanoDaExplosao, perto.GetVidaAtual(), "uma explosao so, pega em volta");
        Assert.AreEqual(200, longe.GetVidaAtual());
        Assert.AreEqual(200, aliado.GetVidaAtual(), "nao fere o outro lado");
        foreach (UnidadeController u in new[] { alvo, perto })
            Assert.IsFalse(Tem(u, TipoEfeitoStatusDot.Veneno) || Tem(u, TipoEfeitoStatusDot.Queimadura), "a explosao gasta os efeitos");
    }

    [UnityTest]
    public IEnumerator Should_CrackArmor_WhenBurningEnemyIsHit()
    {
        UnidadeController u = Inimigo(0f);
        var armadura = u.gameObject.AddComponent<ResistenciaDano>();
        (armadura.resistenciaFisica, armadura.resistenciaMagica, armadura.resistenciaVeneno) = (0.5f, -0.5f, 1f);
        yield return new WaitForFixedUpdate();
        Bater(u, TipoDanoCombate.Fisico);
        Assert.AreEqual(195, u.GetVidaAtual(), "sem fogo a armadura segura");
        Por(u, _fogo);
        Bater(u, TipoDanoCombate.Fisico); // racha depois deste golpe
        Assert.IsTrue(armadura.Rachada);
        Bater(u, TipoDanoCombate.Fisico);
        Assert.AreEqual(180, u.GetVidaAtual(), "rachada leva cheio");
        Assert.IsFalse(armadura.EhImuneVeneno);
        Assert.AreEqual(15, armadura.CalcularDanoFinal(10, TipoDanoCombate.Magico), "a fraqueza continua");
    }

    [UnityTest]
    public IEnumerator Should_PassPoisonToNeighbours_WhenHitByPhysical()
    {
        UnidadeController alvo = Inimigo(0f), perto = Inimigo(2f), longe = Inimigo(4f);
        yield return new WaitForFixedUpdate();
        Bater(alvo, TipoDanoCombate.Fisico);
        Assert.IsFalse(Tem(perto, TipoEfeitoStatusDot.Veneno), "sem veneno nao ha o que passar");
        Por(alvo, _veneno);
        Bater(alvo, TipoDanoCombate.Fisico);
        Assert.IsTrue(Tem(perto, TipoEfeitoStatusDot.Veneno));
        Assert.IsFalse(Tem(longe, TipoEfeitoStatusDot.Veneno));
    }

    [UnityTest]
    public IEnumerator Should_SpreadEffectFurther_WhenHitByMagic([Values] TipoEfeitoStatusDot tipo)
    {
        UnidadeController alvo = Inimigo(0f), outro = Inimigo(4f);
        yield return new WaitForFixedUpdate();
        Por(alvo, tipo == TipoEfeitoStatusDot.Veneno ? _veneno : _fogo);
        Bater(alvo, TipoDanoCombate.Magico);
        Assert.IsTrue(Tem(outro, tipo));
        Assert.IsTrue(Tem(alvo, tipo));
    }

    [UnityTest]
    public IEnumerator Should_RiseDamageNumber_WithGameFont_AndFlash()
    {
        UnidadeController u = Inimigo(0f);
        var sr = u.GetComponent<SpriteRenderer>();
        Material normal = sr.sharedMaterial;
        yield return null;
        Bater(u, TipoDanoCombate.Fogo);
        Assert.AreNotEqual(normal, sr.sharedMaterial, "pisca");
        var numero = Object.FindFirstObjectByType<TextoDanoFlutuante>();
        var texto = numero.GetComponent<Text>();
        Assert.AreEqual("10", texto.text);
        Assert.AreEqual("Jersey10", texto.font.name);
        float y = numero.transform.position.y;
        yield return new WaitForSeconds(0.3f);
        Assert.Greater(numero.transform.position.y, y, "sobe");
        Assert.AreEqual(normal, sr.sharedMaterial, "volta ao normal");
        yield return new WaitForSeconds(0.8f);
        Assert.IsTrue(numero == null, "some");
    }

    [UnityTest]
    public IEnumerator Should_NotStackNumbers_WhenHitManyTimesAtOnce()
    {
        for (int i = 0; i < 6; i++) TextoDanoFlutuante.Criar(Vector3.zero, "26", Color.white, 30);
        yield return null;
        var lugares = Object.FindObjectsByType<TextoDanoFlutuante>(FindObjectsSortMode.None).Select(t => t.transform.position).ToArray();
        Assert.AreEqual(6, lugares.Length);
        for (int a = 0; a < 6; a++)
            for (int b = a + 1; b < 6; b++) Assert.Greater(Vector2.Distance(lugares[a], lugares[b]), 0.7f);
    }

    [UnityTest]
    public IEnumerator Should_PayGold_OnlyForEnemies()
    {
        new GameObject("Ouro").AddComponent<OuroManager>();
        UnidadeController forte = Inimigo(0f, 240), aliado = Inimigo(5f, 240, Faccao.Jogador);
        yield return null;
        aliado.PerderVida(999, false);
        Assert.AreEqual(0, OuroManager.Instance.GetOuro());
        forte.PerderVida(999, false);
        Assert.AreEqual(30, OuroManager.Instance.GetOuro());
    }
}
