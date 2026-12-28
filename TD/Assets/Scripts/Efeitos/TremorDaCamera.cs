using UnityEngine;

/// <summary>Balanço curto e leve da câmera nas explosões grandes. Quem move a câmera (CameraResponsiva) soma o desvio.</summary>
public static class TremorDaCamera
{
    private const float Duracao = 0.28f, Pixel = 1f / 32f;

    private static float _inicio = -1f;

    public static void Tremer() => _inicio = Time.time;

    public static Vector3 Desvio => Em(Time.time - _inicio);

    public static Vector3 Em(float tempo)
    {
        if (tempo < 0f || tempo >= Duracao) return Vector3.zero;
        float forca = Pixel * Mathf.Ceil(3f * (1f - tempo / Duracao));
        int passo = (int)(tempo * 30f);
        return new Vector3(passo % 2 == 0 ? forca : -forca, passo / 2 % 2 == 0 ? forca : -forca);
    }
}
