using System.Linq;
using UnityEngine;

/// <summary>Desenha a torre da raça do jogador: o corpo de cada nível e a arma que gira, mira, solta clarão e recua.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class VisualTorre : MonoBehaviour
{
    [System.Serializable]
    private class Boca { public string nome; public float piso, altura, comprimento, inclinacao; }
    [System.Serializable]
    private class Bocas { public Boca[] bocas; }

    public const int Direcoes = 16;
    private const float Passo = 2f * Mathf.PI / Direcoes, Giro = 6f, Folga = 0.25f, Pausa = 0.25f;
    private const float Lado = 48.083f / 32f, Fundo = 24.0415f / 32f, Alto = 58.89f / 32f; // a mesma projeção do Blender
    private const int DirecaoInicial = 14;

    [SerializeField] private TipoTorre tipo;
    [SerializeField] private SpriteRenderer arma;

    private SpriteRenderer _corpo;
    private Boca _boca;
    private float _angulo = DirecaoInicial * Passo, _desdeOTiro = 99f;
    private int _nivel;

    private static string Raca => PerfilJogadorAtivo.Raca.ToString().ToLowerInvariant();
    private static string Folha => "Torres/" + Raca;
    private string Nome => tipo.ToString().ToLowerInvariant();
    private int Direcao => Mathf.RoundToInt(_angulo / Passo) % Direcoes;

    /// <summary>Corpo e arma parados, para a prévia de construção (funciona no prefab).</summary>
    public Sprite Atual => FolhaDeSprites.Um(Folha, $"corpo_{Nome}_0");
    public Sprite ArmaParada => FolhaDeSprites.Um(Folha, $"arma_{Nome}_0_d{DirecaoInicial}_q0");

    public int Nivel
    {
        get => _nivel;
        set
        {
            _nivel = value;
            _corpo.sprite = FolhaDeSprites.Um(Folha, $"corpo_{Nome}_{value}");
            _boca = JsonUtility.FromJson<Bocas>(Resources.Load<TextAsset>(Folha).text).bocas.First(b => b.nome == $"{Nome}_{value}");
            Desenhar();
        }
    }

    public void Configurar(TipoTorre novoTipo, SpriteRenderer novaArma) => (tipo, arma) = (novoTipo, novaArma);

    private void Awake()
    {
        _corpo = GetComponent<SpriteRenderer>();
        Nivel = 0;
    }

    private void LateUpdate()
    {
        _desdeOTiro += Time.deltaTime;
        Desenhar();
    }

    /// <summary>Gira a arma para o ponto. Verdadeiro quando já está apontada.</summary>
    public bool Mirar(Vector2 alvo)
    {
        Vector2 d = alvo - (Vector2)transform.position - Vector2.up * (_boca.piso + _boca.altura);
        float x = d.x, y = -d.y; // na tela do Blender o y desce
        float falta = Mathf.DeltaAngle(_angulo * Mathf.Rad2Deg, Mathf.Atan2(x - 2f * y, x + 2f * y) * Mathf.Rad2Deg) * Mathf.Deg2Rad;
        if (_desdeOTiro > Pausa) _angulo = Mathf.Repeat(_angulo + Mathf.Clamp(falta, -Giro * Time.deltaTime, Giro * Time.deltaTime), 2f * Mathf.PI);
        return Mathf.Abs(falta) < Folga;
    }

    /// <summary>Clarão e recuo. Devolve a ponta da arma, de onde sai o tiro.</summary>
    public Vector3 Disparar()
    {
        _desdeOTiro = 0f;
        Vector2 frente = Frente() * (_boca.comprimento * Mathf.Cos(_boca.inclinacao));
        float altura = _boca.piso + _boca.altura + _boca.comprimento * Mathf.Sin(_boca.inclinacao) * Alto;
        return transform.position + new Vector3(frente.x, frente.y + altura);
    }

    // Para onde a arma aponta no chão, já na tela.
    private Vector2 Frente()
    {
        float a = Direcao * Passo, c = Mathf.Cos(a), s = Mathf.Sin(a);
        return new Vector2((c + s) * Lado, -(c - s) * Fundo);
    }

    private void Desenhar()
    {
        if (arma == null) return;
        bool balestra = tipo == TipoTorre.Besta && PerfilJogadorAtivo.Raca != TipoRaca.Anao; // o anão usa canhão duplo
        int quadro = tipo == TipoTorre.Besta ? (_desdeOTiro < (balestra ? 0.6f : 0.1f) ? 1 : 0) : _desdeOTiro < 0.1f ? 2 : (int)(Time.time * 6f) % 2;
        arma.sprite = FolhaDeSprites.Um(Folha, $"arma_{Nome}_{_nivel}_d{Direcao:00}_q{quadro}");
        float recuo = _desdeOTiro < 0.05f ? 6f : _desdeOTiro < 0.11f ? 4f : _desdeOTiro < 0.18f ? 2f : _desdeOTiro < 0.24f ? 1f : 0f;
        Vector2 p = -Frente() / Lado * recuo;
        arma.transform.localPosition = new Vector3(Mathf.Round(p.x), Mathf.Round(p.y)) / 32f;
    }
}
