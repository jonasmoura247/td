using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Deixa um rastro de gelo: os outros inimigos deslizam nele e correm mais.</summary>
public class MobSerpenteAncia : MobController
{
    private const float Dura = 7f, EntreMarcas = 1.4f, Raio = 1.7f, Pressa = 1.45f;

    private readonly Queue<(Vector2 onde, float ate)> _rastro = new();
    private Vector2 _ultima = Vector2.positiveInfinity;

    protected override float Recarga => 0.3f;

    protected override void Start()
    {
        Ser(340, 20, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        while (_rastro.Count > 0 && Time.time > _rastro.Peek().ate) _rastro.Dequeue();
        Vector2 aqui = transform.position;
        if (!(Vector2.Distance(aqui, _ultima) < EntreMarcas))
        {
            _ultima = aqui;
            _rastro.Enqueue((aqui, Time.time + Dura));
            EfeitoVisual.Tocar("marcafica", aqui, 1f, -1, Dura)?.Pintar(Gelo, 1.4f);
        }
        foreach ((Vector2 onde, float _) in _rastro)
            foreach (UnidadeController u in Combinacoes.Vizinhos(onde, Raio, faccao))
                if (u != this) EstadoDaUnidade.De(u).Acelerar(Pressa, 0.6f);
        return true;
    }
}
