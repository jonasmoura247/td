using UnityEngine;

/// <summary>Toca os quadros de um efeito da folha de efeitos e some. Pode repetir e pode seguir alguém.</summary>
[RequireComponent(typeof(SpriteRenderer))]
public class EfeitoVisual : MonoBehaviour
{
    private const int NoChao = 2; // acima do chão e da água, abaixo de todo o resto

    private SpriteRenderer _sprite;
    private Sprite[] _quadros;
    private Transform _seguir;
    private float _tempo, _fps, _duracao;
    private int _frente;
    private bool _segue;

    /// <summary>Distância de quem ele segue.</summary>
    public Vector3 Desvio { get; set; }

    /// <param name="duracao">0 = toca uma vez; mais que isso = repete até o tempo acabar.</param>
    /// <param name="frente">Passos à frente de quem está na mesma altura. Negativo = pintado no chão.</param>
    public static EfeitoVisual Tocar(string nome, Vector3 onde, float fps, int frente = 1, float duracao = 0f, float espera = 0f, Transform seguir = null)
    {
        Sprite[] quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Efeitos, nome);
        if (quadros.Length == 0) quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Estados, nome);
        if (quadros.Length == 0) quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Elementos, nome);
        if (quadros.Length == 0) quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Impacto, nome);
        if (quadros.Length == 0) quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Tiros, nome);
        if (quadros.Length == 0) quadros = FolhaDeSprites.Quadros(FolhaDeSprites.Poderes, nome);
        if (quadros.Length == 0) return null;
        var e = new GameObject("Efeito_" + nome).AddComponent<EfeitoVisual>();
        (e._quadros, e._fps, e._frente, e._tempo, e._seguir, e._segue) = (quadros, fps, frente, -espera, seguir, seguir != null);
        e._duracao = duracao > 0f ? duracao : quadros.Length / fps;
        e._sprite = e.GetComponent<SpriteRenderer>();
        e.transform.position = onde;
        e.Mostrar();
        return e;
    }

    public EfeitoVisual Pintar(Color cor, float escala = 1f)
    {
        _sprite.color = cor;
        transform.localScale = Vector3.one * escala;
        return this;
    }

    /// <summary>Tira do mapa os efeitos com esse nome perto do ponto.</summary>
    public static void Apagar(string nome, Vector2 onde, float raio)
    {
        foreach (EfeitoVisual e in FindObjectsByType<EfeitoVisual>(FindObjectsSortMode.None))
            if (e.name == "Efeito_" + nome && Vector2.Distance(e.transform.position, onde) < raio) Destroy(e.gameObject);
    }

    private void LateUpdate()
    {
        _tempo += Time.deltaTime;
        if (_tempo >= _duracao || (_segue && _seguir == null)) Destroy(gameObject);
        else Mostrar();
    }

    private void Mostrar()
    {
        if (_segue) transform.position = _seguir.position + Desvio;
        _sprite.sprite = _tempo < 0f ? null : _quadros[(int)(_tempo * _fps) % _quadros.Length];
        _sprite.sortingOrder = _frente < 0 ? NoChao : OrdemPorProfundidade.Calcular(transform.position.y) + _frente;
    }
}
