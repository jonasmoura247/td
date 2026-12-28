using UnityEngine;

/// <summary>
/// Componente de resistência a tipos de dano. Quem veste é a <see cref="TabelaDeArmaduras"/>,
/// a não ser que o prefab já traga a sua.
/// </summary>
public class ResistenciaDano : MonoBehaviour
{
    [Header("Resistências (-0.5 = fraco, 0 = nenhuma, 1 = imunidade total)")]
    [Range(-1f, 1f)] public float resistenciaFisica;
    [Range(-1f, 1f)] public float resistenciaFogo;
    [Range(-1f, 1f)] public float resistenciaVeneno;
    [Range(-1f, 1f)] public float resistenciaMagica;

    public bool EhImuneVeneno => resistenciaVeneno >= 1f;
    public bool EhImuneFogo   => resistenciaFogo   >= 1f;

    public int CalcularDanoFinal(int danoOriginal, TipoDanoCombate tipo)
    {
        float res = tipo switch
        {
            TipoDanoCombate.Fisico  => resistenciaFisica,
            TipoDanoCombate.Fogo    => resistenciaFogo,
            TipoDanoCombate.Veneno  => resistenciaVeneno,
            TipoDanoCombate.Magico  => resistenciaMagica,
            _                       => 0f
        };
        return ResistenciaDanoLogica.AplicarResistencia(danoOriginal, res);
    }
}
