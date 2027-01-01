using System.Linq;
using UnityEngine;

/// <summary>Chefe. A ferroada tem chance de envenenar, e o veneno passa de uma tropa para a outra enquanto ele viver. Tropas espalhadas não pegam.</summary>
public class MobEscorpiaoImperador : MobController
{
    private const float Raio = 16f, Contagio = 2.8f;

    protected override float Recarga => 1.2f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(320, 22, 6.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        bool passou = false;
        foreach (ControladorEfeitosStatusUnidade doente in EmVolta(Raio).Select(ControladorEfeitosStatusUnidade.De).Where(c => c.Tem(TipoEfeitoStatusDot.Veneno)).ToArray())
        {
            if (doente.Espalhar(TipoEfeitoStatusDot.Veneno, Contagio) == 0) continue;
            passou = true;
            EfeitoVisual.Tocar("gas", doente.transform.position, 15f, 8);
            Combinacoes.Avisar(doente.GetComponent<UnidadeController>(), "Contagiou!", Verde);
        }
        return passou;
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (Sorte()) Contaminar(alvo, 1f);
    }
}
