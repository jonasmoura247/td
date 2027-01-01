using System.Collections;
using System.Linq;
using UnityEngine;

/// <summary>Chefe de raça. Atira para o alto e as flechas caem onde há mais tropas juntas. O chão avisa antes: dá tempo de sair.</summary>
public class MobChefeDosElfos : MobAtirador
{
    public const float Raio = 3.2f;
    private const float Visao = 12f, Aviso = 0.8f, EntreRajadas = 0.35f, ParteDoGolpe = 0.45f;
    private const float TamanhoDoAviso = Raio / 4.25f; // a luz do chão tem 4,25 de raio
    private const int Rajadas = 4, Flechas = 7;
    private static readonly Color Perigo = new(1f, 0.25f, 0.15f, 0.35f);

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(300, 18, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EmVolta(Visao).Where(u => !EstadoDaUnidade.Invisivel(u))
            .OrderByDescending(u => Combinacoes.Vizinhos(u.transform.position, Raio, OutroLado).Count).FirstOrDefault();
        if (alvo == null) return false;
        Golpear(alvo.transform, () =>
        {
            Combinacoes.Avisar(this, "Chuva de flechas!", Verde);
            StartCoroutine(Chover(alvo.transform.position));
        });
        return true;
    }

    private IEnumerator Chover(Vector2 meio)
    {
        EfeitoVisual.Tocar("luzfora", meio, 1f, -1, Aviso + Rajadas * EntreRajadas)?.Pintar(Perigo, TamanhoDoAviso);
        yield return new WaitForSeconds(Aviso);
        for (int r = 0; r < Rajadas; r++)
        {
            for (int i = 0; i < Flechas; i++)
            {
                float volta = Random.value * 2f * Mathf.PI, longe = Mathf.Sqrt(Random.value) * Raio;
                StartCoroutine(PoderDoJogador.CairFlecha(meio + new Vector2(Mathf.Cos(volta), Mathf.Sin(volta) / 2f) * longe, Random.value * EntreRajadas));
            }
            yield return new WaitForSeconds(EntreRajadas);
            foreach (UnidadeController u in Combinacoes.Vizinhos(meio, Raio, OutroLado)) Ferir(u, vezes: ParteDoGolpe);
        }
    }
}
