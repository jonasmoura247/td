using UnityEngine;

/// <summary>Chefe. Joga magia de longe e tem chance de trazer de volta cada inimigo que morre perto dele.</summary>
public class MobLich : MobAtirador
{
    protected override void Awake()
    {
        chance = 0.4f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(800, 34, 3.5f);
        base.Start();
    }

    private void OnEnable() => OnUnidadeMorreu += Levantar;
    private void OnDisable() => OnUnidadeMorreu -= Levantar;

    private void Levantar(UnidadeController morto)
    {
        // Quem já voltou uma vez não volta de novo: senão a onda não acabava.
        if (!estaVivo || morto == this || morto.faccao != faccao || morto.Reforco || morto.Prefab == null) return;
        if (Vector2.Distance(morto.transform.position, transform.position) > 12f || !Sorte()) return;
        WaveManager ondas = Ondas;
        if (ondas == null) return;
        UnidadeController novo = ondas.Reforcar(this, morto.transform.position, 0.5f, 1f, morto.Prefab);
        EfeitoVisual.Tocar("onda", novo.transform.position, 14f, -1)?.Pintar(Gelo);
        Combinacoes.Avisar(novo, "Voltou!", Gelo);
    }
}
