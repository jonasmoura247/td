using System.Collections;
using System.Linq;
using UnityEngine;

/// <summary>Chefe. Sopra a nuvem do sono: até quatro tropas dormem de uma vez. Quem leva um golpe acorda.</summary>
public class MobCucaRainha : MobAtirador
{
    private const int Maximo = 4;
    private const float Raio = 8f, Duracao = 5f;

    protected override float Recarga => 10f;

    protected override void Start()
    {
        Ser(520, 28, 5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (TropaPerto(Raio) == null) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Roxo, "Durmam!", 2f);
            foreach (UnidadeController u in EmVolta(Raio).Where(u => EstadoDaUnidade.De(u).Atordoar(Duracao, "sono")).Take(Maximo)) StartCoroutine(Ninar(u));
        });
        return true;
    }

    private static IEnumerator Ninar(UnidadeController u)
    {
        EfeitoVisual.Tocar("poeira", u.transform.position, 12f, 2)?.Pintar(Roxo);
        int vida = u.GetVidaAtual();
        for (EstadoDaUnidade e = EstadoDaUnidade.De(u); u != null && e.Presa; vida = u.GetVidaAtual())
        {
            yield return null;
            if (u == null || u.GetVidaAtual() >= vida) continue;
            e.Soltar();
            Combinacoes.Avisar(u, "Acordou!", Cinza);
            yield break;
        }
    }
}
