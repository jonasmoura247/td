using UnityEngine;

/// <summary>Chefe. A casca segura todo golpe e tiro que vem da frente e dos lados: só se fere por trás. Veneno e fogo que já estão no corpo passam.</summary>
public class MobEscaravelhoDourado : MobController
{
    private const float Costas = -0.2f;

    private AnimadorCriatura _animador;

    protected override void Start()
    {
        Ser(220, 18, 6f);
        _animador = GetComponent<AnimadorCriatura>();
        base.Start();
    }

    public override bool Aparar(Vector2 de)
    {
        if (_animador == null || _animador.NaFrente(de) < Costas) return false;
        EfeitoVisual.Tocar("escudo", transform.position, 12f, 40)?.Pintar(Dourado);
        Combinacoes.Avisar(this, "Só por trás!", Dourado);
        return true;
    }
}
