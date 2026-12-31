using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.Rendering;
using UnityEngine.Rendering.Universal;

/// <summary>
/// Câmera da partida. De perto mostra sempre a mesma altura do mapa e a largura que a tela tiver; de longe mostra o mapa inteiro.
/// Anda com WASD ou setas, com o mouse na borda da tela ou arrastando; a roda do mouse afasta e aproxima; C volta ao castelo.
/// </summary>
[DefaultExecutionOrder(-50)] // antes da HUD, que segue pontos do mapa
[RequireComponent(typeof(Camera))]
public class CameraResponsiva : MonoBehaviour
{
    public const float AlturaDePerto = 33.75f;  // 1080 pixels, a 32 por unidade: um pixel da arte por pixel da tela em Full HD
    private const float LarguraMinima = 45f;    // tela em pé afasta até caber isto de lado
    private const float Velocidade = 34f, TempoDoZoom = 0.25f, Borda = 0.012f, FolgaDoArrasto = 0.012f;

    [Tooltip("Tamanho do mapa em unidades do mundo, com o centro no zero.")]
    [SerializeField] private float larguraMapaMundial = 60f;
    [SerializeField] private float alturaMapaMundial = 33.75f;

    private Camera _camera;
    private Vector2 _centro, _pegou;
    private float _afastado, _alvo; // 0 = perto, 1 = mapa inteiro
    private bool _segurando, _arrastando;

    public Vector2 Mapa => new Vector2(larguraMapaMundial, alturaMapaMundial);
    public Rect Limites => new Rect(-Mapa / 2f, Mapa);
    public bool Afastada => _alvo > 0f;
    /// <summary>Zoom extra de relíquia: menor que 1 aproxima.</summary>
    public float Aproximacao { get; set; } = 1f;

    /// <summary>Metade da altura visível de perto e de longe para este formato de tela (largura / altura).</summary>
    public static (float perto, float longe) Tamanhos(Vector2 mapa, float aspecto)
    {
        float longe = Mathf.Max(mapa.y, mapa.x / aspecto) / 2f;
        float perto = Mathf.Max(AlturaDePerto, LarguraMinima / aspecto) / 2f;
        return (Mathf.Min(perto, longe), longe);
    }

    /// <summary>Não deixa a tela sair do mapa; no sentido em que o mapa cabe inteiro, centraliza.</summary>
    public static Vector2 Prender(Vector2 centro, float tamanho, float aspecto, Vector2 mapa)
    {
        float x = Mathf.Max(0f, mapa.x / 2f - tamanho * aspecto), y = Mathf.Max(0f, mapa.y / 2f - tamanho);
        return new Vector2(Mathf.Clamp(centro.x, -x, x), Mathf.Clamp(centro.y, -y, y));
    }

    private void Awake() => _camera = GetComponent<Camera>();

    private const float PixelsPorUnidade = 32f;

    /// <summary>
    /// De longe (ou em janela pequena) cabe mais de um pixel da arte em cada pixel da tela, e a tela pulava linhas inteiras do desenho.
    /// Aí a partida é desenhada no dobro do tamanho e reduzida com suavização. De perto em Full HD fica 1 para 1, sem custo.
    /// </summary>
    public static float Nitidez(float metadeDaAltura, float alturaDaTela) =>
        2f * metadeDaAltura * PixelsPorUnidade > alturaDaTela * 1.01f ? 2f : 1f;

    private static void Desenhar(float escala)
    {
        if (GraphicsSettings.currentRenderPipeline is UniversalRenderPipelineAsset urp && urp.renderScale != escala) urp.renderScale = escala;
    }

    private void OnDisable() => Desenhar(1f);

    private void Start() => IrAoCastelo();

    public void DefinirDimensoesMapa(float largura, float altura) => (larguraMapaMundial, alturaMapaMundial) = (largura, altura);

    public void Olhar(Vector2 ponto)
    {
        _centro = ponto;
        Aplicar();
    }

    public void Afastar(bool longe) => _alvo = longe ? 1f : 0f;

    private void IrAoCastelo()
    {
        var castelo = FindFirstObjectByType<CasteloController>();
        Olhar(castelo != null ? castelo.transform.position : Vector3.zero);
    }

