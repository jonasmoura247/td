using System.Collections.Generic;
using UnityEngine;

/// <summary>Chefe. Cria duas cópias falsas e se mistura com elas. A falsa quase não fere e some no primeiro golpe.</summary>
public class MobDiabreteMor : MobController
{
    private const int Copias = 2;

    private readonly List<UnidadeController> _falsas = new();

    public bool Falsa { get; private set; }

    protected override float Recarga => Falsa ? 0f : 9f;

    protected override void Start()
    {
        Ser(200, 14, 9f);
        if (Falsa) (vidaMaxima, danoBase, ForcaDaOnda) = (1, 1, 1f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        _falsas.RemoveAll(f => f == null || !f.EstaVivo);
        if (_falsas.Count > 0 || Ondas == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            for (int i = 0; i < Copias; i++)
            {
                var falsa = (MobDiabreteMor)Chamar(transform.position + Vector3.right * (i * 3.2f - 1.6f), 1f);
                falsa.Falsa = true;
                _falsas.Add(falsa);
                EfeitoVisual.Tocar("poeira", falsa.transform.position, 14f, 2)?.Pintar(Roxo);
            }
            Combinacoes.Avisar(this, "Qual deles?", Roxo);
            int lugar = Random.Range(0, Copias + 1);
            if (lugar < Copias) movimento.TrocarCom(_falsas[lugar].GetComponent<MovimentoUnidade>());
        });
        return true;
    }

    protected override void Morrer()
    {
        if (!Falsa) { base.Morrer(); return; }
        if (!estaVivo) return;
        estaVivo = false; // era fumaça: não deixa corpo nem conta no bestiário
        EfeitoVisual.Tocar("poeira", transform.position, 14f, 2)?.Pintar(Roxo);
        Combinacoes.Avisar(this, "Era falsa!", Roxo);
        Destroy(gameObject);
    }
}
