using UnityEngine;

/// <summary>Chefe. Liga a vida dele à de uma tropa: metade do que ele leva vai para ela, até o fio acabar ou ela cair.</summary>
public class MobCorpoSecoAnciao : MobController
{
    private const float Raio = 7f, Dura = 6f, Longe = 12f, EntreFios = 0.25f;
    private static readonly Color Sangue = new Color32(255, 70, 70, 255);

    private float _ligadaAte, _proximoFio;
    private UnidadeController _ligada;

    public UnidadeController Ligada => _ligada != null && _ligada.EstaVivo && Time.time < _ligadaAte && Vector2.Distance(_ligada.transform.position, transform.position) < Longe ? _ligada : null;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(420, 24, 5.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = TropaPerto(Raio);
        if (alvo == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            if (alvo == null || !alvo.EstaVivo) return;
            (_ligada, _ligadaAte) = (alvo, Time.time + Dura);
            Combinacoes.Avisar(alvo, "Vidas ligadas!", Sangue);
        });
        return true;
    }

    protected override void Update()
    {
        base.Update();
        if (!estaVivo || Ligada == null || Time.time < _proximoFio) return;
        _proximoFio = Time.time + EntreFios;
        Combinacoes.Ligar(transform.position, _ligada.transform.position, Sangue);
    }

    protected override void AoPerderVida(int quantidade)
    {
        int parte = quantidade / 2;
        if (!estaVivo || parte <= 0 || Ligada == null) return;
        CurarVida(parte);
        ServicoAplicacaoDano.Aplicar(_ligada, _ligada.transform.position, parte, PedidoDanoFlutuante.Criar(parte, TipoDanoCombate.Magico), false, golpe: false);
    }
}
