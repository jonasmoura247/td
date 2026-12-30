using UnityEngine;

public enum TipoTorre { Besta, Fogo, Veneno, Raio, Gelo, Vento, Oleo }

[CreateAssetMenu(fileName = "TorreDados", menuName = "TD/Torre Dados", order = 0)]
public class TorreDadosSO : ScriptableObject
{
    [Header("Identidade")]
    public TipoRaca raca = TipoRaca.Goblin;
    public string nomeExibicao = "Torre";
    public TipoTorre tipo;

    [Header("Economia e vida base")]
    public int custoConstrucao = 0;
    public int vidaMaxima = 50;

    [Header("Combate")]
    public int danoBase = 1;
    public float alcanceAtaque = 8f;
    public float intervaloEntreAtaques = 1.5f;

    [Header("Efeito opcional ao acertar (DoT / status)")]
    [Tooltip("Se preenchido, o projétil aplica este efeito na unidade alvo (ex.: fogo, veneno).")]
    public DefinicaoDanoPorTempoSO efeitoDotAoAcertar;

    [Header("Deteção")]
    public LayerMask layerMaskAlvos;

    [Header("Prioridade de Alvo")]
    [Tooltip("Critério de seleção de alvo. Pode ser alterado em runtime via TorreController.DefinirPrioridadeAlvo().")]
    public PrioridadeAlvoTorre prioridadeAlvo = PrioridadeAlvoTorre.Primeiro;

    [Header("Debug")]
    public bool mostrarGizmos = true;
}
