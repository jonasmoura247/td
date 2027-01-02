using UnityEngine;

/// <summary>A Bota de Lava: por onde ele anda, o chão fica em brasa por um tempo.</summary>
public class RastroDeBrasas : MonoBehaviour
{
    public const float Passo = 1.6f, Raio = 1f, Tempo = 2.5f;
    private Vector2 _ultima;

    private void Start() => _ultima = transform.position;

    private void Update()
    {
        if (Vector2.Distance(_ultima, transform.position) < Passo) return;
        _ultima = transform.position;
        AreaDeEfeito.Criar(TipoArea.Fogo, _ultima, Raio, Tempo);
    }
}
