using UnityEngine;

/// <summary>Chefe. Perto dela nenhuma tropa se cura, de jeito nenhum. Ataca de longe.</summary>
public class MobMumiaSacerdotisa : MobAtirador
{
    public const float Raio = 8f;
    private const float EntreAvisos = 4f;

    private float _proximoAviso;

    protected override float Recarga => 0.4f;

    protected override void Start()
    {
        Ser(300, 20, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        bool alguem = false;
        foreach (UnidadeController u in EmVolta(Raio))
        {
            EstadoDaUnidade.De(u).ProibirCura(0.7f);
            alguem = true;
        }
        if (!alguem || Time.time < _proximoAviso) return alguem;
        _proximoAviso = Time.time + EntreAvisos;
        Onda(Roxo, "Sem cura!", 2.4f);
        return true;
    }
}
