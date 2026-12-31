using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Deixa poças de lava por onde passa, e às vezes onde o cuspe cai. Tropa que pisa pega fogo. Sem ela, a lava some.</summary>
public class MobSalamandraRainha : MobAtirador
{
    private const float Dura = 7f, EntrePocas = 3.4f, Raio = 1.7f;

    private readonly Queue<EfeitoVisual> _pocas = new();
    private Vector2 _ultima = Vector2.positiveInfinity;

    protected override float Recarga => 0.3f;

    protected override void Awake()
    {
        chance = 0.3f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(360, 20, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        while (_pocas.Count > 0 && _pocas.Peek() == null) _pocas.Dequeue(); // secou
        Vector2 aqui = transform.position;
        if (!(Vector2.Distance(aqui, _ultima) < EntrePocas))
        {
            _ultima = aqui;
            Derramar(aqui);
        }
        foreach (EfeitoVisual p in _pocas)
            foreach (UnidadeController u in Combinacoes.Vizinhos(p.transform.position, Raio, OutroLado)) Contaminar(u, 1f);
        return true;
    }

    private void Derramar(Vector2 onde) => _pocas.Enqueue(EfeitoVisual.Tocar("lava", onde, 6f, -1, Dura).Pintar(Color.white, 0.65f));

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Derramar(alvo.transform.position);
    }

    protected override void OnDestroy()
    {
        foreach (EfeitoVisual p in _pocas) if (p != null) Destroy(p.gameObject);
        base.OnDestroy();
    }
}
