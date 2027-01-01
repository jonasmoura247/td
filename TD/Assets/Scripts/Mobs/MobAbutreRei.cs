using UnityEngine;

/// <summary>Chefe. Anda no chão; com pouca vida levanta voo, fica mais rápido e quem luta de perto só o alcança quando ele desce para bicar.</summary>
public class MobAbutreRei : MobController
{
    private const float PoucaVida = 0.45f, Altura = 2f, Subida = 0.6f, Pressa = 1.25f, Mergulho = 0.7f;

    private CorpoDiferente _corpo;
    private float _subiuEm, _desceuEm = -Mergulho;

    protected override void Start()
    {
        Ser(260, 18, 7f);
        OnAtaqueExecutado += () => _desceuEm = Time.time;
        base.Start();
    }

    protected override void Update()
    {
        base.Update();
        if (!estaVivo) return;
        if (!Voa)
        {
            if (vidaAtual > vidaMaxima * PoucaVida) return;
            movimento.Voar();
            EstadoDaUnidade.De(this).Passo = Pressa;
            (_corpo, _subiuEm) = (CorpoDiferente.De(this), Time.time);
            EfeitoVisual.Tocar("luzdentro", transform.position, 1f, -1, float.MaxValue, 0f, transform)?.Pintar(new Color(0f, 0f, 0f, 0.4f), 0.6f); // a sombra fica no chão
            Onda(Dourado, "Levantou voo!", 1.4f);
        }
        float altura = Altura * Mathf.SmoothStep(0f, 1f, (Time.time - _subiuEm) / Subida) + 0.15f * Mathf.Sin(Time.time * 5f);
        float m = Mathf.Clamp01((Time.time - _desceuEm) / Mergulho);
        _corpo?.Erguer(Mathf.Max(0f, altura * (1f - 0.8f * Mathf.Sin(m * Mathf.PI))));
    }
}
