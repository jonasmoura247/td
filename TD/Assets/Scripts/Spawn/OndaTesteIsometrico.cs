using System.Collections;
using UnityEngine;

/// <summary>Só para a cena de teste: solta criaturas nas rotas e fere a mais próxima do castelo, para ver a queda.</summary>
public class OndaTesteIsometrico : MonoBehaviour
{
    [SerializeField] private GameObject[] prefabs;
    [SerializeField] private Transform rotas;
    [SerializeField] private Transform castelo;
    [SerializeField] private float intervalo = 1.1f;
    [SerializeField] private int maximo = 24;
    [Tooltip("0 = usa a velocidade da própria criatura.")]
    [SerializeField] private float velocidade = 2.14f;
    [SerializeField] private int danoDeTeste = 50;
    [SerializeField] private float alcanceDoDano = 9f;

    private IEnumerator Start()
    {
        StartCoroutine(FerirMaisProxima());
        for (int i = 0; ; i++)
        {
            if (transform.childCount < maximo)
                StartCoroutine(Soltar(prefabs[i % prefabs.Length], rotas.GetChild(i % rotas.childCount)));
            yield return new WaitForSeconds(intervalo);
        }
    }

    private IEnumerator Soltar(GameObject prefab, Transform rota)
    {
        var unidade = Instantiate(prefab, rota.GetChild(0).position, Quaternion.identity, transform)
            .GetComponent<UnidadeController>();
        unidade.DefinirFaccaoParaSpawn(Faccao.Inimigo);
        var movimento = unidade.GetComponent<MovimentoUnidade>();
        movimento.DefinirRota(rota);

        yield return null; // o Start da criatura define a velocidade dela
        if (velocidade > 0f && movimento != null) movimento.velocidade = velocidade;
    }

    private IEnumerator FerirMaisProxima()
    {
        while (true)
        {
            yield return new WaitForSeconds(0.8f);
            UnidadeController alvo = null;
            float menor = alcanceDoDano;
            foreach (UnidadeController u in GetComponentsInChildren<UnidadeController>())
            {
                float d = Vector2.Distance(u.transform.position, castelo.position);
                if (u.EstaVivo && d < menor) { menor = d; alvo = u; }
            }
            if (alvo != null) alvo.ReceberDanoSemProcs(danoDeTeste);
        }
    }
}
