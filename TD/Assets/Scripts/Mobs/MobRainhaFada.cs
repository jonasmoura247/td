using System.Linq;
using UnityEngine;

/// <summary>Chefe. Voa por cima da estrada, joga magia e encanta até três torres de uma vez: param de atirar.</summary>
public class MobRainhaFada : MobAtirador
{
    private const int Torres = 3;
    private const float Alcance = 11f, Duracao = 3f;
    private static readonly Color Rosa = new Color32(255, 150, 226, 255);

    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(260, 18, 6.5f);
        movimento.Voar();
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController[] torres = TorresParaEnfeiticar(Alcance).Take(Torres).ToArray();
        if (torres.Length == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Rosa, "Encanto!", 1.6f);
            foreach (TorreController t in torres)
                if (t != null) StartCoroutine(Jogar("brilho", t.transform, 4f, 0.5f, () => { if (t.Enfeiticar(0f, Duracao, "encanto")) TextoDanoFlutuante.Criar(t.transform.position + Vector3.up * 6f, "Encantada!", Rosa, 40, 1.4f); }));
        });
        return true;
    }
}
