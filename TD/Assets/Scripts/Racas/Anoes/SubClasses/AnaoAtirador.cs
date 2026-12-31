using UnityEngine;

/// <summary>Atira no inimigo mais próximo, sem sair do lugar. O projétil diz se o dano é físico ou mágico.</summary>
public abstract class AnaoAtirador : AnoesController
{
    [Header("Configuração de Ataque")]
    [SerializeField] private float distanciaAtaque = 12f;
    [SerializeField] private GameObject tiroPrefab;

    private float _proximoAtaque;

    public override float AlcanceDeTiro => distanciaAtaque * HabilidadeDoJogador.AlcanceDoAnao(this);

    public override void ExecutarAtaqueIA(UnidadeController alvo) => Atirar(tiroPrefab, alvo.transform, GetDanoAtaque());

    private void Update()
    {
        if (!estaVivo || IAManda) return;

        UnidadeController alvo = EncontrarInimigoMaisProximo(AlcanceDeTiro);
        if (alvo == null)
        {
            movimento?.ContinuarMovimento();
            return;
        }

        movimento?.PararMovimento();
        if (Time.time < _proximoAtaque) return;
        _proximoAtaque = Time.time + GetIntervaloAtaque();
        Atirar(tiroPrefab, alvo.transform, GetDanoAtaque());
    }
}
