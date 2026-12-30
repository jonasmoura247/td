using UnityEngine;

/// <summary>
/// Mapa próprio de uma fase, guardado em Resources/Mapas com o id da fase no nome. Entra no lugar do mapa que está na cena Mapa_1;
/// fase sem mapa próprio usa o da cena.
/// </summary>
public class MapaDaFase : MonoBehaviour
{
    /// <summary>Objetos da cena que o mapa próprio substitui.</summary>
    public static readonly string[] DaCena = { "SpriteChao", "Enfeites", "Rio", "SemConstrucao" };

    public Vector2 tamanho, castelo;
    [Tooltip("Na frente do castelo, sempre livre para construir")]
    public Rect areaDoOuro;
    [Tooltip("Uma estrada por filho; o nome diz o lado: Rota_Esquerda, Rota_Cima...")]
    public Transform rotas;
    public Sprite[] castelos, sombras;
    public VisualCastelo.Chama[] chamas;

    /// <summary>Coloca o mapa da fase na cena e devolve as estradas dele; null se a fase não tem mapa próprio.</summary>
    public static Transform Colocar(string faseId)
    {
        var prefab = string.IsNullOrEmpty(faseId) ? null : Resources.Load<MapaDaFase>("Mapas/" + faseId);
        if (prefab == null) return null;

        foreach (string nome in DaCena)
        {
            GameObject antigo = GameObject.Find(nome);
            if (antigo != null) antigo.SetActive(false);
        }
        // Bonecos de teste estacionados na cena, fora do mapa antigo: no mapa grande eles apareceriam.
        foreach (UnidadeController u in FindObjectsByType<UnidadeController>(FindObjectsSortMode.None)) u.gameObject.SetActive(false);

        MapaDaFase mapa = Instantiate(prefab);
        var visual = FindFirstObjectByType<VisualCastelo>();
        if (visual != null)
        {
            visual.transform.position = mapa.castelo;
            visual.Vestir(mapa.castelos, mapa.sombras, mapa.chamas);
        }
        var ouro = FindFirstObjectByType<SpawnOuro>();
        if (ouro != null) ouro.UsarMapa(mapa.tamanho, mapa.areaDoOuro);
        var camera = FindFirstObjectByType<CameraResponsiva>();
        if (camera != null) camera.DefinirDimensoesMapa(mapa.tamanho.x, mapa.tamanho.y);
        Physics2D.SyncTransforms();
        return mapa.rotas;
    }
}
