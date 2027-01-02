using System.Collections.Generic;
using System.Globalization;
using System.Linq;
using UnityEngine;

/// <summary>Os números de um mercenário com um set, para a tela. Quanto maior o valor, melhor.</summary>
public static class StatusDoMercenario
{
    private static readonly CultureInfo Br = CultureInfo.GetCultureInfo("pt-BR");

    /// <param name="basico">O prefab, sem nada equipado.</param>
    /// <param name="set">Os ids das peças; null onde não há nada.</param>
    public static (string nome, float valor, string texto)[] De(UnidadeController basico, string heroi, IEnumerable<string> set)
    {
        BonusDoSet b = ItensDeHeroi.Somar(heroi, set.Where(id => id != null).Select(ItensDeHeroi.Do));
        (string, float, string) Numero(string nome, float v) => (nome, v, v.ToString("0.#", Br));
        (string, float, string) Porcento(string nome, float v, string sinal = "") => (nome, v, v == 0f ? "0%" : sinal + (v * 100f).ToString("0.#", Br) + "%");
        return new[]
        {
            Numero("Dano", Mathf.RoundToInt(basico.danoBase * (1f + b.dano))),
            Numero("Contra feras", Mathf.RoundToInt(basico.danoBase * (1f + b.dano + b.poderes.contraFeras))),
            Numero("Alvos por golpe", 1 + b.poderes.maisAlvos),
            Numero("Alcance", b.poderes.alcance > 0f ? b.poderes.alcance : basico.TryGetComponent(out SistemaIAUnidade ia) ? ia.alcanceAtaque : 0f),
            Numero("Velocidade", basico.GetComponent<MovimentoUnidade>().velocidade * (1f + b.passo)),
            Numero("Vida", Mathf.RoundToInt(basico.vidaMaxima * (1f + b.vida))),
            Porcento("Armadura", b.menosFisico),
            Porcento("Bloqueio", b.bloqueio),
            Porcento("Desvio", b.desvio),
            Porcento("Dano inimigo", b.poderes.menosDosPertos, "-")
        };
    }
}
