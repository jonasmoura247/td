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

    private static UnidadeController ComRuna(string id, float x, float chance = 1f, string mob = "Lobo/MobLobo")
    {
        UnidadeController u = Mob(mob, x);
        BestiarioRunaDef r = JsonUtility.FromJson<BestiarioRunaDef>(JsonUtility.ToJson(BestiarioCatalogoUtil.CarregarOuNull(null).ObterRuna(id)));
        if (r.parametroChance < 1f) r.parametroChance = chance;
        u.gameObject.AddComponent<RunaEstadoInimigo>().Runas.Add(r);
        return u;
    }

    private static void Encher(params UnidadeController[] todos)
    {
        foreach (UnidadeController u in todos) { u.vidaMaxima = 1000; u.SincronizarVidaAposSpawn(); }
        Physics2D.SyncTransforms();
    }

    private static int Tirou(UnidadeController u) => u.vidaMaxima - u.GetVidaAtual();
    private static void Golpe(UnidadeController u, int dano = 100, TipoDanoCombate tipo = TipoDanoCombate.Elemental) =>
        ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, tipo), true);

    [UnityTest]
    public IEnumerator Should_PutElement_ByChance([Values("runa_brasa", "runa_geada", "runa_faisca", "runa_corte", "runa_oleo", "runa_peso", "runa_medo")] string id, [Values] bool sorte)
    {
        UnidadeController u = ComRuna(id, 0f, sorte ? 1f : 0f);
        yield return null;
        Encher(u);
        Golpe(u);
        bool pegou = id switch
        {
            "runa_brasa" => ControladorEfeitosStatusUnidade.De(u).Tem(TipoEfeitoStatusDot.Queimadura),
            "runa_geada" => ElementosDaUnidade.Tem(u, Elemento.Frio),
            "runa_faisca" => ElementosDaUnidade.Tem(u, Elemento.Choque),
            "runa_corte" => ElementosDaUnidade.Tem(u, Elemento.Sangramento),
            "runa_oleo" => ElementosDaUnidade.Tem(u, Elemento.Oleo),
            _ => EstadoDaUnidade.De(u).Presa
        };
        Assert.AreEqual(sorte, pegou);
    }

    [UnityTest]
    public IEnumerator Should_HurtMore_WithHunterAndExecutioner()
    {
        UnidadeController cacador = ComRuna("runa_cacador", 0f), carrasco = ComRuna("runa_carrasco", 30f);
        yield return null;
        Encher(cacador, carrasco);
        Golpe(cacador);
        Assert.AreEqual(110, Tirou(cacador));
        Golpe(carrasco);
        Assert.AreEqual(100, Tirou(carrasco), "com vida cheia nao muda");
        carrasco.PerderVida(650, false);
        Golpe(carrasco);
        Assert.AreEqual(100 + 650 + 125, Tirou(carrasco));
    }

    [UnityTest]
    public IEnumerator Should_PierceArmor_ButNotImmunity()
    {
        UnidadeController u = ComRuna("runa_casco", 0f);
        yield return null;
        if (!u.TryGetComponent(out ResistenciaDano r)) r = u.gameObject.AddComponent<ResistenciaDano>();
        (r.resistenciaFisica, r.resistenciaFogo, r.resistenciaMagica) = (.5f, 1f, -.5f);
        Assert.AreEqual(60, u.DepoisDaArmadura(100, TipoDanoCombate.Fisico));
        Assert.AreEqual(0, u.DepoisDaArmadura(100, TipoDanoCombate.Fogo));
        Assert.AreEqual(150, u.DepoisDaArmadura(100, TipoDanoCombate.Magico), "a fraqueza fica igual");
    }

    [UnityTest]
    public IEnumerator Should_JumpToNearestOther([Values] bool sorte)
    {
        UnidadeController u = ComRuna("runa_corrente", 0f, sorte ? 1f : 0f), perto = Mob("Lobo/MobLobo", 2f), longe = Mob("Lobo/MobLobo", 30f);
        yield return null;
        Encher(u, perto, longe);
        Golpe(u);
        Assert.AreEqual(100, Tirou(u));
        Assert.AreEqual(sorte ? 100 : 0, Tirou(perto));
        Assert.AreEqual(0, Tirou(longe));
    }

    [UnityTest]
    public IEnumerator Should_ExplodeOnDeath_WithoutHurtingUs([Values] bool sorte)
    {
        UnidadeController u = ComRuna("runa_estouro", 0f, sorte ? 1f : 0f), perto = Mob("Lobo/MobLobo", 2f), tropa = Tropa(-1f);
        yield return null;
        Encher(u, perto, tropa);
        Golpe(u, 5000);
        Assert.IsFalse(u.EstaVivo);
        Assert.AreEqual(sorte ? 300 : 0, Tirou(perto));
        Assert.AreEqual(0, Tirou(tropa));
    }

    [UnityTest]
    public IEnumerator Should_PayDouble([Values] bool sorte)
    {
        new GameObject("Ouro").AddComponent<OuroManager>();
        OuroManager.Instance.SetOuro(0);
        UnidadeController u = ComRuna("runa_ganancia", 0f, sorte ? 1f : 0f);
        yield return null;
        int vale = OuroManager.Recompensa(u);
        Golpe(u, 50000);
        Assert.AreEqual(vale * (sorte ? 2 : 1), OuroManager.Instance.GetOuro());
    }

    [UnityTest]
    public IEnumerator Should_HealTheKiller([Values] bool sorte)
    {
        UnidadeController u = ComRuna("runa_sede", 1f, sorte ? 1f : 0f), tropa = Tropa(0f);
        yield return null;
        tropa.PerderVida(500, false);
        u.PerderVida(u.GetVidaAtual(), false);
        tropa.GolpePegou(u);
        Assert.AreEqual(sorte ? 300 : 500, Tirou(tropa));
    }

    [UnityTest]
    public IEnumerator Should_SilenceAbility([Values] bool sorte)
    {
        var u = (MobController)ComRuna("runa_silencio", 0f, sorte ? 1f : 0f, "Rato/MobRato");
        yield return null;
        u.chance = 1f;
        Assert.AreEqual(sorte, Bater(u), "a esquiva do rato e a habilidade dele");
    }
}
#endif
