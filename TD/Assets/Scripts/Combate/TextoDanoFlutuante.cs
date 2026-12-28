using System.Collections.Generic;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Número ou aviso que salta e sobe no mapa, com a fonte do jogo e contorno escuro.</summary>
public class TextoDanoFlutuante : MonoBehaviour
{
    public const string CaminhoDaFonte = "Hud/Fonte/Jersey10";
    private const float Pixel = 1f / 32f, Subida = 1.4f, Salto = 0.12f, Saida = 0.1f;
    private const int Ordem = 2000;
    private static readonly Color Contorno = new Color32(32, 24, 15, 255);

    private const float Junto = 0.35f; // segundos em que dois números ainda estão um em cima do outro
    private static readonly List<TextoDanoFlutuante> Ativos = new();

    private Vector3 _inicio;
    private Vector2 _metade;
    private float _tempo, _duracao;

    public static TextoDanoFlutuante Criar(Vector3 onde, string texto, Color cor, int tamanho, float duracao = 0.9f)
    {
        var go = new GameObject("TextoDanoFlutuante", typeof(Canvas), typeof(Text), typeof(Outline), typeof(TextoDanoFlutuante));
        var canvas = go.GetComponent<Canvas>();
        (canvas.renderMode, canvas.sortingOrder) = (RenderMode.WorldSpace, Ordem);
        var t = go.GetComponent<Text>();
        (t.font, t.fontSize, t.text, t.color, t.alignment, t.raycastTarget) = (Resources.Load<Font>(CaminhoDaFonte), tamanho, texto, cor, TextAnchor.MiddleCenter, false);
        (t.horizontalOverflow, t.verticalOverflow) = (HorizontalWrapMode.Overflow, VerticalWrapMode.Overflow);
        var o = go.GetComponent<Outline>();
        (o.effectColor, o.effectDistance) = (Contorno, Vector2.one * (tamanho >= 40 ? 3f : 2f));

        var flutuante = go.GetComponent<TextoDanoFlutuante>();
        flutuante._metade = new Vector2(texto.Length * tamanho * 0.24f, tamanho * 0.45f) * Pixel;
        (flutuante._inicio, flutuante._duracao) = (flutuante.LugarLivre(onde), duracao);
        Ativos.Add(flutuante);
        flutuante.Mover();
        return flutuante;
    }

    // Tenta o próprio lugar, depois os lados, depois a linha de cima.
    private Vector3 LugarLivre(Vector3 onde)
    {
        Ativos.RemoveAll(t => t == null);
        for (int i = 0; i < 15; i++)
        {
            Vector3 p = onde + new Vector3((i % 3 == 2 ? -1 : i % 3) * (_metade.x * 2f + 0.15f), i / 3 * _metade.y * 2f);
            if (!Ativos.Exists(t => t._tempo < Junto && Mathf.Abs(t._inicio.x - p.x) < t._metade.x + _metade.x && Mathf.Abs(t._inicio.y - p.y) < t._metade.y + _metade.y)) return p;
        }
        return onde;
    }

    private void OnDestroy() => Ativos.Remove(this);

    private void Update()
    {
        _tempo += Time.deltaTime;
        if (_tempo >= _duracao) Destroy(gameObject);
        else Mover();
    }

    private void Mover()
    {
        float u = _tempo / _duracao, y = Subida * (1f - (1f - u) * (1f - u));
        float escala = _tempo < Salto ? Mathf.Lerp(1.5f, 1f, _tempo / Salto) : Mathf.Clamp01((_duracao - _tempo) / Saida);
        Vector3 p = _inicio + Vector3.up * y;
        transform.position = new Vector3(Mathf.Round(p.x / Pixel) * Pixel, Mathf.Round(p.y / Pixel) * Pixel, 0f); // preso na grade: a letra não borra
        transform.localScale = Vector3.one * (Pixel * escala);
    }
}
