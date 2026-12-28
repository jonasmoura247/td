using UnityEngine;

[System.Serializable]
public class EntradaEstiloTipoDano
{
    public TipoDanoCombate tipo = TipoDanoCombate.Fisico;
    public Color corTexto = Color.white;
}

[CreateAssetMenu(fileName = "BibliotecaEstilosTipoDano", menuName = "TD/Combate/Biblioteca Estilos Tipo Dano")]
public class BibliotecaEstilosTipoDanoSO : ScriptableObject
{
    [SerializeField] private EntradaEstiloTipoDano[] entradas;

    public Color CorDe(TipoDanoCombate tipo)
    {
        EntradaEstiloTipoDano achada = System.Array.Find(entradas, e => e.tipo == tipo);
        return achada != null ? achada.corTexto : Color.white;
    }
}
