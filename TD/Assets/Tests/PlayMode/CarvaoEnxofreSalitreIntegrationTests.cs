using System.Reflection;
using NUnit.Framework;
using UnityEngine;
using System.Collections;
using UnityEngine.TestTools;

/// <summary>
/// Testa a relíquia Carvão-Enxofre-Salitre na explosão de veneno + fogo:
/// - Com ela, a explosão causa 30 a mais.
/// - Sem ela, a explosão causa o dano normal.
/// - Explosão NÃO dispara com apenas um DoT ativo.
/// - Ambos os DoTs são removidos após a explosão (verificado por ciclo de re-aplicação).
/// </summary>
public class CarvaoEnxofreSalitreIntegrationTests
{
    [TearDown]
    public void Teardown()
    {
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    private const int ComReliquia = Combinacoes.DanoDaExplosao + 30;

    // ── HELPERS ────────────────────────────────────────────────────────────

    private void EquiparReliquiaCarvao()
    {
        var dados = new DadosSlotSave
        {
            ocupado = true,
            reliquiasPorSlot = new string[] { ReliquiaIds.CarvaoEnxofreSalitre, "", "", "", "" }
        };

        // Injeta via reflexão para evitar efeitos colaterais de DefinirPerfil (OuroManager etc.)
        typeof(PerfilJogadorAtivo)
            .GetField("perfilAtual", BindingFlags.NonPublic | BindingFlags.Static)
            ?.SetValue(null, dados);

        var mgrGo = new GameObject("ReliquiasManager");
        mgrGo.AddComponent<ReliquiasManager>();
    }

    private (UnidadeController uc, ControladorEfeitosStatusUnidade dots) CriarAlvo(int vida = 200)
    {
        var go = new GameObject("Alvo");
        var uc = go.AddComponent<UnidadeController>();
        uc.vidaMaxima = vida;
        uc.SincronizarVidaAposSpawn();
        var dots = go.AddComponent<ControladorEfeitosStatusUnidade>();
        return (uc, dots);
    }

    private DefinicaoDanoPorTempoSO CriarDot(TipoEfeitoStatusDot tipo, float intervalo = 60f)
    {
        var so = ScriptableObject.CreateInstance<DefinicaoDanoPorTempoSO>();
        so.tipoEfeito = tipo;
        so.danoPorTick = 5;
        so.intervaloSegundos = intervalo; // intervalo longo: ticks não disparam durante o teste
        so.quantidadeTicks = 3;
        so.corTint = Color.white;
        return so;
    }

    // ── EXPLOSÃO DISPARA ──────────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_TriggerExplosion_WhenBothDotsActiveAndRelicEquipped()
    {
        EquiparReliquiaCarvao();
        var (uc, dots) = CriarAlvo(200);
        var defQ = CriarDot(TipoEfeitoStatusDot.Queimadura);
        var defV = CriarDot(TipoEfeitoStatusDot.Veneno);

        dots.AplicarOuRenovar(defQ);
        yield return null; // aguarda um frame (sem ticks: intervalo = 60s)

        int vidaAntesExplosao = uc.GetVidaAtual();
        Assert.AreEqual(200, vidaAntesExplosao, "Pré-condição: Queimadura sozinha não causa dano imediato.");

        dots.AplicarOuRenovar(defV); // segundo DoT → aciona explosão
        yield return null;

        Assert.AreEqual(200 - ComReliquia, uc.GetVidaAtual(),
            "A relíquia soma 30 à explosão.");
    }

    // ── SEM RELÍQUIA, SEM BÔNUS ─────────────────────────────────

    [UnityTest]
    public IEnumerator Should_ExplodeWithoutBonus_WhenRelicNotEquipped()
    {
        // Sem chamar EquiparReliquiaCarvao → ReliquiasManager.Instance == null
        var (uc, dots) = CriarAlvo(200);
        var defQ = CriarDot(TipoEfeitoStatusDot.Queimadura);
        var defV = CriarDot(TipoEfeitoStatusDot.Veneno);

        dots.AplicarOuRenovar(defQ);
        yield return null;

        dots.AplicarOuRenovar(defV);
        yield return null;

        Assert.AreEqual(200 - Combinacoes.DanoDaExplosao, uc.GetVidaAtual(), "Sem relíquia, só o dano normal da explosão.");
    }

    // ── EXPLOSÃO NÃO DISPARA COM APENAS UM DoT ────────────────────────────

    [UnityTest]
    public IEnumerator Should_NotTriggerExplosion_WithOnlyOneDoT()
    {
        EquiparReliquiaCarvao();
        var (uc, dots) = CriarAlvo(200);
        var defQ = CriarDot(TipoEfeitoStatusDot.Queimadura);

        dots.AplicarOuRenovar(defQ); // apenas Queimadura, sem Veneno
        yield return null;

        Assert.AreEqual(200, uc.GetVidaAtual(),
            "Um único DoT não deve acionar a sinergia de explosão.");
    }

    // ── EXPLOSÃO REMOVE AMBOS OS DoTs ─────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_RemoveBothDots_AfterExplosion()
    {
        EquiparReliquiaCarvao();
        var (uc, dots) = CriarAlvo(500); // vida alta para absorver múltiplas explosões
        var defQ = CriarDot(TipoEfeitoStatusDot.Queimadura);
        var defV = CriarDot(TipoEfeitoStatusDot.Veneno);

        // Primeiro ciclo: Queimadura + Veneno → explosão
        dots.AplicarOuRenovar(defQ);
        yield return null;
        dots.AplicarOuRenovar(defV);
        yield return null;

        int vidaApos1aExplosao = uc.GetVidaAtual();
        Assert.AreEqual(500 - ComReliquia, vidaApos1aExplosao, "Primeira explosão.");

        // Após explosão, ambos os DoTs foram removidos.
        // Aplicar apenas Queimadura novamente NÃO deve explodir (Veneno ausente).
        dots.AplicarOuRenovar(defQ);
        yield return null;

        Assert.AreEqual(vidaApos1aExplosao, uc.GetVidaAtual(),
            "Após explosão, DoTs foram removidos — reaplicar apenas Queimadura não explode.");

        // Agora aplicar Veneno → nova explosão (comprova que ciclo reinicia corretamente)
        dots.AplicarOuRenovar(defV);
        yield return null;

        Assert.AreEqual(vidaApos1aExplosao - ComReliquia, uc.GetVidaAtual(),
            "Segunda explosão (novo ciclo Q+V) deve causar o mesmo dano.");
    }
}
