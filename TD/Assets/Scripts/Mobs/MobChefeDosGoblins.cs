using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Chefe de raça. Toca a corneta: os goblins em volta batem mais forte e mais rápido por um tempo, e cada um ganha mais vida (uma vez só).</summary>
public class MobChefeDosGoblins : MobController
{
    private const float Raio = 6.5f, Duracao = 6f, Dano = 1.5f, Golpe = 1.4f, VidaAMais = 0.3f;

    private readonly HashSet<UnidadeController> _reforcados = new();

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(340, 20, 6f);
        base.Start();
    }

    private UnidadeController[] Goblins() => Aliados(Raio).Where(u => TabelaDeArmaduras.RacaDe(u) == TipoRaca.Goblin).ToArray();

    protected override bool UsarHabilidade()
    {
        if (Goblins().Length == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Fogo, "Ataquem!", 2.2f);
            foreach (UnidadeController u in Goblins())
            {
                EstadoDaUnidade.De(u).Enfurecer(Dano, Duracao, Golpe);
                if (!_reforcados.Add(u)) continue;
                int mais = Mathf.RoundToInt(u.vidaMaxima * VidaAMais);
                u.vidaMaxima += mais;
                u.CurarVida(mais);
            }
        });
        return true;
    }
}
