using UnityEngine;
using UnityEngine.UI;

/// <summary>Redesenha a cada quadro, numa malha só, o que a função Desenho pedir: retângulos de cor e peças de uma Folha.</summary>
[RequireComponent(typeof(CanvasRenderer))]
public class Pincel : MaskableGraphic
{
    public System.Action<Pincel, float> Desenho;
    public Folha Folha;

    private VertexHelper _malha;
    private float _inicio = -1f;

    public override Texture mainTexture => Folha != null ? Folha.Textura : s_WhiteTexture;

    private void Update() => SetVerticesDirty();

    protected override void OnPopulateMesh(VertexHelper vh)
    {
        vh.Clear();
        if (_inicio < 0f) _inicio = Time.time;
        _malha = vh;
        Desenho?.Invoke(this, Time.time - _inicio);
    }

    /// <summary>Zero no canto de cima à esquerda, y para baixo.</summary>
    public void Ret(float x, float y, float w, float h, Color cor)
    {
        if (Folha != null && Folha.Achar("branco", out Rect b, out _)) Quadro(x, y, w, h, new Rect(b.x + 1f, b.y + 1f, 1f, 1f), cor);
        else Quadro(x, y, w, h, new Rect(0f, 0f, 1f, 1f), cor);
    }

    public void Peca(string nome, float x, float y, float escala = 1f, Color? cor = null)
    {
        if (Folha.Achar(nome, out Rect r, out Vector2 p)) Quadro(Mathf.Round(x - p.x * escala), Mathf.Round(y - p.y * escala), r.width * escala, r.height * escala, r, cor ?? Color.white);
    }

    public void Sombra(float x, float y, float raio)
    {
        for (int i = -3; i <= 3; i++)
        {
            float w = Mathf.Round(Mathf.Sqrt(1f - i / 3.6f * (i / 3.6f)) * raio);
            Ret(Mathf.Round(x) - w, Mathf.Round(y + i * raio * .11f), w * 2f, Mathf.Ceil(raio * .11f), new Color(0f, 0f, 0f, .33f));
        }
    }

    /// <summary>Parada; com ataca, golpeia a cada 3,1 s.</summary>
    public void Criatura(string nome, float x, float y, float escala, float t, bool ataca, Color? cor = null)
    {
        float u = t % 3.1f;
        int q = ataca && u > 1.7f && u <= 2.7f ? 14 + Mathf.Min(9, (int)((u - 1.7f) / .1f)) : (int)(t / .2f) % 6;
        Peca(nome + "_" + q, x, y, escala, cor);
    }

    /// <summary>Pontinhos de brasa subindo pela tela.</summary>
    public void Brasas(float t, int n, Color cor)
    {
        for (int i = 0; i < n; i++)
        {
            float v = 26 + i * 37 % 40, y = 1080f - (t * v + i * 173) % 1160f, x = i * 331 % 1920 + Mathf.Sin(t * .9f + i) * 26f, z = i % 3 != 0 ? 4f : 6f;
            cor.a = .35f + .65f * Mathf.Abs(Mathf.Sin(t * 1.7f + i));
            Ret(Mathf.Round(x / 2f) * 2f, Mathf.Round(y / 2f) * 2f, z, z, cor);
        }
    }

    private void Quadro(float x, float y, float w, float h, Rect uv, Color cor)
    {
        Texture t = mainTexture;
        float tw = Folha != null ? t.width : 1f, th = Folha != null ? t.height : 1f;
        int i = _malha.currentVertCount;
        Color32 c = cor * color;
        _malha.AddVert(new Vector3(x, -y), c, new Vector2(uv.x / tw, 1f - uv.y / th));
        _malha.AddVert(new Vector3(x + w, -y), c, new Vector2(uv.xMax / tw, 1f - uv.y / th));
        _malha.AddVert(new Vector3(x + w, -y - h), c, new Vector2(uv.xMax / tw, 1f - uv.yMax / th));
        _malha.AddVert(new Vector3(x, -y - h), c, new Vector2(uv.x / tw, 1f - uv.yMax / th));
        _malha.AddTriangle(i, i + 1, i + 2);
        _malha.AddTriangle(i, i + 2, i + 3);
    }
}
