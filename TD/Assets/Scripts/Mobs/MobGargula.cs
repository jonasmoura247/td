using UnityEngine;

/// <summary>Voa e vira pedra por um tempo: nenhum golpe entra e ela se cura.</summary>
public class MobGargula : MobController
{
    private float _pedraAte;

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(180, 17, 8f, vaiReto: true);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (GetVidaAtual() >= vidaMaxima) return false;
        _pedraAte = Time.time + 2f;
        StartCoroutine(Arrancar(0.1f, 2f));
        CurarVida(vidaMaxima / 6);
        Combinacoes.Avisar(this, "Virou pedra!", Cinza);
        return true;
    }

    public override bool Defender()
    {
        if (Time.time >= _pedraAte) return base.Defender();
        EfeitoVisual.Tocar("escudo", transform.position, 12f, 40);
        return true;
    }
}
