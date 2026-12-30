#if UNITY_EDITOR
using System;
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using static HabilidadesTests;
using Object = UnityEngine.Object;

/// <summary>O golpe pesa: jorro do material certo, instante parado, e nada disso mexe na vida nem prende a criatura.</summary>
public class ImpactoDoGolpeTests
{
    [SetUp] public void Preparar() => LogAssert.ignoreFailingMessages = true;
    [TearDown] public void Limpar() => new HabilidadesTests().Limpar();

    private static bool Ha(string efeito) => Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).Any(e => e.name == "Efeito_" + efeito);
    private static void Bater(UnidadeController u, int dano, bool golpe = true) =>
        ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Magico), false, golpe);

    [Test]
    public void Should_HaveDrawing_ForEveryBody()
    {
        foreach (Type t in TabelaDeArmaduras.TodosOsMonstros)
        {
            var go = new GameObject(t.Name);
            go.SetActive(false);
            string corpo = ImpactoDoGolpe.CorpoDe((UnidadeController)go.AddComponent(t));
            foreach (string q in new[] { "bate_", "jorra_" }) Assert.IsNotEmpty(FolhaDeSprites.Quadros(FolhaDeSprites.Impacto, q + corpo), t.Name);
        }
    }

    [UnityTest]
    public IEnumerator Should_SplashByMaterial_AndMoreOnStrongHit([Values("Orc:sangue", "Esqueleto:osso", "Ent:madeira", "Fantasma:sombra")] string caso)
    {
        string nome = caso.Split(':')[0], corpo = caso.Split(':')[1];
        UnidadeController u = Mob($"{nome}/Mob{nome}", 0f, 0f);
        yield return null;
        ((MobController)u).chance = 0f; // o esqueleto bloquearia alguns golpes com o escudo
        Bater(u, 2);
        Assert.IsTrue(Ha("bate_" + corpo));
        Assert.IsFalse(Ha("jorra_" + corpo), "golpe leve, jorro pequeno");
        Bater(u, u.vidaMaxima * 20);
        Assert.IsTrue(Ha("jorra_" + corpo));
    }

    [UnityTest]
    public IEnumerator Should_NotSplash_ForPoisonTick()
    {
        UnidadeController u = Mob("Orc/MobOrc", 0f, 0f);
        yield return null;
        Bater(u, 2, golpe: false);
        Assert.IsFalse(Ha("bate_sangue"));
    }

    [UnityTest]
    public IEnumerator Should_FreezeForAnInstant_ButNotForever()
    {
        UnidadeController u = Tropa(0f);
        yield return null;
        EstadoDaUnidade e = EstadoDaUnidade.De(u);
        Assert.IsTrue(e.Travar(ImpactoDoGolpe.Trava));
        Assert.IsFalse(e.Travar(ImpactoDoGolpe.Trava), "golpes seguidos nao param ninguem de vez");
        var rb = u.GetComponent<Rigidbody2D>();
        rb.linearVelocity = Vector2.right * 3f;
        yield return new WaitForFixedUpdate();
        Assert.AreEqual(0f, rb.linearVelocity.magnitude, 0.01f);
        yield return new WaitForSeconds(ImpactoDoGolpe.Trava + EstadoDaUnidade.EntreTravas + 0.05f);
        Assert.IsTrue(e.Travar(ImpactoDoGolpe.Trava));
    }

    [UnityTest]
    public IEnumerator Should_BreatheFromTheMouth_NotFromTheBelly([Values(-6f, 6f)] float x)
    {
        var m = (MobDragao)Mob("Dragao/MobDragao", 0f, 0f);
        m.chance = 0f;
        UnidadeController alvo = Tropa(x);
        yield return null;
        m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => Ha("sopro"), 3f);
        EfeitoVisual nuvem = Object.FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None).First(e => e.name == "Efeito_sopro");
        Assert.Greater(Mathf.Sign(x) * (nuvem.transform.position.x - m.transform.position.x), 1f, "sai do lado da cabeca");
        Assert.AreEqual(1000, alvo.GetVidaAtual(), "o sopro ainda nao chegou");
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 2f);
        Assert.AreEqual(1000 - m.GetDanoAtaque(), alvo.GetVidaAtual(), "um sopro, um dano");
        yield return new WaitForSeconds(Sopro.Duracao + Sopro.Voo + 0.1f);
        Assert.IsNull(Object.FindFirstObjectByType<Sopro>());
        Assert.IsFalse(Ha("sopro"), "nao sobra nuvem no mapa");
    }
}
#endif
