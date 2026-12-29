using UnityEngine;

/// <summary>Se cura o tempo todo e tem chance de dar duas garradas seguidas.</summary>
public class MobLobisomem : MobController
{
    private bool _segunda;

    protected override void Awake()
    {
        chance = 0.35f;
        base.Awake();
    }

    protected override void Start()
    {
        Ser(240, 19, 9f);
        gameObject.AddComponent<RegeneracaoVida>().vidaPorSegundo = 6f;
        base.Start();
    }

    protected override void AoAcertar(UnidadeController alvo)
    {
        if (_segunda || !Sorte()) return;
        _segunda = true; // a segunda garrada não puxa uma terceira
        Ferir(alvo);
        _segunda = false;
        Combinacoes.Avisar(this, "Garra dupla!", Dourado);
    }
}
