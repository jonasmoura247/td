using UnityEngine;

/// <summary>Lança magia no inimigo mais próximo, sem sair do lugar.</summary>
public class GoblinFeiticeiro : GoblinController
{
    [Header("Configuração de Ataque")]
    [SerializeField] private float distanciaAtaque = 15f;
    [SerializeField] private GameObject magiaPrefab;

    private float _proximoAtaque;

    public override float AlcanceDeTiro => distanciaAtaque;

    public override void ExecutarAtaqueIA(UnidadeController alvo) => Atirar(magiaPrefab, alvo.transform, GetDanoAtaque());

    private void Update()
    {
        if (!estaVivo || IAManda) return;

        UnidadeController alvo = EncontrarInimigoMaisProximo(distanciaAtaque);
        if (alvo == null)
        {
            movimento?.ContinuarMovimento();
            return;
        }

        movimento?.PararMovimento();
        if (Time.time < _proximoAtaque) return;
        _proximoAtaque = Time.time + GetIntervaloAtaque();
        Atirar(magiaPrefab, alvo.transform, GetDanoAtaque());
    }
}
