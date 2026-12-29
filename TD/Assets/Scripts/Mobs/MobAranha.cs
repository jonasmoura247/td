using UnityEngine;

/// <summary>Joga teia: a tropa e quem está colado nela ficam na metade do ritmo.</summary>
public class MobAranha : MobController
{
    private const float Alcance = 7f, RaioDaTeia = 2f, Ritmo = 0.5f, Duracao = 3f;

    protected override float Recarga => 5f;

    protected override void Start()
    {
        vidaMaxima = 45;
        danoBase   = 8;
        movimento.velocidade = 13f;
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(Alcance);
        if (alvo == null) return false;
        StartCoroutine(Jogar("novelo", alvo.transform, 1f, 0.35f, () =>
        {
            foreach (UnidadeController u in Combinacoes.Vizinhos(alvo.transform.position, RaioDaTeia, OutroLado)) EstadoDaUnidade.De(u).Desacelerar(Ritmo, Duracao);
            Combinacoes.Avisar(alvo, "Preso na teia!", new Color32(214, 220, 238, 255));
        }));
        return true;
    }
}
