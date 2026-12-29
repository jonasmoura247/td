using UnityEngine;

/// <summary>Chefe. Ataca de longe, levanta múmias da areia e amaldiçoa uma torre.</summary>
public class MobFarao : MobAtirador
{
    [SerializeField] private GameObject servo;

    protected override float Recarga => 10f;

    protected override void Start()
    {
        Ser(800, 32, 3.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        WaveManager ondas = Ondas;
        TorreController torre = TorreParaEnfeiticar(11f);
        if (torre != null) torre.Enfeiticar(0.5f, 4f, "grito");
        if (ondas == null || servo == null) return torre != null;
        foreach (float lado in new[] { -1.4f, 1.4f }) ondas.Reforcar(this, transform.position + Vector3.right * lado, 0.7f, 1f, servo);
        Onda(Dourado, "Levantem!", 1.6f);
        return true;
    }
}
