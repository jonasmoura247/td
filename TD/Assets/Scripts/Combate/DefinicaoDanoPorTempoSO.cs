using UnityEngine;

[CreateAssetMenu(fileName = "DefinicaoDanoPorTempo", menuName = "TD/Dano por tempo", order = 2)]
public class DefinicaoDanoPorTempoSO : ScriptableObject
{
    [Header("Identidade")]
    public TipoEfeitoStatusDot tipoEfeito = TipoEfeitoStatusDot.Queimadura;

    [Header("Dano")]
    [Min(1)] public int danoPorTick = 1;
    [Min(0.05f)] public float intervaloSegundos = 1f;
    [Min(1)] public int quantidadeTicks = 3;

    [Header("Visual unidade (multiplicador por SpriteRenderer.color)")]
    public Color corTint = Color.white;

    private static readonly DefinicaoDanoPorTempoSO[] Padroes = new DefinicaoDanoPorTempoSO[2];

    /// <summary>O fogo e o veneno iguais aos das torres, para o que nasce das combinacoes.</summary>
    public static DefinicaoDanoPorTempoSO Padrao(TipoEfeitoStatusDot tipo)
    {
        if (Padroes[(int)tipo] != null) return Padroes[(int)tipo];
        bool fogo = tipo == TipoEfeitoStatusDot.Queimadura;
        DefinicaoDanoPorTempoSO d = Padroes[(int)tipo] = CreateInstance<DefinicaoDanoPorTempoSO>();
        (d.tipoEfeito, d.danoPorTick, d.quantidadeTicks) = (tipo, 6, fogo ? 3 : 6);
        d.corTint = fogo ? new Color(1f, 0.72f, 0.5f) : new Color(0.78f, 1f, 0.55f);
        return d;
    }
}
