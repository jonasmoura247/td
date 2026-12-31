using NUnit.Framework;
using UnityEngine;

/// <summary>Protege o enquadramento da câmera em cada formato de tela.</summary>
public class CameraResponsivaTests
{
    private static readonly Vector2 Grande = new Vector2(120f, 67.5f), Natural = new Vector2(60f, 33.75f);
    private static readonly float[] Formatos = { 9f / 19.5f, 9f / 16f, 3f / 4f, 5f / 4f, 4f / 3f, 16f / 10f, 16f / 9f, 19.5f / 9f, 21f / 9f, 32f / 9f };

    [Test]
    public void Should_ShowOnePixelPerArtPixel_On1080()
    {
        (float perto, float longe) = CameraResponsiva.Tamanhos(Grande, 16f / 9f);
        Assert.AreEqual(1080f / 32f / 2f, perto, 1e-3f);
        Assert.AreEqual(2f * perto, longe, 1e-3f, "de longe, exatamente metade do tamanho");
    }

    [Test]
    public void Should_DrawDouble_OnlyWhenArtShrinks()
    {
        (float perto, float longe) = CameraResponsiva.Tamanhos(Grande, 16f / 9f);
        Assert.AreEqual(1f, CameraResponsiva.Nitidez(perto, 1080f), "de perto e 1 para 1");
        Assert.AreEqual(2f, CameraResponsiva.Nitidez(longe, 1080f), "de longe reduz com suavizacao");
        Assert.AreEqual(2f, CameraResponsiva.Nitidez(perto, 600f), "janela pequena tambem encolhe a arte");
        Assert.AreEqual(1f, CameraResponsiva.Nitidez(perto, 2160f));
    }

    [Test]
    public void Should_ShowWholeMap_WhenFar([ValueSource(nameof(Formatos))] float aspecto)
    {
        foreach (Vector2 mapa in new[] { Grande, Natural })
        {
            (float perto, float longe) = CameraResponsiva.Tamanhos(mapa, aspecto);
            Assert.GreaterOrEqual(2f * longe + 1e-3f, mapa.y);
            Assert.GreaterOrEqual(2f * longe * aspecto + 1e-3f, mapa.x);
            Assert.LessOrEqual(perto, longe);
            Assert.GreaterOrEqual(2f * perto * aspecto + 1e-3f, Mathf.Min(45f, 2f * longe * aspecto), "de perto cabe um pedaco util de lado");
        }
    }

    [Test]
    public void Should_NeverShowOutsideMap_WhenNear([ValueSource(nameof(Formatos))] float aspecto)
    {
        (float t, _) = CameraResponsiva.Tamanhos(Grande, aspecto);
        foreach (Vector2 pedido in new[] { new Vector2(-999f, 999f), new Vector2(999f, -999f), new Vector2(39.7f, -0.8f) })
        {
            Vector2 c = CameraResponsiva.Prender(pedido, t, aspecto, Grande);
            if (2f * t * aspecto <= Grande.x) Assert.LessOrEqual(Mathf.Abs(c.x) + t * aspecto, Grande.x / 2f + 1e-3f); else Assert.AreEqual(0f, c.x);
            if (2f * t <= Grande.y) Assert.LessOrEqual(Mathf.Abs(c.y) + t, Grande.y / 2f + 1e-3f); else Assert.AreEqual(0f, c.y);
        }
    }

    [Test]
    public void Should_ScrollOnlyAtScreenEdge([Values(720, 1080, 1440, 2160)] int altura)
    {
        var tela = new Vector2(altura * 16 / 9, altura);
        Assert.AreEqual(Vector2.zero, CameraResponsiva.NaBorda(tela / 2f, tela));
        Assert.AreEqual(new Vector2(-1f, 1f), CameraResponsiva.NaBorda(new Vector2(0f, altura), tela));
        Assert.AreEqual(new Vector2(1f, -1f), CameraResponsiva.NaBorda(new Vector2(tela.x - 1f, 0f), tela));
        Assert.AreEqual(Vector2.zero, CameraResponsiva.NaBorda(new Vector2(960f / 1080f, 110f / 1080f) * altura, tela), "nos botoes da HUD nao anda");
    }

    [Test]
    public void Should_KeepEdgeAlerts_InsideScreenAndOffTheHud([Values(1440f, 1920f, 2560f, 3840f)] float largura)
    {
        var tela = new Vector2(Mathf.Max(1920f, largura), 1080f);
        foreach (Vector2 vista in new[] { new Vector2(-3f, .5f), new Vector2(4f, 5f), new Vector2(.5f, -9f) })
        {
            Vector2 p = HudPartida.NaBorda(vista, tela);
            Assert.That(p.x, Is.InRange(-tela.x / 2f + 38f, tela.x / 2f - 38f));
            Assert.That(p.y, Is.InRange(-tela.y / 2f + 204f, tela.y / 2f - 140f));
        }
    }

    [Test]
    public void Should_StopShaking()
    {
        Assert.AreNotEqual(Vector3.zero, TremorDaCamera.Em(0.01f));
        Assert.AreEqual(Vector3.zero, TremorDaCamera.Em(0.3f));
        Assert.AreEqual(Vector3.zero, TremorDaCamera.Em(-1f));
    }
}
