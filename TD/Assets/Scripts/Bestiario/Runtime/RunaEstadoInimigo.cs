using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Runas que o jogador pôs nesta criatura, prontas para agir a cada golpe que ela leva.</summary>
public class RunaEstadoInimigo : MonoBehaviour
{
    public readonly List<BestiarioRunaDef> Runas = new();
    public DefinicaoDanoPorTempoSO Veneno;

    private static BestiarioRunaDef De(UnidadeController u, TipoEfeitoRuna tipo) => u.TryGetComponent(out RunaEstadoInimigo st) ? st.Runas.FirstOrDefault(r => r.tipoEfeito == tipo) : null;

    /// <summary>O número da runa, ou 0 se a criatura não a tem.</summary>
    public static float Valor(UnidadeController u, TipoEfeitoRuna tipo) => De(u, tipo)?.parametroValor ?? 0f;

    /// <summary>A criatura tem a runa e o sorteio dela deu certo.</summary>
    public static bool Saiu(UnidadeController u, TipoEfeitoRuna tipo) => De(u, tipo) is { } r && Random.value < r.parametroChance;

    /// <summary>Quanto a mais esta criatura leva de qualquer dano.</summary>
    public static float DanoAMais(UnidadeController u) => Valor(u, TipoEfeitoRuna.DanoAMais) + (u.GetVidaAtual() <= u.vidaMaxima * HabilidadeDoJogador.PoucaVida ? Valor(u, TipoEfeitoRuna.DanoComPoucaVida) : 0f);
}
