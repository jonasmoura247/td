using System.Collections;
using UnityEngine;

/// <summary>Chefe. Mergulha na estrada, passa por baixo da defesa e sai mais à frente, ferindo quem está em volta. Embaixo da terra nada o acerta.</summary>
public class MobVermeColossal : MobController
{
    private const float Avanco = 7f, Sobra = 12f, Mergulho = 0.4f, Embaixo = 1f, Raio = 3f;
    private const int Montes = 5;

    public bool Enterrado { get; private set; }

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(640, 32, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Avanco).Count == 0 || !movimento.Adiante(Avanco, Sobra, out _, out _)) return false; // sem defesa na frente, não precisa
        StartCoroutine(Mergulhar());
        return true;
    }

    private IEnumerator Mergulhar()
    {
        TryGetComponent(out SistemaIAUnidade ia);
        bool pensava = ia != null && ia.enabled;
        if (pensava) { ia.LimparAlvo(); ia.enabled = false; }
        movimento.PararMovimento();
        NotificarAtaque();
        Combinacoes.Avisar(this, "Mergulhou!", Dourado);
        yield return new WaitForSeconds(Mergulho);
        if (!estaVivo) yield break;

        var corpo = GetComponent<SpriteRenderer>();
        movimento.Adiante(Avanco, 0f, out Vector3 saida, out int ponto);
        Vector3 entrada = transform.position;
        (Enterrado, rb.simulated, corpo.enabled) = (true, false, false);
        for (int i = 0; i < Montes; i++)
        {
            EfeitoVisual.Tocar("poeira", Vector3.Lerp(entrada, saida, (i + 1f) / Montes), 12f, 2)?.Pintar(Dourado, 1.3f);
            yield return new WaitForSeconds(Embaixo / Montes);
        }
        if (!estaVivo) yield break;

        (Enterrado, rb.simulated, corpo.enabled) = (false, true, true);
        movimento.Surgir(saida, ponto);
        if (ia != null) ia.enabled = pensava;
        NotificarAtaque();
        TremorDaCamera.Tremer();
        EfeitoVisual.Tocar("racha", saida, 10f, -1);
        EfeitoVisual.Tocar("poeira", saida, 12f, 2)?.Pintar(Dourado, 2f);
        foreach (UnidadeController u in EmVolta(Raio)) Ferir(u, vezes: 1.5f);
    }

    public override bool Defender() => Enterrado || base.Defender();
}
