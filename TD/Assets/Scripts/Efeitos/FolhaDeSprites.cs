using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Sprites recortados de uma folha em Resources, achados pelo nome. Só carrega a folha que for usada.</summary>
public static class FolhaDeSprites
{
    public const string Efeitos = "Efeitos/efeitos", Estados = "Efeitos/estados", Elementos = "Efeitos/elementos", Impacto = "Efeitos/impacto", Tiros = "Efeitos/tiros", Poderes = "Efeitos/poderes";

    private static readonly Dictionary<string, Dictionary<string, Sprite>> Folhas = new();

    private static readonly Dictionary<(string, string), Sprite[]> Prontos = new();

    private static Dictionary<string, Sprite> Abrir(string folha)
    {
        if (!Folhas.TryGetValue(folha, out var f) || f.Values.Any(s => s == null))
            Folhas[folha] = f = Resources.LoadAll<Sprite>(folha).ToDictionary(s => s.name);
        return f;
    }

    public static Sprite Um(string folha, string nome) => Abrir(folha).TryGetValue(nome, out Sprite s) ? s : null;

    /// <summary>Os quadros "nome_q0", "nome_q1"... em ordem.</summary>
    public static Sprite[] Quadros(string folha, string nome)
    {
        if (!Prontos.TryGetValue((folha, nome), out Sprite[] q) || q.Any(s => s == null)) Prontos[(folha, nome)] = q = Montar(folha, nome);
        return q;
    }

    private static Sprite[] Montar(string folha, string nome) =>
        Abrir(folha).Where(p => p.Key.StartsWith(nome + "_q", System.StringComparison.Ordinal)).OrderBy(p => p.Key, System.StringComparer.Ordinal).Select(p => p.Value).ToArray();
}
