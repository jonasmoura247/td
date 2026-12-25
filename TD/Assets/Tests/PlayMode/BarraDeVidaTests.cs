using System.Collections;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Protege a barra padrão: escondida até o primeiro dano, proporcional à vida, some depois de um tempo.</summary>
public class BarraDeVidaTests
{
    [TearDown]
    public void Teardown()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    [UnityTest]
    public IEnumerator Should_AppearOnlyAfterDamage_WithRightFraction_ThenHide()
    {
        float vida = 1f;
        BarraDeVida barra = BarraDeVida.Criar(new GameObject("Dono").transform, Vector3.up, new Vector2(2f, 0.2f), () => vida);
        yield return null;
        Assert.IsFalse(barra.Visivel, "vida cheia");

        vida = 0.25f;
        yield return null;
        yield return null;
        Assert.IsTrue(barra.Visivel);
        Transform cheio = barra.transform.Find("Cheio");
        Assert.AreEqual(0.5f, cheio.localScale.x, 0.001f);
        Assert.AreEqual(-1f, cheio.localPosition.x - cheio.localScale.x / 2f, 0.001f, "esvazia da direita para a esquerda");
        Assert.AreEqual(BarraDeVida.Cor(0.25f), cheio.GetComponent<SpriteRenderer>().color);

        vida = 0.5f; // cura nao e dano: nao renova o tempo
        yield return new WaitForSeconds(BarraDeVida.MostrarPor + 0.1f);
        Assert.IsFalse(barra.Visivel);
    }

    [UnityTest]
    public IEnumerator Should_HideWhenDead()
    {
        float vida = 1f;
        BarraDeVida barra = BarraDeVida.Criar(new GameObject("Dono").transform, Vector3.up, Vector2.one, () => vida);
        yield return null;
        vida = 0f;
        yield return null;
        yield return null;
        Assert.IsFalse(barra.Visivel);
    }

    [Test]
    public void Should_GoFromGreen_ToYellow_ToRed()
    {
        Assert.AreEqual(Color.green, BarraDeVida.Cor(1f));
        Assert.That(BarraDeVida.Cor(0.5f).r, Is.EqualTo(1f).Within(0.01f));
        Assert.That(BarraDeVida.Cor(0.5f).g, Is.EqualTo(1f).Within(0.01f));
        Assert.AreEqual(Color.red, BarraDeVida.Cor(0f));
    }

    [UnityTest]
    public IEnumerator Should_ReplaceOldPlate_JustAboveHead()
    {
        var go = new GameObject("Unidade");
        go.AddComponent<Rigidbody2D>().gravityScale = 0f;
        var tex = new Texture2D(4, 4);
        go.AddComponent<SpriteRenderer>().sprite = Sprite.Create(tex, new Rect(0, 0, 4, 4), new Vector2(0.5f, 0f), 1f);
        var unidade = go.AddComponent<UnidadeController>();
        var canvas = new GameObject("Canvas").AddComponent<Canvas>();
        canvas.transform.SetParent(go.transform);
        var ui = go.AddComponent<UnidadeUI>();
        ui.unidade = unidade;
        ui.barraVidaFill = new GameObject("Fill").AddComponent<UnityEngine.UI.Image>();
        ui.barraVidaFill.transform.SetParent(canvas.transform);
        yield return null;
        yield return null;
        Assert.IsFalse(canvas.gameObject.activeSelf, "placa antiga desligada");
        Assert.That(ui.Barra.transform.position.y, Is.InRange(4f, 5f), "logo acima do sprite de 4 unidades");
        Assert.IsFalse(ui.Barra.Visivel, "vida cheia");
        unidade.ReceberDanoSemProcs(25);
        yield return null;
        yield return null;
        Assert.IsTrue(ui.Barra.Visivel);
        Assert.AreEqual(0.75f, ui.Barra.Fracao, 0.001f);
    }

    [Test]
    public void Should_KeepSameSize_ForAnyOwnerScale()
    {
        var dono = new GameObject("Dono").transform;
        dono.localScale = Vector3.one * 0.35f;
        BarraDeVida barra = BarraDeVida.Criar(dono, Vector3.up, new Vector2(2f, 0.2f), () => 1f);
        Assert.AreEqual(1f, barra.transform.lossyScale.x, 0.001f);
    }

    [UnityTest]
    public IEnumerator Should_DropCopiedBar_WhenLiveUnitIsCloned()
    {
        var dono = new GameObject("Dono");
        BarraDeVida.Criar(dono.transform, Vector3.zero, Vector2.one, () => 1f);
        GameObject copia = Object.Instantiate(dono);
        yield return null;
        yield return null;
        Assert.IsNotNull(dono.GetComponentInChildren<BarraDeVida>());
        Assert.IsNull(copia.GetComponentInChildren<BarraDeVida>(), "a barra copiada nao tem de quem ler a vida");
    }
}
