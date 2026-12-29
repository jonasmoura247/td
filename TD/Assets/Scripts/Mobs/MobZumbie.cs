using UnityEngine;

/// <summary>Recupera vida, e a tropa que ele mata vira zumbi.</summary>
public class MobZumbie : MobController
{
    protected override void Start()
    {
        vidaMaxima = 150;
        danoBase   = 12;
        movimento.velocidade = 4f;

        var regen = gameObject.AddComponent<RegeneracaoVida>();
        regen.vidaPorSegundo = 5f;

        base.Start();
    }

    protected override void AoMatar(UnidadeController alvo)
    {
        WaveManager ondas = FindFirstObjectByType<WaveManager>();
        if (ondas == null || Prefab == null) return;
        EfeitoVisual.Tocar("poeira", alvo.transform.position, 10f, 4)?.Pintar(new Color32(140, 200, 90, 255));
        Combinacoes.Avisar(ondas.Reforcar(this, alvo.transform.position, 1f, 1f), "Virou zumbi!", new Color32(160, 220, 100, 255));
    }
}
