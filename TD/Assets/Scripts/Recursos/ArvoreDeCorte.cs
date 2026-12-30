using System;
using System.Collections;
using UnityEngine;

/// <summary>Árvore que treme a cada golpe, tomba para a direita, deixa o toco e a lenha, e um tempo depois cresce de novo.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class ArvoreDeCorte : MonoBehaviour
{
    public const int Golpes = 4;
    public static float TempoParaCrescer = 40f;
    private const float QuadroDoTremor = 0.05f, Deitada = 0.6f;
    private static readonly int[] Tremor = { 1, 2, 1, 0 };
    private static readonly float[] Queda = { 0.16f, 0.14f, 0.12f, 0.1f, 0.08f, 0.06f, 0.05f, 0.07f }; // começa devagar e despenca

    private SpriteRenderer _desenho;
    private Sprite[] _quadros;
    private Sprite _toco, _lenha;
    private MonoBehaviour _dono;
    private int _golpes;

    public bool EmPe { get; private set; } = true;
    public bool Livre => EmPe && _dono == null;
    /// <summary>Onde o trabalhador corta: do lado contrário ao da queda.</summary>
    public Vector2 Lugar => (Vector2)transform.position + new Vector2(-1.3f, -0.15f);

    public void Vestir(string folha)
    {
        _desenho = GetComponent<SpriteRenderer>();
        (_quadros, _toco, _lenha) = (FolhaDeSprites.Quadros(folha, "arvore"), FolhaDeSprites.Um(folha, "toco"), FolhaDeSprites.Um(folha, "lenha"));
        _desenho.sprite = _quadros[0];
    }

    public bool Reservar(MonoBehaviour quem)
    {
        if (!Livre) return false;
        _dono = quem;
        return true;
    }

    public void Soltar(MonoBehaviour quem)
    {
        if (_dono == quem) _dono = null;
    }

    /// <summary>Uma machadada. A última derruba e chama <paramref name="caiu"/> quando a lenha está pronta.</summary>
    public void Golpear(Action caiu)
    {
        if (!EmPe) return;
        EfeitoVisual.Tocar("bate_madeira", transform.position + new Vector3(-0.3f, 0.7f), 20f, 4);
        StopAllCoroutines();
        if (++_golpes < Golpes) StartCoroutine(Tremer());
        else
        {
            EmPe = false;
            StartCoroutine(Cair(caiu));
        }
    }

    private IEnumerator Tremer()
    {
        foreach (int q in Tremor)
        {
            _desenho.sprite = _quadros[q];
            yield return new WaitForSeconds(QuadroDoTremor);
        }
    }

    private IEnumerator Cair(Action caiu)
    {
        for (int i = 0; i < Queda.Length; i++)
        {
            _desenho.sprite = _quadros[_quadros.Length - Queda.Length + i];
            yield return new WaitForSeconds(Queda[i]);
        }
        // O baque: lascas ao longo do tronco.
        for (int i = 1; i <= 3; i++) EfeitoVisual.Tocar("jorra_madeira", transform.position + new Vector3(i * 1.2f, 0.4f), 18f, 6);
        yield return new WaitForSeconds(Deitada);

        _desenho.sprite = _toco;
        var lenha = new GameObject("Lenha").AddComponent<SpriteRenderer>();
        lenha.transform.position = transform.position + new Vector3(1.6f, -0.1f);
        (lenha.sprite, lenha.sharedMaterial, lenha.sortingOrder) = (_lenha, _desenho.sharedMaterial, _desenho.sortingOrder);
        yield return new WaitForSeconds(Deitada);
        Destroy(lenha.gameObject);
        _dono = null;
        caiu?.Invoke();

        yield return new WaitForSeconds(TempoParaCrescer);
        (_golpes, EmPe, _desenho.sprite) = (0, true, _quadros[0]);
    }
}
