using UnityEngine;

/// <summary>
/// Animação de criatura em 8 direções: parado, andar, atacar e morrer.
/// Substitui AnimacaoSpritePorVelocidade2D + AnimacaoAtaqueSprite nos prefabs novos.
/// </summary>
[DisallowMultipleComponent]
[RequireComponent(typeof(UnidadeController), typeof(SpriteRenderer))]
public class AnimadorCriatura : MonoBehaviour, IMorteListener
{
    [SerializeField] private DadosAnimacaoCriatura dados;
    [SerializeField] private float velocidadeMinima = 0.2f;

    private SpriteRenderer _sprite;
    private Rigidbody2D _rb;
    private UnidadeController _unidade;
    private SistemaIAUnidade _ia;
    private float _tempo;
    private float _ritmoAtaque = 1f;
    private float _travadoAte;

    public AcaoCriatura Acao { get; private set; } = AcaoCriatura.Parado;
    public int Direcao { get; private set; }
    /// <summary>Com a carga nas costas até largar.</summary>
    public bool Carregando { get; set; }

    public void Configurar(DadosAnimacaoCriatura novosDados) => dados = novosDados;

    private void Awake()
    {
        _sprite = GetComponent<SpriteRenderer>();
        _rb = GetComponent<Rigidbody2D>();
        _unidade = GetComponent<UnidadeController>();
        _ia = GetComponent<SistemaIAUnidade>();
    }

    private void OnEnable() => _unidade.OnAtaqueExecutado += AoAtacar;
    private void OnDisable() => _unidade.OnAtaqueExecutado -= AoAtacar;

    private void AoAtacar()
    {
        if (dados == null || Acao == AcaoCriatura.Dancar) return;

        // Quem ataca rápido acelera a animação; quem ataca devagar não a arrasta.
        DadosAnimacaoCriatura.Acao ataque = dados.Obter(AcaoCriatura.Atacar);
        _ritmoAtaque = Mathf.Max(1f, ataque.Duracao / _unidade.GetIntervaloAtaque());
        _unidade.AtrasoDoGolpe = dados.quadroDoGolpe * ataque.tempo / _ritmoAtaque;

        Acao = AcaoCriatura.Atacar;
        _tempo = 0f;
        OlharParaAlvo();
    }

    /// <summary>Põe a carga no chão, meio de frente para nós, para ela aparecer. Devolve quanto demora.</summary>
    public float Largar()
    {
        if (dados == null || !dados.Tem(AcaoCriatura.Largar)) return 0f;
        (Acao, _tempo) = (AcaoCriatura.Largar, 0f);
        OlharPara((Vector2)transform.position + new Vector2(-2f, -1f));
        return dados.Obter(AcaoCriatura.Largar).Duracao;
    }

    /// <summary>A carga fica no chão por um instante, onde o gesto a deixou.</summary>
    public void DeixarCarga()
    {
        Carregando = false;
        if (dados != null && dados.Tem(AcaoCriatura.Carga)) CorpoCaindo.Criar(dados, Direcao, _sprite, AcaoCriatura.Carga);
        Trocar(AcaoCriatura.Parado);
    }

    /// <summary>A comemoração, até sair do mapa. Continua com o jogo parado no fim da partida.</summary>
    public void Dancar()
    {
        (Carregando, _travadoAte) = (false, 0f);
        Trocar(AcaoCriatura.Dancar);
    }

    /// <summary>Segura o quadro atual por um instante.</summary>
    public void Travar(float segundos) => _travadoAte = Time.time + segundos;

    private void LateUpdate()
    {
        if (dados == null || Time.time < _travadoAte) return;

        float dt = Time.deltaTime;
        if (Acao == AcaoCriatura.Dancar)
        {
            _sprite.sprite = dados.Danca(_tempo += Time.unscaledDeltaTime);
            return;
        }
        if (Acao == AcaoCriatura.Atacar)
        {
            _tempo += dt * _ritmoAtaque;
            if (_tempo >= dados.Obter(AcaoCriatura.Atacar).Duracao) Trocar(AcaoCriatura.Parado);
        }

        if (Acao == AcaoCriatura.Largar) _tempo += dt; // segura o último quadro até DeixarCarga
        else if (Acao != AcaoCriatura.Atacar)
        {
            Vector2 v = _rb != null ? _rb.linearVelocity : Vector2.zero;
            if (EmCombate())
            {
                Trocar(AcaoCriatura.Parado);
                OlharParaAlvo();
                _tempo += dt;
            }
            else if (v.magnitude >= velocidadeMinima)
            {
                Trocar(ComCarga ? AcaoCriatura.Carregar : AcaoCriatura.Andar);
                Direcao = DirecaoIsometrica.De(v, Direcao);
                _tempo += dt * Mathf.Clamp(v.magnitude / dados.velocidadeDoPasso, 0.5f, 2f);
            }
            else if (ComCarga) Trocar(AcaoCriatura.Carregar); // parado com o peso nas costas: segura o passo
            else
            {
                Trocar(AcaoCriatura.Parado);
                _tempo += dt;
            }
        }

        _sprite.sprite = dados.Quadro(Acao, Direcao, _tempo);
    }

    private bool ComCarga => Carregando && dados.Tem(AcaoCriatura.Carregar);

    private void Trocar(AcaoCriatura nova)
    {
        if (Acao == nova) return;
        Acao = nova;
        _tempo = 0f;
    }

    // No combate o corpo recebe empurrões de separação; isso não é andar.
    private bool EmCombate() => _ia != null && _ia.AlvoAtual != null &&
        (_ia.Estado == EstadoIA.Atacando || _ia.Estado == EstadoIA.Combate);

    private void OlharParaAlvo()
    {
        if (_ia != null && _ia.AlvoAtual != null) OlharPara(_ia.AlvoAtual.transform.position);
    }

    public void OlharPara(Vector2 ponto) => Direcao = DirecaoIsometrica.De(ponto - (Vector2)transform.position, Direcao);

    /// <summary>O corpo é um objeto à parte: a unidade some na hora de sempre e a onda não espera a animação.</summary>
    public void OnMorte(UnidadeController unidade)
    {
        if (dados == null) return;
        CorpoCaindo.Criar(dados, Direcao, _sprite);
        _sprite.enabled = false;
    }
}
