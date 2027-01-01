using UnityEngine;

/// <summary>A nuvem do zumbi gigante. Não fere: enfraquece quem está dentro. Fica mesmo se ele cair.</summary>
public class NuvemPodre : MonoBehaviour
{
    public const float Raio = 3.2f, Dura = 6f, Sobra = 0.5f;
    private const float EntreSopros = 0.3f;
    private static readonly Color Podre = new Color32(176, 190, 60, 255);

    private Faccao _lado;
    private float _proximo;

    public static NuvemPodre Criar(Vector3 onde, Faccao lado)
    {
        var n = new GameObject("NuvemPodre").AddComponent<NuvemPodre>();
        n.transform.position = onde;
        n._lado = lado;
        for (int i = 0; i < 6; i++)
        {
            float g = i * Mathf.PI / 3f;
            if (EfeitoVisual.Tocar("gas", onde, 10f, 1, Dura, i * 0.4f, n.transform) is EfeitoVisual e)
                e.Desvio = new Vector3(Mathf.Cos(g) * Raio * 0.6f, Mathf.Sin(g) * Raio * 0.35f);
        }
        Destroy(n.gameObject, Dura);
        return n;
    }

    private void Update()
    {
        if (Time.time < _proximo) return;
        _proximo = Time.time + EntreSopros;
        foreach (UnidadeController u in Combinacoes.Vizinhos(transform.position, Raio, _lado))
            if (EstadoDaUnidade.De(u).Enfraquecer(Sobra, EntreSopros * 2f)) Combinacoes.Avisar(u, "Fraco!", Podre);
    }
}
