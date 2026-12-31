using UnityEngine;

/// <summary>Movimento do cenário: o rio com a cachoeira, as tochas da estrada e as pás do moinho.</summary>
public class CenarioAnimado : MonoBehaviour
{
    private const int OrdemDaAgua = 1;     // logo acima do chão
    private const int FrenteDoPilar = 12;  // a chama fica na frente do pilar que a segura

    [SerializeField] private Sprite[] agua, fogo;
    [SerializeField] private Vector2 posicaoDaAgua;
    [Tooltip("x e y da chama; z = altura na tela do pé do pilar, para a ordem de desenho.")]
    [SerializeField] private Vector3[] tochas = new Vector3[0];
    [SerializeField] private Sprite[] pas;
    [Tooltip("x e y do eixo das pás do moinho; z = pé do moinho.")]
    [SerializeField] private Vector3 moinho;

    public void Configurar(Sprite[] novaAgua, Vector2 onde, Sprite[] novoFogo, Vector3[] novasTochas)
    {
        agua = novaAgua;
        posicaoDaAgua = onde;
        fogo = novoFogo;
        tochas = novasTochas;
    }

    public void ConfigurarMoinho(Sprite[] quadros, Vector3 onde) => (pas, moinho) = (quadros, onde);

    private void Start()
    {
        if (agua != null && agua.Length > 0) FogoAnimado.Criar(transform, posicaoDaAgua, agua, OrdemDaAgua, 0f);
        if (pas != null && pas.Length > 0) FogoAnimado.Criar(transform, (Vector2)moinho, pas, OrdemPorProfundidade.Calcular(moinho.z) + FrenteDoPilar, 0f);
        foreach (Vector3 t in tochas)
            FogoAnimado.Criar(transform, (Vector2)t, fogo, OrdemPorProfundidade.Calcular(t.z) + FrenteDoPilar, t.x * 1.7f + 60f);
    }
}
