using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using UnityEngine;

/// <summary>Folha de desenhos de Resources/Menus: uma imagem e um texto com "peça x y largura altura pivôX pivôY". Feita por Arte/Isometrico/menus/unity.py.</summary>
public class Folha
{
    private static readonly Dictionary<string, Folha> Abertas = new Dictionary<string, Folha>();

    public Texture2D Textura { get; private set; }
    private readonly Dictionary<string, (Rect r, Vector2 pivo)> _pecas = new Dictionary<string, (Rect, Vector2)>();

    public static Folha Abrir(string nome)
    {
        if (Abertas.TryGetValue(nome, out Folha f) && f.Textura != null) return f;
        f = new Folha { Textura = Resources.Load<Texture2D>("Menus/" + nome) };
        foreach (string[] c in Linhas(nome)) f._pecas[c[0]] = (new Rect(N(c[1]), N(c[2]), N(c[3]), N(c[4])), new Vector2(N(c[5]), N(c[6])));
        return Abertas[nome] = f;
    }

    public static IEnumerable<string[]> Linhas(string nome) => Resources.Load<TextAsset>("Menus/" + nome).text.Split('\n').Select(l => l.Trim().Split(' ')).Where(c => c.Length > 1);

    public static float N(string s) => float.Parse(s, CultureInfo.InvariantCulture);

    public bool Tem(string peca) => _pecas.ContainsKey(peca);

    public bool Achar(string peca, out Rect lugar, out Vector2 pivo)
    {
        bool tem = _pecas.TryGetValue(peca, out var p);
        (lugar, pivo) = p;
        return tem;
    }
}
