using System.Collections.Generic;
using UnityEngine;

/// <summary>Lago oval: ninguém constrói nem anda por cima; quem tem o lago no caminho dá a volta pela beira. Voadores passam por cima.</summary>
public class Lago : MonoBehaviour
{
    private const float Folga = 0.6f, Passo = 0.35f;

    [SerializeField] private Vector2 centro, raios;

    private static readonly List<Lago> Todos = new List<Lago>();

    private void OnEnable() => Todos.Add(this);
    private void OnDisable() => Todos.Remove(this);

    public void Configurar(Vector2 meio, Vector2 meiosEixos) => (centro, raios) = (meio, meiosEixos);

    public static Vector2 Contornar(Vector2 de, Vector2 ate)
    {
        foreach (Lago lago in Todos) ate = lago.Desviar(de, ate);
        return ate;
    }

    public static bool Molhado(Vector2 p) => Todos.Exists(l => ((p - l.centro) / (l.raios + Vector2.one * (Folga + 0.3f))).sqrMagnitude < 1f);

    /// <summary>O destino, se o lago não está no meio; senão o próximo ponto da beira, pelo lado mais curto.</summary>
    public Vector2 Desviar(Vector2 de, Vector2 ate)
    {
        return Volta(de, ate, centro, raios);
    }

    public static Vector2 Volta(Vector2 de, Vector2 ate, Vector2 centro, Vector2 raios)
    {
        // Encolhido pelos raios o lago vira um círculo de raio 1.
        Vector2 raio = raios + Vector2.one * Folga, a = (de - centro) / raio, b = (ate - centro) / raio, ab = b - a;
        if (a == Vector2.zero || ab == Vector2.zero) return ate;
        float t = Mathf.Clamp01(-Vector2.Dot(a, ab) / ab.sqrMagnitude);
        if ((a + ab * t).sqrMagnitude >= 1f || (t <= 0f && a.sqrMagnitude < 1f)) return ate; // já na beira e se afastando: segue

        float angulo = Mathf.Atan2(a.y, a.x), falta = Mathf.DeltaAngle(angulo * Mathf.Rad2Deg, Mathf.Atan2(b.y, b.x) * Mathf.Rad2Deg) * Mathf.Deg2Rad;
        angulo += Mathf.Clamp(falta, -Passo, Passo);
        return centro + new Vector2(Mathf.Cos(angulo), Mathf.Sin(angulo)) * raio * 1.08f;
    }
}
