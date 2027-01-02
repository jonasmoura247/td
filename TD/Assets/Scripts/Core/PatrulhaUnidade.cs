using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>
/// Ordem que o jogador deu à tropa: um ponto é um posto (vai e defende ali); dois ou mais são uma rota (vai e volta).
/// Com <see cref="SistemaIAUnidade"/>, a luta interrompe e depois a tropa volta sozinha para a ordem.
/// </summary>
[RequireComponent(typeof(MovimentoUnidade))]
public class PatrulhaUnidade : MonoBehaviour
{
    public const int MaxPontos = 5;
    private const float Chegada = 0.4f, QuasePerto = 2.5f, SemAvancar = 0.5f, Desistir = 2f, MeiaEstrada = 1.5f;
    private const int SemConstrucao = 1 << 4;

    private MovimentoUnidade _movimento;
    private UnidadeController _unidade;
    private SistemaIAUnidade _ia;
    private Rigidbody2D _rb;

    private Vector2[] _pontos = new Vector2[0];
    private Vector2 _pontoA;
    private int _indo, _sentido = 1;
    private bool _patrulhando, _suspensa, _parada;
    private float _menorDistancia = float.MaxValue, _avancouEm;

    public bool EstaPatrulhando => _patrulhando && (_unidade == null || _unidade.EstaVivo);
    /// <summary>Acabou de receber a ordem e ainda não chegou: não para para escolher briga no caminho.</summary>
    public bool Indo { get; private set; }
    public IReadOnlyList<Vector2> Pontos => _pontos;

    private void Awake()
    {
        _movimento = GetComponent<MovimentoUnidade>();
        _unidade = GetComponent<UnidadeController>();
        _ia = GetComponent<SistemaIAUnidade>();
        _rb = GetComponent<Rigidbody2D>();
    }

    /// <summary>Deixa a tropa pronta para receber ordens, com posto onde nasceu.</summary>
    public static PatrulhaUnidade Preparar(UnidadeController tropa)
    {
        GameObject go = tropa.gameObject;
        if (!go.TryGetComponent(out SistemaIAUnidade ia))
        {
            ia = go.AddComponent<SistemaIAUnidade>();
            float alcance = tropa.AlcanceDeTiro;
            if (alcance > 0f) AtirarParada(ia, alcance);
        }
        ia.velocidadePerseguicao = 0f; // persegue no mesmo passo em que anda
        if (!go.TryGetComponent(out PatrulhaUnidade ordem)) ordem = go.AddComponent<PatrulhaUnidade>();
        ia.Obedecer(ordem);
        ordem.Ordenar(go.transform.position);
        return ordem;
    }

    /// <summary>Atira de onde está, sem perseguir nem fugir.</summary>
    public static void AtirarParada(SistemaIAUnidade ia, float alcance) =>
        (ia.ehRanged, ia.perseguirAlvo, ia.distanciaSegurancaKite, ia.alcanceAtaque, ia.alcanceDeteccao) = (true, false, 0f, alcance, alcance - 1.5f);

    /// <summary>Um ponto: posto. Dois ou mais: rota. Larga a luta e vai.</summary>
    public void Ordenar(params Vector2[] pontos)
    {
        if (pontos.Length == 0) return;
        _pontos = pontos.Take(MaxPontos).ToArray();
        (_patrulhando, _sentido) = (true, 1);
        IrPara(_pontos.Length > 1 && Vector2.Distance(transform.position, _pontos[0]) <= Chegada ? 1 : 0);
        (Indo, _suspensa) = (true, false);
        if (_ia == null) _movimento.EntrarModoLivre();
        else _ia.LimparAlvo();
    }

    public void DefinirPontoA(Vector3 ponto) => _pontoA = ponto;
    public void DefinirPontoB(Vector3 ponto)
    {
        Ordenar(_pontoA, ponto);
        Indo = false;
    }

