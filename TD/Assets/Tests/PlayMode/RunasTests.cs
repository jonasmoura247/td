#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.TestTools;
using static HabilidadesTests;

/// <summary>As runas agindo de verdade: cada golpe do jogador na criatura que tem a runa.</summary>
public class RunasTests
{
    [SetUp]
    public void Preparar() => LogAssert.ignoreFailingMessages = true;

    [TearDown]
    public void Limpar() => new HabilidadesTests().Limpar();

    [UnityTest]
    public IEnumerator Should_RunRune_OnEveryPlayerHit_ByChance([Values("runa_eco_guerreiro", "runa_crit_guerreiro", "toque_venenoso")] string id, [Values] bool sorte)
    {
        BestiarioDatabase db = BestiarioCatalogoUtil.CarregarOuNull(null);
        BestiarioRunaDef r = JsonUtility.FromJson<BestiarioRunaDef>(JsonUtility.ToJson(db.ObterRuna(id)));
        r.parametroChance = sorte ? 1f : 0f;
        UnidadeController mob = Mob("Lobo/MobLobo", 1f), tropa = Tropa(0f);
        yield return null;
        var st = mob.gameObject.AddComponent<RunaEstadoInimigo>();
        st.Veneno = db.venenoDaRuna;
        st.Runas.Add(r);
        mob.vidaMaxima = 1000;
        mob.SincronizarVidaAposSpawn();
        int golpe = mob.DepoisDaArmadura(tropa.GetDanoAtaque(), TipoDanoCombate.Fisico);
        tropa.ExecutarAtaqueIA(mob);
        yield return Ate(() => mob.GetVidaAtual() < 1000, 3f);
        bool veneno = mob.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Veneno);
        Assert.AreEqual(sorte && r.tipoEfeito == TipoEfeitoRuna.VenenoAoReceberDano, veneno);
        int extra = !sorte ? 0 : r.tipoEfeito == TipoEfeitoRuna.DanoEcoAoReceberDano ? 50 : r.tipoEfeito == TipoEfeitoRuna.CriticoAoReceberDano ? Mathf.CeilToInt(golpe * .5f) : 0;
        Assert.AreEqual(1000 - golpe - extra, mob.GetVidaAtual());
    }
}
#endif
