using UnityEngine;

/// <summary>Movimento do cenário: o rio com a cachoeira e as tochas da estrada.</summary>
public class CenarioAnimado : MonoBehaviour
{
    private const int OrdemDaAgua = 1;     // logo acima do chão
    private const int FrenteDoPilar = 12;  // a chama fica na frente do pilar que a segura

    [SerializeField] private Sprite[] agua, fogo;
    [SerializeField] private Vector2 posicaoDaAgua;
    [Tooltip("x e y da chama; z = altura na tela do pé do pilar, para a ordem de desenho.")]
    [SerializeField] private Vector3[] tochas;

    public void Configurar(Sprite[] novaAgua, Vector2 onde, Sprite[] novoFogo, Vector3[] novasTochas)
    {
        agua = novaAgua;
        posicaoDaAgua = onde;
        fogo = novoFogo;
        tochas = novasTochas;
    }

    private void Start()
    {
        if (agua != null && agua.Length > 0) FogoAnimado.Criar(transform, posicaoDaAgua, agua, OrdemDaAgua, 0f);
        foreach (Vector3 t in tochas)
            FogoAnimado.Criar(transform, (Vector2)t, fogo, OrdemPorProfundidade.Calcular(t.z) + FrenteDoPilar, t.x * 1.7f + 60f);
    }
}
