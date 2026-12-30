using System.Collections.Generic;
using UnityEngine;

/// <summary>Baforada: nuvens e lascas de gelo saem da boca, abrem em leque e chegam no alvo. O golpe vale quando a primeira chega.</summary>
public class Sopro : MonoBehaviour
{
    public const float Duracao = 0.32f, Voo = 0.35f;
    private const float Intervalo = 0.009f, Abertura = 1.5f, Quadros = 10f;
    private const int NaFrente = 60;

    private class Nuvem { public EfeitoVisual efeito; public Vector3 de, desvio; public float nasceu; }

    private readonly List<Nuvem> _nuvens = new();
    private UnidadeController _dono;
    private System.Func<Vector3> _boca;
    private System.Action _chegou;
    private Transform _alvo;
    private Vector3 _fim;
    private float _tempo, _proxima;

    public static Sopro Soltar(UnidadeController dono, System.Func<Vector3> boca, Transform alvo, System.Action chegou)
    {
        var s = new GameObject("Sopro").AddComponent<Sopro>();
        (s._dono, s._boca, s._alvo, s._chegou) = (dono, boca, alvo, chegou);
        s._fim = alvo.position;
        return s;
    }

    private void Update()
    {
        _tempo += Time.deltaTime;
        bool vivo = _dono != null && _dono.EstaVivo;
        if (_alvo != null) _fim = _alvo.position + Vector3.up * TiroDeTorre.AlturaDoPeito;
        for (; vivo && _proxima <= _tempo && _proxima < Duracao; _proxima += Intervalo) Soltar(_nuvens.Count % 3 == 2);
        if (_tempo >= Voo && _chegou != null)
        {
            if (vivo && _alvo != null) _chegou();
            _chegou = null;
        }
        foreach (Nuvem n in _nuvens)
        {
            float t = (_tempo - n.nasceu) / Voo;
            if (n.efeito != null) n.efeito.transform.position = Vector3.LerpUnclamped(n.de, _fim, t) + n.desvio * t;
        }
        if (_tempo > Duracao + Voo) Destroy(gameObject);
    }

    private void Soltar(bool lasca)
    {
        Vector3 de = _boca(), rumo = _fim - de;
        EfeitoVisual e = EfeitoVisual.Tocar(lasca ? "lascagelo" : "sopro", de, Quadros / Voo, NaFrente, Voo);
        if (e == null) return;
        if (lasca) e.transform.rotation = Quaternion.Euler(0f, 0f, Mathf.Atan2(rumo.y, rumo.x) * Mathf.Rad2Deg);
        _nuvens.Add(new Nuvem { efeito = e, de = de, desvio = Random.insideUnitCircle * Abertura, nasceu = _tempo });
    }
}
