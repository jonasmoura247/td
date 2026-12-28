using UnityEngine;

/// <summary>Relíquia passiva: a explosão de veneno + fogo, que toda partida tem, fica mais forte.</summary>
public class EfeitoCarvaoEnxofreSalitre : MonoBehaviour, IReliquiaEfeito
{
    [SerializeField] private ConfiguracaoExplosaoCarvaoEnxofreSalitreSO configuracao;

    /// <summary>Configuração do prefab ativo na partida (última relíquia deste tipo iniciada).</summary>
    public static ConfiguracaoExplosaoCarvaoEnxofreSalitreSO ConfiguracaoAtiva { get; private set; }

    /// <summary>Dano a mais na explosão; 0 sem a relíquia equipada.</summary>
    public static int DanoExtra()
    {
        if (ReliquiasManager.Instance == null || !ReliquiasManager.Instance.GetReliquiasEquipadasParaEfeitos().Contains(ReliquiaIds.CarvaoEnxofreSalitre)) return 0;
        return ConfiguracaoAtiva != null ? ConfiguracaoAtiva.danoExplosao : 30;
    }

    public void Iniciar(ReliquiaContext contexto)
    {
        if (configuracao != null)
            ConfiguracaoAtiva = configuracao;
    }

    public void Encerrar()
    {
        if (ConfiguracaoAtiva == configuracao)
            ConfiguracaoAtiva = null;
    }
}
