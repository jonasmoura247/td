using System.Collections.Generic;
using UnityEngine;

public class UnidadeModificadores : MonoBehaviour
{
    public const float TempoPreso = 1.5f;

    private float danoFlat;
    private float danoPercentual;
    private float vidaMaxFlat;
    private float vidaMaxPercentual;
    private readonly List<TalentEffectEntry> _chances = new();

    public void Limpar()
    {
        danoFlat = 0f;
        danoPercentual = 0f;
        vidaMaxFlat = 0f;
        vidaMaxPercentual = 0f;
        _chances.Clear();
    }

    public void AcumularEfeito(TalentEffectEntry e)
    {
        if (e == null)
            return;
        switch (e.stat)
        {
            case StatTalento.Dano:
                danoFlat += e.valorFlat;
                danoPercentual += e.valorPercentual * 0.01f;
                break;
            case StatTalento.VidaMaxima:
                vidaMaxFlat += e.valorFlat;
                vidaMaxPercentual += e.valorPercentual * 0.01f;
                break;
            case StatTalento.CritChance:
                break;
            case StatTalento.ResistenciaMagica:
                break;
            case StatTalento.VelocidadeAtaque:
                break;
            default:
                _chances.Add(e);
                break;
        }
    }

    public void NoGolpe(UnidadeController alvo)
    {
        foreach (TalentEffectEntry e in _chances) Sortear(e, alvo);
    }

    /// <summary>Sorteia uma habilidade com chance e solta o efeito dela no alvo.</summary>
    public static void Sortear(TalentEffectEntry e, UnidadeController alvo)
    {
        if (!alvo.EstaVivo || Random.value * 100f >= e.valorPercentual) return;
        switch (e.stat)
        {
            case StatTalento.ChanceQueimar: Dot(TipoEfeitoStatusDot.Queimadura); break;
            case StatTalento.ChanceEnvenenar: Dot(TipoEfeitoStatusDot.Veneno); break;
            case StatTalento.ChanceFrio: Por(Elemento.Frio); break;
            case StatTalento.ChanceChoque: Por(Elemento.Choque); break;
            case StatTalento.ChanceOleo: Por(Elemento.Oleo); break;
            case StatTalento.ChanceSangrar: Por(Elemento.Sangramento); break;
            case StatTalento.ChanceMolhar: Por(Elemento.Molhado); break;
            case StatTalento.ChancePrender: if (EstadoDaUnidade.De(alvo).Atordoar(TempoPreso, PerfilJogadorAtivo.Raca == TipoRaca.Elfo ? "raiz" : "teia")) Combinacoes.Avisar(alvo, "Preso!", new Color32(236, 236, 220, 255)); break;
            case StatTalento.ChanceTornado: AreaDeEfeito.Criar(TipoArea.Tornado, alvo.transform.position, 1.6f, 6f); break;
            case StatTalento.ChanceSangrarEmVolta:
                foreach (UnidadeController u in Combinacoes.Vizinhos(alvo.transform.position, 2.5f, alvo.faccao)) ElementosDaUnidade.De(u).Aplicar(Elemento.Sangramento);
                break;
        }
        void Dot(TipoEfeitoStatusDot t) => ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(t));
        void Por(Elemento x) => ElementosDaUnidade.De(alvo).Aplicar(x);
    }

    public int ModificarDanoFinal(int valorBase)
    {
        return Mathf.Max(0, Mathf.RoundToInt(valorBase * (1f + danoPercentual) + danoFlat));
    }

    public void AplicarVidaMaxima(UnidadeController u)
    {
        if (u == null)
            return;
        if (Mathf.Approximately(vidaMaxFlat, 0f) && Mathf.Approximately(vidaMaxPercentual, 0f))
            return;
        int vm = Mathf.Max(1, Mathf.RoundToInt((u.vidaMaxima + vidaMaxFlat) * (1f + vidaMaxPercentual)));
        u.vidaMaxima = vm;
    }
}
