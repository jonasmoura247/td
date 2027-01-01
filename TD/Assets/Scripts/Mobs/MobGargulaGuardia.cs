using System.Linq;
using UnityEngine;

/// <summary>Chefe. Divide em partes iguais, com os inimigos perto dela, todo dano que leva. Sozinha, leva tudo.</summary>
public class MobGargulaGuardia : MobController
{
    public const float Raio = 5f;
    private const int Maximo = 4;
    private const float EntreFios = 0.5f;
    private static readonly Color Runa = new Color32(96, 236, 206, 255);

    private float _proximoFio;

    protected override void Start()
    {
        Ser(480, 28, 5f);
        base.Start();
    }

    protected override int Repartir(int quantidade)
    {
        // Duas guardiãs juntas não ficam passando o dano uma para a outra.
        UnidadeController[] perto = Aliados(Raio).Where(u => u is not MobGargulaGuardia).Take(Maximo).ToArray();
        int parte = quantidade / (perto.Length + 1);
        if (perto.Length == 0 || parte == 0) return quantidade;
        bool mostra = Time.time >= _proximoFio;
        if (mostra) _proximoFio = Time.time + EntreFios;
        foreach (UnidadeController u in perto)
        {
            if (mostra) Combinacoes.Ligar(transform.position, u.transform.position, Runa);
            ServicoAplicacaoDano.Aplicar(u, u.transform.position, parte, PedidoDanoFlutuante.Criar(parte, TipoDanoCombate.Magico), false, golpe: false);
        }
        return quantidade - parte * perto.Length;
    }
}
