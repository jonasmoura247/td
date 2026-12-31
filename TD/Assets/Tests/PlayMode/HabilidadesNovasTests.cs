#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;
using static HabilidadesTests;

/// <summary>Uma prova para a habilidade de cada uma das 45 criaturas novas, com os prefabs de verdade.</summary>
public class HabilidadesNovasTests
{
    [SetUp]
    public void Preparar() => LogAssert.ignoreFailingMessages = true;

    [TearDown]
    public void Limpar() => new HabilidadesTests().Limpar();

    private static MobController Novo(string nome, float x, float chance = 1f, float y = 0f)
    {
        var m = (MobController)Mob($"{nome}/Mob{nome}", x, y);
        m.chance = chance;
        return m;
    }

    private static bool Tem(UnidadeController u, TipoEfeitoStatusDot mal) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(mal);

    [UnityTest]
    public IEnumerator Should_ShootFromAfar_AndHurtOnlyWhenItArrives([Values("Vespa", "Centauro", "Espirito", "Yeti", "Dragao", "Diabrete", "Salamandra", "Tartaruga", "Cultista",
        "Boitata", "Naga", "Genio", "MaeDoOuro", "Farao", "Bruxa", "Lich", "Cuca")] string nome)
    {
        MobController m = Novo(nome, 0f, 0f);
        UnidadeController alvo = Tropa(6f);
        yield return null;
        Assert.IsTrue(m.AtacaCasteloDeLonge && m.GetComponent<SistemaIAUnidade>().ehRanged);
        m.ExecutarAtaqueIA(alvo);
        yield return null;
        Assert.AreEqual(1000, alvo.GetVidaAtual(), "o tiro ainda nao chegou");
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 3f);
        Assert.AreEqual(1000 - m.GetDanoAtaque(), alvo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_PoisonOrBurn_ByChance([Values("Vespa", "Escorpiao", "Naga", "Bruxa", "Cao", "Salamandra", "Boitata")] string nome, [Values] bool sorte)
    {
        MobController m = Novo(nome, 0f, sorte ? 1f : 0f);
        UnidadeController alvo = Tropa(2f);
        yield return null;
        m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 3f);
        Assert.AreEqual(sorte, Tem(alvo, nome is "Cao" or "Salamandra" or "Boitata" ? TipoEfeitoStatusDot.Queimadura : TipoEfeitoStatusDot.Veneno));
    }

    [UnityTest]
    public IEnumerator Should_BlockEverything_InShellOrStone_ThenOpen([Values("Tartaruga", "Gargula")] string nome)
    {
        MobController m = Novo(nome, 0f);
        yield return new WaitForSeconds(0.4f);
        Assert.IsFalse(m.Defender(), "inteira, nao se esconde");
        m.ReceberDanoSemProcs(60);
        yield return Ate(() => m.Defender(), 1f);
        Assert.IsFalse(Bater(m));
        yield return Ate(() => !m.Defender(), 3.5f);
    }

    [UnityTest]
    public IEnumerator Should_PassThroughDefense_ThenBeHitAgain([Values("Saci", "Fantasma", "Matinta")] string nome)
    {
        MobController m = Novo(nome, 0f);
        Tropa(4f);
        yield return Ate(() => m.Defender(), 1f);
        var rb = m.GetComponent<Rigidbody2D>();
        Assert.AreNotEqual(0, rb.excludeLayers & LayerMask.GetMask("Jogador"), "ninguem segura");
        Assert.Greater(EstadoDaUnidade.De(m).Passo, 1.4f);
        m.chance = 0f;
        yield return Ate(() => !m.Defender(), 3f);
        Assert.AreEqual(0, rb.excludeLayers & LayerMask.GetMask("Jogador"));
        Assert.AreEqual(1f, EstadoDaUnidade.De(m).Passo);
    }

