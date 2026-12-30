using UnityEngine;
using UnityEngine.UI;
using TMPro;

/// <summary>
/// Compra mineiro ou lenhador na porta do castelo. Cada raça tem as suas versões (homem, mulher, branco, negro) em Resources/Trabalhadores, e a compra sorteia uma.
/// </summary>
public class BotaoUnidadesMineiroHumanoController : MonoBehaviour
{
    [Header("Configuracao")]
    [SerializeField] private int custoOuro = 70;
    [SerializeField] private string nomeInstancia = "HumanoMineiro";

    [Header("Referencias")]
    [SerializeField] private TextMeshProUGUI textoCusto;
    [SerializeField] private Button botao;

    private GameObject[] _mineiros, _lenhadores;

    private void OnEnable()
    {
        if (botao != null)
            botao.onClick.AddListener(TentarSpawnarMineiro);
        AtualizarTexto();
    }

    private void OnDisable()
    {
        if (botao != null)
            botao.onClick.RemoveListener(TentarSpawnarMineiro);
    }

    private void Start()
    {
        AtualizarTexto();
    }

    private void AtualizarTexto()
    {
        if (textoCusto != null)
            textoCusto.text = custoOuro.ToString();
    }

    public int Custo => HabilidadeDoJogador.CustoDaTropa(custoOuro);

    public static GameObject[] Versoes(string tipo) => Resources.LoadAll<GameObject>("Trabalhadores/" + tipo);

    /// <summary>Carrega as versões antes da primeira compra, para o clique não engasgar.</summary>
    public void Preparar() => (_mineiros, _lenhadores) = (_mineiros ?? Versoes(nomeInstancia), _lenhadores ?? Versoes(nomeInstancia.Replace("Mineiro", "Lenhador")));

    public void TentarSpawnarMineiro() { Preparar(); Comprar(_mineiros); }
    public void TentarSpawnarLenhador() { Preparar(); Comprar(_lenhadores); }

    private void Comprar(GameObject[] versoes)
    {
        if (OuroManager.Instance == null)
            return;

        if (versoes.Length == 0)
            return;

        if (!OuroManager.Instance.GastarOuro(Custo))
            return;

        Vector2 posicaoSpawn = MineiroAliadoController.PortaDoCastelo;
        GameObject versao = versoes[Random.Range(0, versoes.Length)];
        Instantiate(versao, posicaoSpawn, Quaternion.identity).name = versao.name;
    }
}
