using UnityEngine;

/// <summary>
/// Faz o mob voar diretamente ao castelo ignorando waypoints.
/// A rota vira um ponto só, o castelo; perto dele o SistemaIAUnidade assume como em qualquer mob.
/// </summary>
[RequireComponent(typeof(MovimentoUnidade))]
public class ComportamentoVoador : MonoBehaviour
{
    private MovimentoUnidade _movimento;

    private void Awake()
    {
        _movimento = GetComponent<MovimentoUnidade>();
    }

    private void Start()
    {
        var castelo = FindFirstObjectByType<CasteloController>();
        if (castelo != null) _movimento.DefinirDestino(castelo.transform);
    }
}
