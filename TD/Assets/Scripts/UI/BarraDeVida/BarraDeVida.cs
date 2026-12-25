using System;
using UnityEngine;

/// <summary>
/// Barra de vida padrão do jogo, igual à do Último Motor: fina, fundo preto, do verde ao vermelho,
/// e só aparece por um tempo depois de levar dano.
/// </summary>
public class BarraDeVida : MonoBehaviour
{
    public const float MostrarPor = 2f;
    private const float Borda = 1f / 32f;
    private const int Ordem = 1500; // acima do cenário, abaixo do texto de dano (2000)

    private static Sprite _quadrado;

    private Func<float> _fracao;
    private Vector2 _tamanho;
    private SpriteRenderer _fundo, _cheio;
    private float _anterior;
    private float _visivelAte;

    public bool Visivel => _fundo.enabled;
    public float Fracao { get; private set; } = 1f;

    /// <param name="posicao">Centro da barra, no mundo. Ela acompanha o dono dali em diante.</param>
    /// <param name="tamanho">Em unidades do mundo: não muda com a escala do dono.</param>
    public static BarraDeVida Criar(Transform dono, Vector3 posicao, Vector2 tamanho, Func<float> fracao)
    {
        var barra = new GameObject("BarraDeVida").AddComponent<BarraDeVida>();
        barra.transform.SetParent(dono, false);
        barra.transform.position = posicao;
        Vector3 e = dono.lossyScale;
        barra.transform.localScale = new Vector3(1f / e.x, 1f / e.y, 1f);

        barra._fracao = fracao;
        barra._tamanho = tamanho;
        barra._anterior = fracao();
        barra._fundo = Pedaco("Fundo", barra.transform, Ordem, Color.black);
        barra._cheio = Pedaco("Cheio", barra.transform, Ordem + 1, Color.green);
        barra._fundo.transform.localScale = tamanho + Vector2.one * (2f * Borda);
        return barra;
    }

    /// <summary>Verde, amarelo, vermelho, sempre em cor viva.</summary>
    public static Color Cor(float fracao) => Color.HSVToRGB(Mathf.Clamp01(fracao) / 3f, 1f, 1f);

    private static SpriteRenderer Pedaco(string nome, Transform pai, int ordem, Color cor)
    {
        if (_quadrado == null)
        {
            Texture2D branco = Texture2D.whiteTexture;
            _quadrado = Sprite.Create(branco, new Rect(0, 0, branco.width, branco.height), Vector2.one * 0.5f, branco.width);
        }
        var sr = new GameObject(nome).AddComponent<SpriteRenderer>();
        sr.transform.SetParent(pai, false);
        sr.sprite = _quadrado;
        sr.sortingOrder = ordem;
        sr.color = cor;
        sr.enabled = false;
        return sr;
    }

    private void LateUpdate()
    {
        if (_fracao == null) // veio junto na cópia de uma unidade viva; a cópia cria a sua
        {
            Destroy(gameObject);
            return;
        }

        Fracao = Mathf.Clamp01(_fracao());
        if (Fracao < _anterior) _visivelAte = Time.time + MostrarPor;
        _anterior = Fracao;

        _fundo.enabled = _cheio.enabled = Time.time < _visivelAte && Fracao > 0f;
        _cheio.transform.localScale = new Vector3(_tamanho.x * Fracao, _tamanho.y, 1f);
        _cheio.transform.localPosition = new Vector3(-_tamanho.x * (1f - Fracao) / 2f, 0f, 0f);
        _cheio.color = Cor(Fracao);
    }
}
