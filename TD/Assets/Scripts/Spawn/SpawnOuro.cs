using UnityEngine;

public class SpawnOuro : MonoBehaviour
{
    [Header("Configura??o do Spawn de Ouro")]
    public GameObject prefabMinerio;
    public int quantidadeParaGerar = 10;
    public float intervaloSpawn = 5f;

    [Header("Range de Spawn (relativo ? base)")]
    [Tooltip("Dist?ncia m?nima da base para o min?rio nascer")]
    [SerializeField] private float distanciaMinimaBase = 10f;
    [Tooltip("Dist?ncia m?xima da base para o min?rio nascer")]
    [SerializeField] private float distanciaMaximaBase = 50f;

    [Header("Fallback - ?rea fixa (se base n?o existir)")]
    [SerializeField] private Vector2 areaMin = new Vector2(-50, -25);
    [SerializeField] private Vector2 areaMax = new Vector2(50, 25);

    private int quantidadeGerada = 0;
    private float temporizador = 0f;
    private Transform baseTransform;

    public void UsarArea(Rect area) => (areaMin, areaMax) = (area.min, area.max);

    private void Start()
    {
        GameObject baseObj = GameObject.FindWithTag("Castelo");
        if (baseObj != null)
            baseTransform = baseObj.transform;

        SpawnarMinerio();
    }

    private void Update()
    {
        if (quantidadeGerada >= quantidadeParaGerar)
            return;

        temporizador += Time.deltaTime;

        if (temporizador >= intervaloSpawn)
        {
            SpawnarMinerio();
            temporizador = 0f;
        }
    }

    /// <summary>Em volta da base, mas sempre dentro da area do mapa.</summary>
    public static Vector2 Sortear(Vector2 centro, float minimo, float maximo, Rect area)
    {
        for (int i = 0; i < 50; i++)
        {
            float angulo = Random.Range(0f, 2f * Mathf.PI);
            Vector2 p = centro + new Vector2(Mathf.Cos(angulo), Mathf.Sin(angulo)) * Random.Range(minimo, maximo);
            if (area.Contains(p)) return p;
        }
        return new Vector2(Random.Range(area.xMin, area.xMax), Random.Range(area.yMin, area.yMax));
    }

    private void SpawnarMinerio()
    {
        Vector2 posicaoAleatoria;

        if (baseTransform != null)
        {
            posicaoAleatoria = Sortear(baseTransform.position, distanciaMinimaBase, distanciaMaximaBase,
                Rect.MinMaxRect(areaMin.x, areaMin.y, areaMax.x, areaMax.y));
        }
        else
        {
            posicaoAleatoria = new Vector2(
                Random.Range(areaMin.x, areaMax.x),
                Random.Range(areaMin.y, areaMax.y)
            );
        }

        Instantiate(prefabMinerio, posicaoAleatoria, Quaternion.identity);
        quantidadeGerada++;
    }
}