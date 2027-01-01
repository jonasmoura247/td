using System.Linq;
using UnityEngine;

/// <summary>Canhão do chefe dos anões: fica na estrada e atira em quem chega perto. Quando só sobram canhões no mapa, desmonta, para a onda não ficar presa.</summary>
public class MobCanhaoAnao : MobParado
{
    private const float Alcance = 9f, RaioDaBala = 1.9f, Voo = 0.35f;

    protected override float Recarga => 3f;
    public override float AlcanceDeTiro => Alcance;

    protected override void Start()
    {
        Ser(160, 18, 0f);
        base.Start();
    }

    private static bool SoSobraramCanhoes()
    {
        WaveManager ondas = Ondas;
        return ondas != null && ondas.InimigosVivos.Count == ondas.InimigosRestantes
            && ondas.InimigosVivos.All(g => g == null || g.TryGetComponent(out MobCanhaoAnao _));
    }

    protected override void Update()
    {
        base.Update();
        if (estaVivo && Time.frameCount % 30 == 0 && SoSobraramCanhoes()) Abrir();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Alcance);
        if (alvo == null) return false;
        Golpear(alvo.transform, () => StartCoroutine(Jogar("balaca", alvo.transform, 0.5f, Voo, () =>
        {
            Vector3 onde = alvo.transform.position;
            EfeitoVisual.Tocar("fogo", onde, 16f, 24);
            TiroDeTorre.MarcarChao(onde, new Color(1f, 0.7f, 0.2f), 0.8f, 0.6f);
            foreach (UnidadeController u in Combinacoes.Vizinhos(onde, RaioDaBala, OutroLado)) Ferir(u);
        })));
        return true;
    }
}
