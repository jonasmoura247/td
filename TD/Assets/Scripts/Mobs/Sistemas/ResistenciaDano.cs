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

    private float _rachadaAte = -1f;

    /// <summary>Armadura rachada não segura nada; as fraquezas continuam.</summary>
    public bool Rachada => Time.time < _rachadaAte;

    /// <summary>Verdadeiro se havia o que rachar e ela estava inteira.</summary>
    public bool Rachar(float segundos)
    {
        if (Mathf.Max(resistenciaFisica, resistenciaFogo, resistenciaVeneno, resistenciaMagica) <= 0f) return false;
        bool inteira = !Rachada;
        _rachadaAte = Time.time + segundos;
        return inteira;
    }

    public bool EhImuneVeneno => !Rachada && resistenciaVeneno >= 1f;
    public bool EhImuneFogo   => !Rachada && resistenciaFogo >= 1f;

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
        if (Rachada) res = Mathf.Min(res, 0f);
        if (res > 0f && res < 1f && TryGetComponent(out UnidadeController u)) res *= 1f - RunaEstadoInimigo.Valor(u, TipoEfeitoRuna.FurarArmadura); // quem é imune continua
        return ResistenciaDanoLogica.AplicarResistencia(danoOriginal, res);
    }
}
