using UnityEngine;

[CreateAssetMenu(fileName = "ReliquiaDef", menuName = "TD/Reliquias/Reliquia Def")]
public class ReliquiaDef : ScriptableObject
{
    public string idReliquia;
    public string nomeExibicao;
    [TextArea(2, 6)]
    public string descricao;
    public Sprite icone;
    public UnityEngine.Object prefabEfeitoPartida;
    public RaridadeReliquia raridade = RaridadeReliquia.Comum;
    [Tooltip("Id do chefe que deixa cair. Vazio = vendida nas tendas.")]
    public string chefe = "";

    private static readonly int[] Precos = { 300, 600, 1200, 2500 };
    /// <summary>Quanto custa na tenda, em ouro do perfil.</summary>
    public int Preco => Precos[(int)raridade];
}
