using UnityEngine;

/// <summary>
/// Regenera vida passivamente ao longo do tempo.
/// Adicione ao prefab do mob junto com UnidadeController.
/// </summary>
[RequireComponent(typeof(UnidadeController))]
public class RegeneracaoVida : MonoBehaviour
{
    [Tooltip("Pontos de vida regenerados por segundo.")]
    public float vidaPorSegundo = 5f;

    public bool soPertoDeArvore;

    private UnidadeController _unidade;
    private float _acumulador;

    private void Awake()
    {
        _unidade = GetComponent<UnidadeController>();
    }

    private void Update()
    {
        if (_unidade == null || !_unidade.EstaVivo) return;
        if (_unidade.GetVidaAtual() >= _unidade.vidaMaxima) return;

        if (soPertoDeArvore && !ArvoreDeCorte.TemPerto(transform.position, HabilidadeDoJogador.RaioDaSeiva)) return;

        _acumulador += Time.deltaTime;
        if (vidaPorSegundo * _acumulador < 1f) return; // a cura é de 1 em 1: por quadro, curaria muito mais que o número

        int cura = RegeneracaoVidaLogica.CalcularCura(vidaPorSegundo, _acumulador);
        if (cura > 0)
        {
            _unidade.CurarVida(cura);
            _acumulador = 0f;
        }
    }
}