    /// <summary>O lugar está ao alcance de quem cumpre esta ordem? Fora dela, a tropa não persegue.</summary>
    public bool Cobre(Vector2 lugar, float alcance)
    {
        if (!_patrulhando) return true;
        if (_pontos.Length == 1) return Vector2.Distance(lugar, _pontos[0]) <= alcance;
        return PertoDaLinha(lugar, _pontos, alcance);
    }

    /// <summary>Dá para uma tropa ficar aqui? Na estrada e na ponte, sim; na água, no penhasco e no castelo, não.</summary>
    public static bool PodeFicar(Vector2 lugar)
    {
        if (!Physics2D.OverlapPointAll(lugar, SemConstrucao).Any(c => c is PolygonCollider2D || !c.isTrigger)) return true;
        var ondas = FindFirstObjectByType<WaveManager>();
        return ondas != null && ondas.Rotas != null && ondas.Rotas.Cast<Transform>().Any(r => PertoDaLinha(lugar, r.Cast<Transform>().Select(p => (Vector2)p.position).ToArray(), MeiaEstrada));
    }

    private static bool PertoDaLinha(Vector2 p, Vector2[] linha, float distancia)
    {
        for (int i = 0; i < linha.Length - 1; i++)
        {
            Vector2 a = linha[i], ab = linha[i + 1] - a;
            if (Vector2.Distance(p, a + ab * Mathf.Clamp01(Vector2.Dot(p - a, ab) / Mathf.Max(0.0001f, ab.sqrMagnitude))) <= distancia) return true;
        }
        return false;
    }

    // No passo da física: a lentidão e a pressa (EstadoDaUnidade) corrigem esta velocidade a cada passo e não podem somar.
    private void FixedUpdate()
    {
        if (!_patrulhando || _suspensa) return;
        if (_unidade != null && !_unidade.EstaVivo)
        {
            _patrulhando = false;
            return;
        }

        float falta = Vector2.Distance(_rb.position, _pontos[_indo]);
        if (_parada) // no posto; só volta se foi empurrada para longe
        {
            if (falta <= QuasePerto) { _rb.linearVelocity = Vector2.zero; return; }
            IrPara(_indo);
        }

        if (falta < _menorDistancia - 0.05f) (_menorDistancia, _avancouEm) = (falta, Time.time);
        // Com outra tropa no mesmo lugar ela nunca pisa no ponto exato: perto e sem avançar também vale.
        if (falta <= Chegada || (falta <= QuasePerto && Time.time - _avancouEm > SemAvancar)) Chegou();
        else
        {
            if (Time.time - _avancouEm > Desistir) Indo = false; // caminho fechado: ao menos luta onde está
            _rb.linearVelocity = (Rio.Caminho(_rb.position, _pontos[_indo]) - _rb.position).normalized * _movimento.velocidade;
        }
    }

    private void Chegou()
    {
        Indo = false;
        _rb.linearVelocity = Vector2.zero;
        if (_pontos.Length == 1) { _parada = true; return; }
        if (_indo + _sentido < 0 || _indo + _sentido >= _pontos.Length) _sentido = -_sentido;
        IrPara(_indo + _sentido);
    }

    private void IrPara(int ponto) => (_indo, _parada, _menorDistancia, _avancouEm) = (ponto, false, float.MaxValue, Time.time);

    /// <summary>Para sem esquecer a ordem (chamado pela IA ao entrar em luta).</summary>
    public void SuspenderPatrulha()
    {
        _suspensa = true;
        _rb.linearVelocity = Vector2.zero;
    }

    /// <summary>Volta a cumprir a ordem (chamado pela IA quando a luta acaba).</summary>
    public void RetomarPatrulha()
    {
        _suspensa = false;
        if (_patrulhando) IrPara(_indo);
    }

    /// <summary>Esquece a ordem.</summary>
    public void CancelarPatrulha()
    {
        _patrulhando = false;
        if (_ia == null) _movimento.PararMovimento();
    }
}
