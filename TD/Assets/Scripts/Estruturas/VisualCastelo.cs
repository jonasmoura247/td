using UnityEngine;

/// <summary>
/// Desenha o castelo da raça do jogador: inteiro, danificado (metade da vida ou menos) e destruído.
/// A ruína fica no mapa depois que o objeto do castelo some.
/// </summary>
[RequireComponent(typeof(SpriteRenderer), typeof(EstruturasController))]
public class VisualCastelo : MonoBehaviour
{
    public const int Estados = 3;
    private const int OrdemDaSombra = 5;

    [Tooltip("Raça x 3 + estado (inteiro, danificado, destruído), na ordem de TipoRaca.")]
    [SerializeField] private Sprite[] castelos;
    [SerializeField] private Sprite[] sombras;
    [SerializeField] private Sprite[] fogo;
    [SerializeField] private Chama[] chamas;

    /// <summary>Tocha ou incêndio de um castelo; o índice é o mesmo da lista de castelos.</summary>
    [System.Serializable] public struct Chama { public int indice; public Vector2 posicao; }

    private EstruturasController _estrutura;
    private SpriteRenderer _castelo, _sombra;
    private Transform _fogos;

    public TipoRaca Raca { get; private set; }
    public int Estado { get; private set; } = -1;

    public void Configurar(Sprite[] novosCastelos, Sprite[] novasSombras, Sprite[] novoFogo, Chama[] novasChamas = null)
    {
        castelos = novosCastelos;
        sombras = novasSombras;
        fogo = novoFogo;
        chamas = novasChamas;
    }

    /// <summary>Troca os desenhos pelos do mapa da fase; o fogo é o mesmo em todos.</summary>
    public void Vestir(Sprite[] novosCastelos, Sprite[] novasSombras, Chama[] novasChamas)
    {
        Configurar(novosCastelos, novasSombras, fogo, novasChamas);
        if (_castelo != null) Mostrar(Raca, Mathf.Max(0, Estado));
    }

    public static int EstadoPara(float fracaoDaVida) => fracaoDaVida <= 0f ? 2 : fracaoDaVida <= 0.5f ? 1 : 0;

    private void Awake()
    {
        _estrutura = GetComponent<EstruturasController>();
        _castelo = GetComponent<SpriteRenderer>();
        _sombra = new GameObject("Sombra").AddComponent<SpriteRenderer>();
        _sombra.transform.SetParent(transform, false);
        _sombra.sharedMaterial = _castelo.sharedMaterial;
        _sombra.sortingOrder = OrdemDaSombra;
        Mostrar(PerfilJogadorAtivo.Raca, 0);
    }

    private void OnEnable() => _estrutura.AoMudarVida += Atualizar;
    private void OnDisable() => _estrutura.AoMudarVida -= Atualizar;

    private void Atualizar(float fracaoDaVida)
    {
        int estado = EstadoPara(fracaoDaVida);
        if (estado != Estado) Mostrar(Raca, estado);
        if (estado == Estados - 1) DeixarRuina();
    }

    public void Mostrar(TipoRaca raca, int estado)
    {
        if (castelos == null || castelos.Length == 0) return; // Configurar ainda não foi chamado

        Raca = raca;
        Estado = estado;
        int i = (int)raca * Estados + estado;
        _castelo.sprite = castelos[i];
        _castelo.sortingOrder = OrdemPorProfundidade.Calcular(transform.position.y);
        _sombra.sprite = sombras[i];
        AcenderFogos();
    }

    private void DeixarRuina()
    {
        var ruina = new GameObject("RuinaDoCastelo").transform;
        ruina.position = transform.position;
        if (_fogos != null) _fogos.SetParent(ruina, false);
        foreach (SpriteRenderer origem in new[] { _castelo, _sombra })
        {
            var copia = new GameObject(origem.name).AddComponent<SpriteRenderer>();
            copia.transform.SetParent(ruina, false);
            copia.sprite = origem.sprite;
            copia.sharedMaterial = origem.sharedMaterial;
            copia.sortingOrder = origem.sortingOrder;
        }
    }

    private void AcenderFogos()
    {
        if (_fogos != null) Destroy(_fogos.gameObject);
        if (fogo == null || fogo.Length == 0 || chamas == null) return;

        _fogos = new GameObject("Fogos").transform;
        _fogos.SetParent(transform, false);
        foreach (Chama c in chamas)
            if (c.indice == (int)Raca * Estados + Estado)
                FogoAnimado.Criar(_fogos, c.posicao, fogo, _castelo.sortingOrder + 1, c.posicao.x * 1.7f + 20f);
    }
}
