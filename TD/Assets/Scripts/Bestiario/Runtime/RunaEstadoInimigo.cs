using System.Collections.Generic;
using UnityEngine;

/// <summary>Runas que o jogador pôs nesta criatura, prontas para agir a cada golpe que ela leva.</summary>
public class RunaEstadoInimigo : MonoBehaviour
{
    public readonly List<BestiarioRunaDef> Runas = new();
    public DefinicaoDanoPorTempoSO Veneno;
}
