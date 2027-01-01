using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Quanto mais apanha, mais filhotes solta; ao cair, solta os últimos.</summary>
public class MobViuvaNegra : MobController
{
    private const int Limite = 6, NaMorte = 3;
    private const float VidaPorFilhote = 0.1f, Forca = 0.35f, Tamanho = 0.55f;

    private readonly List<UnidadeController> _filhotes = new();
    private int _apanhou;

    protected override void Start()
    {
        Ser(240, 16, 8f);
        base.Start();
    }

    protected override void AoPerderVida(int quantidade)
    {
        if (!estaVivo) return;
        _apanhou += quantidade;
        int cada = Mathf.Max(1, Mathf.RoundToInt(vidaMaxima * VidaPorFilhote));
        Soltar(_apanhou / cada);
        _apanhou %= cada;
    }

    protected override void Morrer()
    {
        if (!estaVivo) return;
        Soltar(NaMorte);
        base.Morrer();
    }

    private void Soltar(int quantos)
    {
        WaveManager ondas = Ondas;
        if (ondas == null) return;
        _filhotes.RemoveAll(f => f == null || !f.EstaVivo);
        quantos = Mathf.Min(quantos, Limite - _filhotes.Count);
        for (int i = 0; i < quantos; i++) _filhotes.Add(ondas.Reforcar(this, transform.position + (Vector3)Random.insideUnitCircle * 1.3f, Forca, Tamanho, servo));
        if (quantos > 0) Combinacoes.Avisar(this, quantos > 1 ? "Filhotes!" : "Filhote!", Cinza);
    }
}