    private void LateUpdate()
    {
        float dt = Mathf.Min(Time.unscaledDeltaTime, 0.05f);
        if (Time.timeScale > 0f) LerEntradas(dt);
        if (_afastado != _alvo)
        {
            // O ponto embaixo do mouse fica parado enquanto o zoom muda.
            Vector2 antes = NoMouse();
            _afastado = Mathf.MoveTowards(_afastado, _alvo, dt / TempoDoZoom);
            Aplicar();
            _centro += antes - NoMouse();
        }
        Aplicar();
    }

    private void LerEntradas(float dt)
    {
        Vector2 mouse = Input.mousePosition;
        bool naTela = mouse.x >= 0f && mouse.y >= 0f && mouse.x <= Screen.width && mouse.y <= Screen.height;
        bool naHud = EventSystem.current != null && EventSystem.current.IsPointerOverGameObject();

        if (naTela && !naHud && Input.mouseScrollDelta.y != 0f) Afastar(Input.mouseScrollDelta.y < 0f);
        if (Input.GetKeyDown(KeyCode.C)) IrAoCastelo();

        var anda = new Vector2(Input.GetAxisRaw("Horizontal"), Input.GetAxisRaw("Vertical"));
        if (anda == Vector2.zero && naTela && Application.isFocused && Input.mousePresent && !_segurando) anda = NaBorda(mouse, new Vector2(Screen.width, Screen.height));
        _centro += Vector2.ClampMagnitude(anda, 1f) * (Velocidade * dt * _camera.orthographicSize / (AlturaDePerto / 2f));

        Arrastar(mouse, naHud);
    }

    /// <summary>Para onde andar com o mouse encostado na borda desta tela.</summary>
    public static Vector2 NaBorda(Vector2 mouse, Vector2 tela)
    {
        float b = tela.y * Borda;
        return new Vector2(mouse.x <= b ? -1f : mouse.x >= tela.x - b ? 1f : 0f, mouse.y <= b ? -1f : mouse.y >= tela.y - b ? 1f : 0f);
    }

    // Qualquer botão (ou o dedo) arrasta; com tropa ou torre na mão, só o do meio, porque os outros colocam e cancelam.
    private void Arrastar(Vector2 mouse, bool naHud)
    {
        bool colocando = (ServicoColocacaoTorre.Instancia != null && ServicoColocacaoTorre.Instancia.ModoColocacaoAtivo) || (ServicoColocacaoUnidade.Instancia != null && ServicoColocacaoUnidade.Instancia.ModoColocacaoAtivo);
        bool apertado = Input.GetMouseButton(2) || (!colocando && (Input.GetMouseButton(0) || Input.GetMouseButton(1)));
        if (!apertado) _segurando = _arrastando = false;
        else if (!_segurando && !naHud && (Input.GetMouseButtonDown(0) || Input.GetMouseButtonDown(1) || Input.GetMouseButtonDown(2))) (_segurando, _pegou) = (true, mouse);
        if (!_segurando) return;
        if (!_arrastando && (mouse - _pegou).magnitude < Screen.height * FolgaDoArrasto) return; // clique com a mão tremida não é arrasto
        if (_arrastando) _centro -= (mouse - _pegou) * (2f * _camera.orthographicSize / Screen.height);
        (_arrastando, _pegou) = (true, mouse);
    }

    private Vector2 NoMouse() => _camera.ScreenToWorldPoint(Input.mousePosition);

    private void Aplicar()
    {
        if (_camera == null) _camera = GetComponent<Camera>();
        float aspecto = _camera.aspect;
        (float perto, float longe) = Tamanhos(Mapa, aspecto);
        float tamanho = perto * Mathf.Pow(longe / perto, Mathf.SmoothStep(0f, 1f, _afastado)) * Aproximacao;
        _centro = Prender(_centro, tamanho, aspecto, Mapa);

        // Anda de pixel em pixel da tela: a arte não treme.
        float pixel = 2f * tamanho / Mathf.Max(1, _camera.pixelHeight);
        var parado = new Vector2(Mathf.Round(_centro.x / pixel), Mathf.Round(_centro.y / pixel)) * pixel;
        _camera.orthographicSize = tamanho;
        Desenhar(Nitidez(tamanho, _camera.pixelHeight));
        transform.position = new Vector3(parado.x, parado.y, transform.position.z) + TremorDaCamera.Desvio;
    }

    private void OnDrawGizmosSelected()
    {
        Gizmos.color = new Color(0f, 1f, 0.5f, 0.4f);
        Gizmos.DrawWireCube(Vector3.zero, Mapa);
    }
}
