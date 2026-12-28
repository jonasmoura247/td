using UnityEngine;

/// <summary>Opções guardadas neste computador e aplicadas ao abrir o jogo. A tela cheia o próprio Unity já lembra.</summary>
public static class OpcoesDoJogo
{
    private const string ChaveVolume = "TD_Volume";

    /// <summary>De 0 a 1. Vale para todos os sons.</summary>
    public static float Volume
    {
        get => PlayerPrefs.GetFloat(ChaveVolume, 1f);
        set
        {
            PlayerPrefs.SetFloat(ChaveVolume, Mathf.Clamp01(value));
            Aplicar();
        }
    }

    [RuntimeInitializeOnLoadMethod(RuntimeInitializeLoadType.BeforeSceneLoad)]
    private static void Aplicar() => AudioListener.volume = Volume;
}