    [UnityTest]
    public IEnumerator Should_FreezeOrSleep_WhoItHits([Values("Cavaleiro", "Cuca")] string nome)
    {
        MobController m = Novo(nome, 0f);
        UnidadeController alvo = Tropa(1.5f);
        yield return null;
        m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => !alvo.enabled, 3f);
        yield return Ate(() => alvo.enabled, 3f);
    }

    [UnityTest]
    public IEnumerator Should_HoldEveryoneAround([Values("Ent", "Dragao")] string nome)
    {
        UnidadeController[] perto = { Tropa(3f), Tropa(-3f) };
        UnidadeController longe = Tropa(20f);
        yield return null;
        Novo(nome, 0f);
        yield return Ate(() => perto.All(u => !u.enabled), 1f);
        Assert.IsTrue(longe.enabled);
    }

    [UnityTest]
    public IEnumerator Should_CurupiraMakeTroopHitItsFriend()
    {
        UnidadeController a = Tropa(3f), b = Tropa(4.5f);
        a.danoBase = 30;
        yield return null;
        Novo("Curupira", 0f);
        yield return Ate(() => !a.enabled, 1f);
        Assert.AreEqual(970, b.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_SlowTroops([Values("Espirito", "Morcego", "Dragao")] string nome)
    {
        UnidadeController alvo = Tropa(2f);
        yield return null;
        float normal = alvo.GetIntervaloAtaque();
        MobController m = Novo(nome, 0f);
        yield return null;
        if (nome != "Espirito") m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetIntervaloAtaque() > normal * 1.4f, 3f);
    }

    [UnityTest]
    public IEnumerator Should_BewitchTower([Values("Yeti", "Cuca", "Dragao", "Farao", "Senhor")] string nome)
    {
        TorreController torre = Torre(5f);
        if (nome == "Senhor") Tropa(2f);
        yield return null;
        Novo(nome, 0f);
        yield return Ate(() => torre.Enfeiticada, 1.5f);
    }

    [UnityTest]
    public IEnumerator Should_PullTroop([Values("Ipupiara", "Sapo")] string nome)
    {
        UnidadeController alvo = Tropa(4f);
        yield return null;
        MobController m = Novo(nome, 0f);
        yield return null;
        if (nome == "Sapo") m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => Vector2.Distance(alvo.transform.position, m.transform.position) < 2f, 3f);
    }

    [UnityTest]
    public IEnumerator Should_PushTroop([Values("Mamute", "Javali")] string nome)
    {
        UnidadeController alvo = Tropa(nome == "Javali" ? 6f : 2f);
        yield return null;
        float antes = alvo.transform.position.x;
        Novo(nome, 0f);
        yield return Ate(() => alvo.transform.position.x > antes + 1.8f, 2f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
    }

    [UnityTest]
    public IEnumerator Should_StealGold_AndGiveBackWhenKilled([Values("Duende", "MaeDoOuro")] string nome)
    {
        yield return Abrir("natural_1");
        Object.FindFirstObjectByType<WaveManager>().enabled = false;
        OuroManager cofre = OuroManager.Instance;
        cofre.SetOuro(6);
        MobController m = Novo(nome, 0f, 1f, 60f);
        yield return null;
        if (nome == "Duende") m.DanoNoCastelo();
        yield return Ate(() => cofre.GetOuro() < 6, 1f);
        Assert.AreEqual(nome == "Duende" ? 1 : 0, cofre.GetOuro(), "nunca fica negativo");
        m.Reforco = true; // sem o pagamento da morte, so volta o que ele levou
        m.ReceberDanoSemProcs(99999);
        Assert.AreEqual(6, cofre.GetOuro());
    }

    [UnityTest]
    public IEnumerator Should_ElementalExplode_WhenItDies()
    {
        UnidadeController perto = Tropa(2f), longe = Tropa(9f);
        MobController m = Novo("Elemental", 0f);
        yield return new WaitForFixedUpdate();
        yield return null;
        m.ReceberDanoSemProcs(99999);
        Assert.Less(perto.GetVidaAtual(), 1000);
        Assert.IsTrue(Tem(perto, TipoEfeitoStatusDot.Queimadura));
        Assert.AreEqual(1000, longe.GetVidaAtual());
        Assert.IsFalse(m.EstaVivo);
    }

    [UnityTest]
    public IEnumerator Should_MummyRiseAgainAndAgain_UnlessBurning()
    {
        MobController m = Novo("Mumia", 0f), semSorte = Novo("Mumia", 20f, 0f), queimando = Novo("Mumia", 40f);
        yield return null;
        for (int i = 0; i < 3; i++)
        {
            m.ReceberDanoSemProcs(99999);
            Assert.IsTrue(m.EstaVivo, "pode levantar mais de uma vez");
            Assert.AreEqual(m.vidaMaxima / 2, m.GetVidaAtual());
        }
        semSorte.ReceberDanoSemProcs(99999);
        Assert.IsFalse(semSorte.EstaVivo);
        ControladorEfeitosStatusUnidade.De(queimando).AplicarOuRenovar(AssetDatabase.LoadAssetAtPath<DefinicaoDanoPorTempoSO>("Assets/Data/Combate/DefinicaoQueimaduraGoblin.asset"), 1f);
        queimando.ReceberDanoSemProcs(99999);
        Assert.IsFalse(queimando.EstaVivo);
    }

    [UnityTest]
    public IEnumerator Should_DryBodyDrinkLife_AndWerewolfClawTwice_AndCapeloboFinishWounded()
    {
        MobController seco = Novo("CorpoSeco", 0f), lobo = Novo("Lobisomem", 20f), capelobo = Novo("Capelobo", 40f);
        UnidadeController a = Tropa(1.5f), b = Tropa(21.5f), c = Tropa(41.5f);
        yield return null;
        seco.ReceberDanoSemProcs(50);
        c.ReceberDanoSemProcs(700);
        int antes = seco.GetVidaAtual();
        seco.ExecutarAtaqueIA(a);
        lobo.ExecutarAtaqueIA(b);
        capelobo.ExecutarAtaqueIA(c);
        yield return new WaitForSeconds(1.2f);
        Assert.AreEqual(antes + seco.GetDanoAtaque(), seco.GetVidaAtual());
        Assert.AreEqual(1000 - 2 * lobo.GetDanoAtaque(), b.GetVidaAtual());
        Assert.AreEqual(300 - capelobo.GetDanoAtaque() - capelobo.danoBase / 2, c.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_HealThemselves_AllTheTime([Values("Lobisomem", "Ent")] string nome)
    {
        MobController m = Novo(nome, 0f);
        yield return null;
        m.ReceberDanoSemProcs(100);
        int antes = m.GetVidaAtual();
        yield return Ate(() => m.GetVidaAtual() > antes, 2.5f);
    }

    [UnityTest]
    public IEnumerator Should_HelpAllies([Values("Genio", "Cultista")] string nome)
    {
        UnidadeController ferido = Mob("Ogro/MobOgre", 3f);
        yield return null;
        ferido.ReceberDanoSemProcs(ferido.vidaMaxima / 2 + 1);
        int antes = ferido.GetVidaAtual();
        Novo(nome, 0f);
        yield return Ate(() => ferido.GetVidaAtual() > antes, 1.5f);
    }

    [UnityTest]
    public IEnumerator Should_VultureEatTheDead()
    {
        MobController abutre = Novo("Abutre", 0f), vitima = Novo("Escaravelho", 3f, 0f);
        yield return null;
        abutre.ReceberDanoSemProcs(40);
        int antes = abutre.GetVidaAtual(), dano = abutre.GetDanoAtaque();
        vitima.ReceberDanoSemProcs(99999);
        Assert.Greater(abutre.GetVidaAtual(), antes);
        Assert.Greater(abutre.GetDanoAtaque(), dano);
    }

    [UnityTest]
    public IEnumerator Should_BoitataGrowNearFire_WithLimit()
    {
        MobController m = Novo("Boitata", 0f);
        UnidadeController tropa = Tropa(3f);
        yield return new WaitForSeconds(0.5f);
        int cheia = m.vidaMaxima;
        Assert.AreEqual(1f, m.transform.localScale.x, "sem fogo nao cresce");
        ControladorEfeitosStatusUnidade.De(tropa).AplicarOuRenovar(AssetDatabase.LoadAssetAtPath<DefinicaoDanoPorTempoSO>("Assets/Data/Combate/DefinicaoQueimaduraGoblin.asset"), 1f);
        yield return Ate(() => m.vidaMaxima > cheia, 1f);
        Assert.AreEqual(1.05f, m.transform.localScale.x, 0.001f);
    }

    [UnityTest]
    public IEnumerator Should_SprintByChance([Values("Serpente", "Mula")] string nome)
    {
        MobController m = Novo(nome, 0f);
        UnidadeController perto = Tropa(2f);
        yield return Ate(() => EstadoDaUnidade.De(m).Passo > 1.7f, 1f);
        if (nome == "Mula") Assert.IsTrue(Tem(perto, TipoEfeitoStatusDot.Queimadura), "queima quem esta perto");
        m.chance = 0f;
        yield return Ate(() => EstadoDaUnidade.De(m).Passo == 1f, 3f);
    }

    [UnityTest]
    public IEnumerator Should_WormDive_AndComeOutUnderTroop()
    {
        UnidadeController alvo = Tropa(7f);
        yield return null;
        MobController m = Novo("Verme", 0f);
        yield return Ate(() => !m.GetComponent<SpriteRenderer>().enabled, 1f);
        Assert.IsFalse(m.GetComponent<Rigidbody2D>().simulated, "debaixo da areia ninguem acha");
        yield return Ate(() => alvo.GetVidaAtual() < 1000, 2f);
        Assert.IsTrue(m.GetComponent<SpriteRenderer>().enabled && m.GetComponent<Rigidbody2D>().simulated);
        Assert.Less(Vector2.Distance(m.transform.position, alvo.transform.position), 2f);
    }

    [UnityTest]
    public IEnumerator Should_HeadlessPumpkinBurnAndScare_AndVolcanoErupt([Values("SemCabeca", "Senhor")] string nome)
    {
        UnidadeController[] perto = { Tropa(4f), Tropa(4f, 1.5f) };
        yield return null;
        Novo(nome, 0f);
        yield return Ate(() => perto.All(u => u.GetVidaAtual() < 1000), 2f);
        if (nome == "SemCabeca") Assert.IsTrue(perto.All(u => !u.enabled), "correm de medo");
        else Assert.IsTrue(perto.All(u => Tem(u, TipoEfeitoStatusDot.Queimadura)));
    }

    [UnityTest]
    public IEnumerator Should_CentaurShootTwice()
    {
        MobController m = Novo("Centauro", 0f);
        UnidadeController alvo = Tropa(5f);
        yield return null;
        m.ExecutarAtaqueIA(alvo);
        yield return Ate(() => alvo.GetVidaAtual() == 1000 - 2 * m.GetDanoAtaque(), 3f);
    }

    [UnityTest]
    public IEnumerator Should_OnlyMagicHurtGhost()
    {
        MobController m = Novo("Fantasma", 0f, 0f);
        yield return null;
        Assert.LessOrEqual(m.DepoisDaArmadura(100, TipoDanoCombate.Fisico), 30);
        Assert.GreaterOrEqual(m.DepoisDaArmadura(100, TipoDanoCombate.Magico), 100);
    }

    [UnityTest]
    public IEnumerator Should_BringMoreEnemies_WithWaveWaiting_AndNeverForever()
    {
        yield return Abrir("deserto_10");
        var ondas = Object.FindFirstObjectByType<WaveManager>();
        ondas.enabled = false;
        T[] Vivos<T>() where T : UnidadeController => Object.FindObjectsByType<T>(FindObjectsSortMode.None).Where(u => u.EstaVivo).ToArray();

        MobController inseto = Novo("Escaravelho", 0f, 1f, 60f);
        yield return null;
        inseto.ReceberDanoSemProcs(99999);
        yield return null;
        MobEscaravelho[] filhotes = Vivos<MobEscaravelho>();
        Assert.AreEqual(2, filhotes.Length);
        Assert.IsTrue(filhotes.All(f => ondas.InimigosVivos.Contains(f.gameObject)), "a onda espera por eles");
        foreach (MobEscaravelho f in filhotes) { f.chance = 1f; f.ReceberDanoSemProcs(99999); }
        yield return null;
        Assert.IsEmpty(Vivos<MobEscaravelho>(), "filhote nao solta filhote");

        MobController farao = Novo("Farao", 0f, 1f, 60f);
        yield return Ate(() => Vivos<MobMumia>().Length == 2, 1f);
        Object.Destroy(farao.gameObject);
        foreach (MobMumia m in Vivos<MobMumia>()) Object.Destroy(m.gameObject);
        yield return null;

        Novo("Lich", 0f, 1f, 60f);
        MobController morto = Novo("Morsa", 3f, 0f, 60f);
        yield return null;
        morto.ReceberDanoSemProcs(99999);
        yield return null;
        MobMorsa voltou = Vivos<MobMorsa>().Single();
        Assert.Less(voltou.vidaMaxima, Mathf.RoundToInt(190 * ComposicaoDaOnda.ForcaDaFase("deserto_10")), "volta mais fraca");
        voltou.ReceberDanoSemProcs(99999);
        yield return null;
        Assert.IsEmpty(Vivos<MobMorsa>(), "quem ja voltou nao volta de novo");
    }
}
#endif
