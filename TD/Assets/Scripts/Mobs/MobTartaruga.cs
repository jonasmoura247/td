using UnityEngine;

/// <summary>Se esconde no casco por um tempo: nenhum golpe entra.</summary>
public class MobTartaruga : MobAtirador
{
    private float _cascoAte;

    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(300, 18, 3.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (GetVidaAtual() >= vidaMaxima) return false; // só depois de apanhar
        _cascoAte = Time.time + 2.5f;
        StartCoroutine(Arrancar(0.4f, 2.5f));
        Combinacoes.Avisar(this, "No casco!", Fogo);
        return true;
    }

    public override bool Defender()
    {
        if (Time.time >= _cascoAte) return base.Defender();
        EfeitoVisual.Tocar("escudo", transform.position, 12f, 40);
        return true;
    }
}
