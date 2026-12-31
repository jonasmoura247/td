using UnityEngine;

/// <summary>Ninho da Rainha Vespa: solta uma vespa de cada vez e, vazio, se desfaz.</summary>
public class MobNinho : MobParado
{
    private const int Vespas = 3;

    private int _sairam;

    protected override float Recarga => 4f;

    protected override void Start()
    {
        Ser(90, 0, 0f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (Ondas == null) return false;
        NotificarAtaque();
        Chamar(transform.position, 0.6f);
        if (++_sairam >= Vespas) Abrir();
        return true;
    }
}
