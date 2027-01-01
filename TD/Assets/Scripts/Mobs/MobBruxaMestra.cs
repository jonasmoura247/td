using UnityEngine;

/// <summary>Chefe. Voa no caldeirão por cima da estrada, joga poções e transforma uma tropa em sapo por um tempo.</summary>
public class MobBruxaMestra : MobAtirador
{
    private const float Raio = 8f, Duracao = 4f, TamanhoDoSapo = 0.6f;

    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(360, 24, 6f);
        movimento.Voar();
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = TropaPerto(Raio);
        if (alvo == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            if (alvo == null || !EstadoDaUnidade.De(alvo).Atordoar(Duracao, "sapo")) return; // sem marca: o corpo todo já mostra
            if (alvo.TryGetComponent(out AnimadorCriatura a) && servo != null) a.Disfarcar(servo.GetComponent<AnimadorCriatura>().Dados, TamanhoDoSapo, Duracao);
            EfeitoVisual.Tocar("poeira", alvo.transform.position, 12f, 2)?.Pintar(Verde, 1.3f);
            Combinacoes.Avisar(alvo, "Virou sapo!", Verde);
        });
        return true;
    }
}
