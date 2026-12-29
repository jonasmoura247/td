using UnityEngine;

/// <summary>Voa até perto do castelo, arremessa a lança de longe e grita com uma torre, que atira na metade do ritmo.</summary>
public class MobHarpia : MobAtirador
{
    private const float AlcanceDoGrito = 9f, RitmoDaTorre = 0.5f, DuracaoDoGrito = 4f;

    protected override float Recarga => 9f;
    protected override float Escala => 0.6f; // do tamanho da que ela segura
    protected override float AlturaDaMao => 2f;

    protected override void Start()
    {
        Ser(90, 12, 10f, vaiReto: true);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        TorreController torre = TorreParaEnfeiticar(AlcanceDoGrito);
        if (torre == null || !torre.Enfeiticar(RitmoDaTorre, DuracaoDoGrito, "grito")) return false;
        EfeitoVisual.Tocar("onda", transform.position + Vector3.up * AlturaDaMao, 14f, 40)?.Pintar(Dourado);
        Combinacoes.Avisar(this, "Grito!", Dourado);
        return true;
    }
}
