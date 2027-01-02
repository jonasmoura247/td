using System;
using UnityEngine;

/// <summary>As três últimas só existem nos trabalhadores: andar com a carga, largá-la, e a carga sozinha no chão.</summary>
public enum AcaoCriatura { Parado, Andar, Atacar, Morrer, Carregar, Largar, Carga, Dancar }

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
    [Tooltip("Na ordem de AcaoCriatura: parado, andar, atacar, morrer; nos trabalhadores, também carregar, largar e carga.")]
    public Acao[] acoes;
    [Tooltip("Quadro do ataque em que a arma acerta.")]
    public int quadroDoGolpe;
    [Tooltip("Velocidade em que o passo desenhado combina com o chão.")]
    public float velocidadeDoPasso = 1f;
    [Tooltip("Dança da vitória, só de frente. Vem de uma folha à parte.")]
    public Sprite[] danca = new Sprite[0];
    public float tempoDaDanca = 0.1f;
    [Tooltip("Pose com arma de duas mãos, nas 8 direções: parado, andar, corte e tiro. Só os mercenários têm.")]
    public Sprite[] duasMaos = new Sprite[0];

    public bool Tem(AcaoCriatura acao) => (int)acao < acoes.Length;
    public Acao Obter(AcaoCriatura acao) => acoes[(int)acao];

    /// <summary>Parado, andar e carregar repetem; as outras seguram o último quadro.</summary>
    public int Indice(AcaoCriatura acao, int direcao, float tempo)
    {
        Acao a = Obter(acao);
        int n = Mathf.Max(0, Mathf.FloorToInt(tempo / a.tempo));
        bool repete = acao is AcaoCriatura.Parado or AcaoCriatura.Andar or AcaoCriatura.Carregar;
        n = repete ? n % a.quantidade : Mathf.Min(n, a.quantidade - 1);
        return direcao * quadrosPorDirecao + a.inicio + n;
    }

    /// <summary>Quem ainda não tem dança fica parado, de frente.</summary>
    public Sprite Danca(float tempo) => danca.Length > 0 ? danca[Mathf.FloorToInt(tempo / tempoDaDanca) % danca.Length] : Quadro(AcaoCriatura.Parado, DirecaoIsometrica.De(Vector2.down, 0), tempo);

    public Sprite Quadro(AcaoCriatura acao, int direcao, float tempo) => quadros[Indice(acao, direcao, tempo)];
}
