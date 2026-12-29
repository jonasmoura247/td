using UnityEngine;

/// <summary>Encanta uma torre, que para de atirar, e joga magia de longe.</summary>
public class MobFada : MobController
{
    private const float Alcance = 9f, Duracao = 2f;

    [SerializeField] private GameObject magiaPrefab;

    protected override float Recarga => 6f;

    protected override void Start()
    {
        vidaMaxima = 55;
        danoBase   = 7;
        movimento.velocidade = 9f;
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController torre = TorreParaEnfeiticar(Alcance);
        if (torre == null) return false;
        StartCoroutine(Jogar("brilho", torre.transform, 4f, 0.5f, () =>
        {
            if (torre.Enfeiticar(0f, Duracao, "encanto")) TextoDanoFlutuante.Criar(torre.transform.position + Vector3.up * 6f, "Encantada!", new Color32(255, 150, 226, 255), 40, 1.4f);
        }));
        return true;
    }

    public override void ExecutarAtaqueIA(UnidadeController alvo)
    {
        if (alvo != null && alvo.EstaVivo) Atirar(magiaPrefab, alvo.transform, GetDanoAtaque());
    }
}
