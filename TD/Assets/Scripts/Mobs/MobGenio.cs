using System.Collections.Generic;
using UnityEngine;

/// <summary>Joga magia de longe e realiza o desejo de um aliado: cura ou força.</summary>
public class MobGenio : MobAtirador
{
    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(120, 15, 8f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        List<UnidadeController> aliados = Aliados(8f);
        if (aliados.Count == 0) return false;
        UnidadeController sorteado = aliados[Random.Range(0, aliados.Count)];
        if (sorteado.GetVidaAtual() < sorteado.vidaMaxima) sorteado.CurarVida(sorteado.vidaMaxima / 2);
        else EstadoDaUnidade.De(sorteado).Enfurecer(1.5f, 6f);
        EfeitoVisual.Tocar("onda", sorteado.transform.position, 14f, -1)?.Pintar(Roxo);
        Combinacoes.Avisar(sorteado, "Desejo!", Roxo);
        return true;
    }
}
