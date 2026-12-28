using UnityEngine;

/// <summary>Diz ao mapa quais cores os números de dano usam para cada tipo.</summary>
[DefaultExecutionOrder(-100)]
public class ConfiguracaoTextoDanoFlutuanteMapa : MonoBehaviour
{
    public static ConfiguracaoTextoDanoFlutuanteMapa Instancia { get; private set; }

    [SerializeField] private BibliotecaEstilosTipoDanoSO bibliotecaEstilosTipoDano;

    public BibliotecaEstilosTipoDanoSO BibliotecaEstilosTipoDano => bibliotecaEstilosTipoDano;

    private void Awake()
    {
        if (Instancia == null) Instancia = this;
    }

    private void OnDestroy()
    {
        if (Instancia == this) Instancia = null;
    }
}
