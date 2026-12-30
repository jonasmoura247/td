using UnityEngine;

/// <summary>Chefe. Devolve parte de cada golpe para a tropa mais perto. Quem não quer apanhar ataca de longe.</summary>
public class MobGeneralCongelado : MobController
{
    private const float Parte = 0.3f, Raio = 3.5f;

    protected override void Start()
    {
        Ser(640, 28, 4.5f);
        base.Start();
    }

    protected override void AoPerderVida(int quantidade)
    {
        UnidadeController perto = EncontrarInimigoMaisProximo(Raio);
        if (perto == null) return;
        int volta = Mathf.Max(1, Mathf.RoundToInt(quantidade * Parte));
        EfeitoVisual.Tocar("golpe", perto.transform.position, 18f, 9)?.Pintar(Gelo);
        ServicoAplicacaoDano.Aplicar(perto, perto.transform.position, volta, PedidoDanoFlutuante.Criar(volta, TipoDanoCombate.Magico), false, golpe: false);
        Combinacoes.Avisar(this, "Devolveu!", Gelo);
    }
}
