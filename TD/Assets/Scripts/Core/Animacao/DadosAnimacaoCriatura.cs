using System;
using UnityEngine;

public enum AcaoCriatura { Parado, Andar, Atacar, Morrer }

/// <summary>Quadros de uma criatura em 8 direções. Gerado pelo menu TD/Importar Folhas do Blender.</summary>
public class DadosAnimacaoCriatura : ScriptableObject
{
    [Serializable]
    public struct Acao
    {
        public int inicio;
        public int quantidade;
        [Tooltip("Segundos por quadro.")] public float tempo;
        public float Duracao => quantidade * tempo;
    }

    [Tooltip("Todos os quadros da direção 0, depois da 1, e assim por diante.")]
    public Sprite[] quadros;
    public int quadrosPorDirecao;
    [Tooltip("Na ordem de AcaoCriatura: parado, andar, atacar, morrer.")]
    public Acao[] acoes;
    [Tooltip("Quadro do ataque em que a arma acerta.")]
    public int quadroDoGolpe;
    [Tooltip("Velocidade em que o passo desenhado combina com o chão.")]
    public float velocidadeDoPasso = 1f;

    public Acao Obter(AcaoCriatura acao) => acoes[(int)acao];

    /// <summary>Parado e andar repetem; atacar e morrer seguram o último quadro.</summary>
    public int Indice(AcaoCriatura acao, int direcao, float tempo)
    {
        Acao a = Obter(acao);
        int n = Mathf.Max(0, Mathf.FloorToInt(tempo / a.tempo));
        bool repete = acao == AcaoCriatura.Parado || acao == AcaoCriatura.Andar;
        n = repete ? n % a.quantidade : Mathf.Min(n, a.quantidade - 1);
        return direcao * quadrosPorDirecao + a.inicio + n;
    }

    public Sprite Quadro(AcaoCriatura acao, int direcao, float tempo) => quadros[Indice(acao, direcao, tempo)];
}
