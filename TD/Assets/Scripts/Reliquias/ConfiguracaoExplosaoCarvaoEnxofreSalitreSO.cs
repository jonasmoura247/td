using UnityEngine;

[CreateAssetMenu(fileName = "ConfiguracaoExplosaoCarvaoEnxofreSalitre", menuName = "TD/Reliquias/Explosão Carvão-Enxofre-Salitre")]
public class ConfiguracaoExplosaoCarvaoEnxofreSalitreSO : ScriptableObject
{
    [Tooltip("Dano somado à explosão de veneno + fogo.")]
    [Min(0)] public int danoExplosao = 30;
}
