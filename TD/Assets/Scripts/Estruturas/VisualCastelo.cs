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

    private EstruturasController _estrutura;
    private SpriteRenderer _castelo, _sombra;
    private Transform _fogos;

    public TipoRaca Raca { get; private set; }
    public int Estado { get; private set; } = -1;

    public void Configurar(Sprite[] novosCastelos, Sprite[] novasSombras, Sprite[] novoFogo)
    {
        castelos = novosCastelos;
        sombras = novasSombras;
        fogo = novoFogo;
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
        _castelo.sortingOrder = OrdemPorProfundidade.Calcular(transform.position.y);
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

    // Posições no chão isométrico + altura, iguais às do desenho no Blender.
    private void AcenderFogos()
    {
        if (_fogos != null) Destroy(_fogos.gameObject);
        if (fogo == null || fogo.Length == 0) return;

        _fogos = new GameObject("Fogos").transform;
        _fogos.SetParent(transform, false);
        if (Estado > 0)
        {
            Acender(1.3f, -0.2f, Estado == 1 ? 2.75f : 0.9f);
            Acender(2.4f, -2.2f, 1.2f);
        }
        if (Estado == Estados - 1) return;

        float altura = Raca == TipoRaca.Goblin ? 3.3f : Raca == TipoRaca.Humano ? 3.5f : Raca == TipoRaca.Anao ? 3.2f : 0f;
        if (altura > 0f)
        {
            if (Estado == 0) Acender(3f, -3f, altura); // a torre da frente é a primeira a cair
            Acender(3f, 3f, altura);
            Acender(-3f, -3f, altura);
            Acender(-3f, 3f, altura);
        }
        if (Raca == TipoRaca.Anao)
        {
            Acender(0f, 0f, 5.34f);
            Acender(1.35f, 0.95f, 3.33f);
        }
    }

    private void Acender(float x, float y, float z) => FogoAnimado.Criar(
        _fogos, new Vector3((x + y) * 1.5025f, (y - x) * 0.7513f + z * 1.8404f), fogo, _castelo.sortingOrder + 1, x * 1.7f + y + 9f);
}
