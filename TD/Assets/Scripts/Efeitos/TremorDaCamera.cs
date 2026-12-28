using UnityEngine;

/// <summary>Balanço curto e leve da câmera nas explosões grandes.</summary>
public class TremorDaCamera : MonoBehaviour
{
    private const float Duracao = 0.28f, Pixel = 1f / 32f;

    private Vector3 _parada;
    private float _tempo;

    public static void Tremer()
    {
        Camera cam = Camera.main;
        if (cam == null) return;
        if (!cam.TryGetComponent(out TremorDaCamera t)) t = cam.gameObject.AddComponent<TremorDaCamera>();
        if (!t.enabled || t._tempo == 0f) t._parada = cam.transform.position;
        t._tempo = 0.0001f;
        t.enabled = true;
    }

    private void Update()
    {
        _tempo += Time.deltaTime;
        if (_tempo > Duracao)
        {
            transform.position = _parada;
            _tempo = 0f;
            enabled = false;
            return;
        }
        float forca = Pixel * Mathf.Ceil(3f * (1f - _tempo / Duracao));
        int passo = (int)(_tempo * 30f);
        transform.position = _parada + new Vector3(passo % 2 == 0 ? forca : -forca, passo / 2 % 2 == 0 ? forca : -forca);
    }
}
