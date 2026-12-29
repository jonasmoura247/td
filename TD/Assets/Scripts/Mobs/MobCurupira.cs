using UnityEngine;

/// <summary>Tem chance de confundir uma tropa, que bate em quem está do lado dela.</summary>
public class MobCurupira : MobController
{
    protected override float Recarga => 5f;

    protected override void Awake()
    {
        chance = 0.6f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(115, 13, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(6f);
        if (alvo == null) return false;
        if (!Sorte()) return true;
        if (!EstadoDaUnidade.De(alvo).Atordoar(2f)) return false;
        UnidadeController amigo = Combinacoes.Vizinhos(alvo.transform.position, 3f, OutroLado).Find(u => u != alvo);
        if (amigo != null) ServicoAplicacaoDano.Aplicar(amigo, amigo.transform.position, alvo.GetDanoAtaque(), PedidoDanoFlutuante.Criar(alvo.GetDanoAtaque(), TipoDanoCombate.Fisico), false);
        Combinacoes.Avisar(alvo, "Confusa!", Verde);
        return true;
    }
}
