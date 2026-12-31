using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UI;

/// <summary>Protege os poderes das raças, usados pelos botões no Mapa_1 de verdade.</summary>
public class PoderesTests
{
    private static readonly Vector2 Clareira = new Vector2((420f - 960f) / 32f, (540f - 420f) / 32f);
    private HudPartida _hud;

    private IEnumerator Abrir(int nivel, TipoRaca raca = TipoRaca.Goblin, params string[] sabe)
    {
        LogAssert.ignoreFailingMessages = true; // avisos antigos do mapa não são assunto destes testes
        var d = new DadosSlotSave { ocupado = true, raca = raca };
        while (d.ObterNivelRaca(raca) < nivel) d.AdicionarExpPermanenteRaca(raca, 50);
        Assert.AreEqual(nivel, d.ObterNivelRaca(raca));
        d.NormalizarTalentos();
        d.talentos.nosDesbloqueados.AddRange(sabe);
        PerfilJogadorAtivo.DefinirPerfil(d);
        yield return UnityEditor.SceneManagement.EditorSceneManager.LoadSceneAsyncInPlayMode("Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity", new LoadSceneParameters(LoadSceneMode.Single));
        yield return null;
        yield return null;
        _hud = Object.FindFirstObjectByType<HudPartida>();
        Object.FindFirstObjectByType<WaveManager>().enabled = false;
        foreach (PatrulhaUnidade t in Object.FindObjectsByType<PatrulhaUnidade>(FindObjectsSortMode.None)) Object.Destroy(t.gameObject);
        yield return null;
        Time.timeScale = 4f;
    }

    [TearDown]
    public void Limpar()
    {
        Time.timeScale = 1f;
        PerfilJogadorAtivo.LimparPerfil();
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            if (go != null) Object.DestroyImmediate(go);
    }

    private void Clicar(int poder) => _hud.GetComponentsInChildren<Button>(true).First(b => b.name == "Poder" + poder).onClick.Invoke();
    private bool Mostra(string texto) => _hud.GetComponentsInChildren<Text>().Any(t => t.text == texto);
    private bool Mirando => _hud.GetComponentsInChildren<Transform>().Any(t => t.name == "FaixaPoder");

    private static UnidadeController Unidade(Vector2 onde, Faccao lado)
    {
        var go = new GameObject(lado.ToString(), typeof(SpriteRenderer), typeof(CircleCollider2D), typeof(Rigidbody2D));
        go.GetComponent<Rigidbody2D>().gravityScale = 0f;
        go.GetComponent<CircleCollider2D>().isTrigger = true;
        go.transform.position = onde;
        var u = go.AddComponent<UnidadeController>();
        (u.vidaMaxima, u.faccao) = (1000, lado);
        u.DefinirFaccaoParaSpawn(lado);
        u.SincronizarVidaAposSpawn();
        return u;
    }

    private static PatrulhaUnidade Tropa(Vector2 onde)
    {
        GameObject go = Object.Instantiate(UnityEditor.AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab"), onde, Quaternion.identity);
        go.GetComponent<UnidadeController>().DefinirFaccaoParaSpawn(Faccao.Jogador);
        PatrulhaUnidade.Preparar(go.GetComponent<UnidadeController>());
        return go.GetComponent<PatrulhaUnidade>();
    }

    [UnityTest]
    public IEnumerator Should_OpenPowersByLevel()
    {
        yield return Abrir(6);
        Assert.IsTrue(Mostra("Nv 9") && Mostra("Nv 12"), "os fechados dizem o nivel");
        Assert.IsFalse(Mostra("Nv 3"));
        Clicar(3);
        Clicar(4);
        Assert.IsFalse(Mirando, "poder fechado nao faz nada");
        Clicar(2);
        Assert.IsTrue(Mirando);
        Clicar(2);
        Assert.IsFalse(Mirando, "clicar de novo desiste");
        Assert.IsFalse(_hud.MarcarPoder(Clareira), "sem poder na mao o toque e do mapa");
    }

    [UnityTest]
    public IEnumerator Should_DropBombsOnlyOnEnemiesInside_AndRest()
    {
        yield return Abrir(12);
        UnidadeController alvo = Unidade(Clareira, Faccao.Inimigo), longe = Unidade(Clareira + Vector2.right * 9f, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador);
        Clicar(1);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        Assert.IsFalse(Mirando);
        yield return null;
        yield return null;
        Assert.IsTrue(Mostra("45"), "conta o descanso");
        Clicar(1);
        Assert.IsFalse(Mirando, "descansando nao usa de novo");
        yield return new WaitForSeconds(3f);
        Assert.LessOrEqual(alvo.GetVidaAtual(), 1000 - PoderDoJogador.DanoDaBomba);
        Assert.AreEqual(1000, longe.GetVidaAtual());
        Assert.AreEqual(1000, amigo.GetVidaAtual(), "bomba nao fere tropa sua");
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>(), "acaba e some");
        yield return new WaitForSeconds(PoderDoJogador.De("gob_p_bombas").espera);
        Clicar(1);
        Assert.IsTrue(Mirando, "descansou, volta a valer");
    }

    [UnityTest]
    public IEnumerator Should_SlowAndPoisonInPuddle_ThenDry()
    {
        yield return Abrir(12);
        UnidadeController alvo = Unidade(Clareira, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador);
        Clicar(2);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return new WaitForSeconds(1f);
        Assert.AreEqual(PoderDoJogador.RitmoNaGosma, EstadoDaUnidade.De(alvo).Ritmo, .001f);
        Assert.IsTrue(alvo.GetComponent<ControladorEfeitosStatusUnidade>().Tem(TipoEfeitoStatusDot.Veneno));
        Assert.AreEqual(1f, EstadoDaUnidade.De(amigo).Ritmo, .001f);
        yield return new WaitForSeconds(PoderDoJogador.TempoDaGosma + .5f);
        Assert.IsEmpty(AreaDeEfeito.Ativas);
        Assert.AreEqual(1f, EstadoDaUnidade.De(alvo).Ritmo, .001f, "secou, volta a andar");
    }

    [UnityTest]
    public IEnumerator Should_HurryTroops_AndNotWasteShoutWithoutThem()
    {
        yield return Abrir(12);
        Clicar(3);
        yield return null;
        Assert.IsFalse(Mostra("50"), "sem tropa nao gasta");
        EstadoDaUnidade tropa = EstadoDaUnidade.De(Tropa(Clareira).GetComponent<UnidadeController>());
        yield return null;
        Clicar(3);
        Assert.AreEqual(1f + PoderDoJogador.PressaDoGrito, tropa.PressaNoGolpe, .001f);
        tropa.Enfurecer(1f, HabilidadeDoJogador.TempoDaRaiva, 1f + HabilidadeDoJogador.PressaDaRaiva);
        Assert.AreEqual(1f + PoderDoJogador.PressaDoGrito, tropa.PressaNoGolpe, .001f, "a Raiva, mais fraca, nao estraga o grito");
        yield return new WaitForSeconds(PoderDoJogador.TempoDoGrito + .2f);
        Assert.AreEqual(1f, tropa.PressaNoGolpe, .001f);
    }

    [UnityTest]
    public IEnumerator Should_MoveTroopsThroughTunnel()
    {
        yield return Abrir(12);
        PatrulhaUnidade[] tropas = { Tropa(Clareira), Tropa(Clareira + Vector2.right) };
        yield return null;
        var saida = new Vector2(12f, 0f);
        Assert.IsTrue(PatrulhaUnidade.PodeFicar(saida));
        Clicar(4);
        Assert.IsFalse(_hud.MarcarPoder(saida), "nao tem tropa ali");
        Assert.IsTrue(Mirando);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        Assert.IsTrue(Mirando, "falta dizer a saida");
        Assert.IsTrue(_hud.MarcarPoder(saida));
        Assert.IsFalse(Mirando);
        yield return new WaitForSeconds(2f);
        foreach (PatrulhaUnidade t in tropas) Assert.Less(Vector2.Distance(t.transform.position, saida), 3.5f);
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>());
    }

    private static UnidadeController[] Guerreiros => Object.FindObjectsByType<HumanoGuerreiro>(FindObjectsSortMode.None).Where(g => g.EstaVivo && g.TryGetComponent(out PatrulhaUnidade _)).ToArray(); // o mapa tem um esquecido fora da tela

    [UnityTest]
    public IEnumerator Should_BringWarriorsForAWhile()
    {
        yield return Abrir(12, TipoRaca.Humano);
        int ouro = OuroManager.Instance.GetOuro();
        Clicar(1);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return null;
        Assert.AreEqual(PoderDoJogador.QuantosReforcos, Guerreiros.Length);
        Assert.IsTrue(Guerreiros.All(g => g.faccao == Faccao.Jogador), "lutam por voce");
        yield return null;
        Assert.AreEqual(ouro, OuroManager.Instance.GetOuro(), "de graca");
        yield return new WaitForSeconds(PoderDoJogador.TempoDosReforcos + .5f);
        Assert.IsEmpty(Guerreiros);
    }

    [UnityTest]
    public IEnumerator Should_RainArrowsOnlyInside()
    {
        yield return Abrir(12, TipoRaca.Humano);
        UnidadeController alvo = Unidade(Clareira, Faccao.Inimigo), longe = Unidade(Clareira + Vector2.right * 9f, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador);
        Clicar(2);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return new WaitForSeconds(4f);
        Assert.AreEqual(1000 - PoderDoJogador.Rajadas * PoderDoJogador.DanoDaRajada, alvo.GetVidaAtual());
        Assert.AreEqual(1000, longe.GetVidaAtual());
        Assert.AreEqual(1000, amigo.GetVidaAtual());
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>());
    }

    [UnityTest]
    public IEnumerator Should_HealHurtTroops_WeakerWithMiracle([Values] bool milagre)
    {
        yield return Abrir(12, TipoRaca.Humano, milagre ? new[] { "hum_bencao", "hum_faisca", "hum_luz", "hum_eco", "hum_coragem", "hum_milagre" } : new string[0]);
        UnidadeController tropa = Unidade(Clareira, Faccao.Jogador), inimigo = Unidade(Clareira, Faccao.Inimigo);
        yield return null;
        Clicar(3);
        Assert.IsFalse(_hud.MarcarPoder(Clareira), "ninguem ferido: nao gasta");
        tropa.PerderVida(800, false);
        inimigo.PerderVida(800, false);
        int antes = tropa.GetVidaAtual();
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        Assert.AreEqual(antes + (milagre ? 250 : 500), tropa.GetVidaAtual());
        Assert.AreEqual(200, inimigo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_HoldWalkersAtShieldWall_UntilChiefBreaksIt()
    {
        yield return Abrir(12, TipoRaca.Humano);
        Transform[] rota = Object.FindFirstObjectByType<WaveManager>(FindObjectsInactive.Include).Rotas.Cast<Transform>().First().Cast<Transform>().ToArray();
        int k = rota.Length / 2;
        Vector2 muro = rota[k].position, rumo = (rota[k + 1].position - rota[k].position).normalized;
        Clicar(4);
        Assert.IsFalse(_hud.MarcarPoder(muro + new Vector2(-rumo.y, rumo.x) * 6f), "so na estrada");
        Assert.IsTrue(_hud.MarcarPoder(muro));
        UnidadeController atras = Andante(muro - rumo * 1.2f), passou = Andante(muro + rumo * 1f);
        for (float t = 0f; t < 2f; t += Time.deltaTime) { Empurrar(atras, rumo); Empurrar(passou, rumo); yield return null; }
        Assert.Less(Vector2.Dot((Vector2)atras.transform.position - muro, rumo), .3f, "o muro segura");
        Assert.Greater(Vector2.Dot((Vector2)passou.transform.position - muro, rumo), 2f, "quem ja passou segue");
        var lado = new Vector2(-rumo.y, rumo.x);
        for (float t = 0f; t < 1.5f; t += Time.deltaTime) { Empurrar(atras, rumo + lado); yield return null; }
        Assert.Less(Vector2.Dot((Vector2)atras.transform.position - muro, lado), 2.4f, "nem da a volta");
        Assert.Less(Vector2.Dot((Vector2)atras.transform.position - muro, rumo), .3f);
        UnidadeController chefe = Andante(muro - rumo);
        chefe.Chefe = true;
        yield return null;
        yield return null;
        yield return null;
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>(), "o chefe derruba");
        for (float t = 0f; t < 2f; t += Time.deltaTime) { Empurrar(atras, rumo); yield return null; }
        Assert.Greater(Vector2.Dot((Vector2)atras.transform.position - muro, rumo), 1f, "sem muro, passa");
    }

    // ─── Elfo e anão ───

    private static Transform[] Estrada() => Object.FindFirstObjectByType<WaveManager>(FindObjectsInactive.Include).Rotas.Cast<Transform>().First().Cast<Transform>().ToArray();

    [UnityTest]
    public IEnumerator Should_SummonTornado_ThatHurtsAndEnds()
    {
        yield return Abrir(12, TipoRaca.Elfo);
        UnidadeController alvo = Unidade(Clareira, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador);
        Clicar(1);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return new WaitForSeconds(2f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
        Assert.AreEqual(1000, amigo.GetVidaAtual());
        yield return new WaitForSeconds(PoderDoJogador.TempoDoTornado);
        Assert.IsFalse(AreaDeEfeito.Ativas.Any(a => a.EhTornado));
    }

    [UnityTest]
    public IEnumerator Should_RootWalkersOnRoad_ThenFree()
    {
        yield return Abrir(12, TipoRaca.Elfo);
        Transform[] rota = Estrada();
        int k = rota.Length / 2;
        Vector2 meio = rota[k].position, rumo = (rota[k + 1].position - rota[k].position).normalized;
        Clicar(2);
        Assert.IsFalse(_hud.MarcarPoder(meio + new Vector2(-rumo.y, rumo.x) * 6f), "so na estrada");
        UnidadeController preso = Andante(meio);
        Assert.IsTrue(_hud.MarcarPoder(meio));
        for (float t = 0f; t < 2f; t += Time.deltaTime) { Empurrar(preso, rumo); yield return null; }
        Assert.Less(Vector2.Distance(preso.transform.position, meio), .8f, "nao sai do lugar");
        Assert.IsFalse(EstadoDaUnidade.De(preso).Presa, "mas ainda luta");
        for (float t = 0f; t < 3f; t += Time.deltaTime) { Empurrar(preso, rumo); yield return null; }
        Assert.Greater(Vector2.Distance(preso.transform.position, meio), 2f, "depois se solta");
    }

    [UnityTest]
    public IEnumerator Should_WetEnemies_AndHealTroops()
    {
        yield return Abrir(12, TipoRaca.Elfo);
        UnidadeController alvo = Unidade(Clareira, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador), longe = Unidade(Clareira + Vector2.right * 9f, Faccao.Jogador);
        yield return null; // o Start enche a vida
        amigo.PerderVida(800, false);
        longe.PerderVida(800, false);
        Clicar(3);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return new WaitForSeconds(3f);
        Assert.IsTrue(ElementosDaUnidade.Tem(alvo, Elemento.Molhado));
        Assert.AreEqual(1000, alvo.GetVidaAtual());
        Assert.AreEqual(500, amigo.GetVidaAtual());
        Assert.AreEqual(200, longe.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_CallWolf_ThatFightsForYou_AndLeaves()
    {
        yield return Abrir(12, TipoRaca.Elfo);
        MobLobo Lobo() => Object.FindObjectsByType<MobLobo>(FindObjectsSortMode.None).FirstOrDefault(l => l.faccao == Faccao.Jogador);
        Clicar(4);
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return null;
        yield return null;
        Assert.IsNotNull(Lobo());
        Assert.AreEqual(180, Lobo().GetVidaAtual());
        Assert.IsTrue(Lobo().TryGetComponent(out PatrulhaUnidade _), "aceita ordem");
        UnidadeController alvo = Unidade(Clareira + Vector2.right * 2f, Faccao.Inimigo);
        alvo.GetComponent<CircleCollider2D>().isTrigger = false; // a mira só vê corpo sólido
        yield return new WaitForSeconds(5f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
        yield return new WaitForSeconds(PoderDoJogador.TempoDoLobo);
        Assert.IsNull(Lobo());
    }

    [UnityTest]
    public IEnumerator Should_BombardUpTheRoad()
    {
        yield return Abrir(12, TipoRaca.Anao);
        Transform[] rota = Estrada();
        int k = rota.Length / 2;
        Vector2 meio = rota[k].position, rumo = (rota[k].position - rota[k - 1].position).normalized;
        UnidadeController aqui = Unidade(meio, Faccao.Inimigo), vindo = Unidade(meio - rumo * 3.4f, Faccao.Inimigo), amigo = Unidade(meio, Faccao.Jogador);
        Clicar(1);
        Assert.IsTrue(_hud.MarcarPoder(meio));
        yield return new WaitForSeconds(4f);
        Assert.LessOrEqual(aqui.GetVidaAtual(), 1000 - PoderDoJogador.DanoDaBala);
        Assert.LessOrEqual(vindo.GetVidaAtual(), 1000 - PoderDoJogador.DanoDaBala, "sobe a estrada");
        Assert.AreEqual(1000, amigo.GetVidaAtual());
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>());
    }

    [UnityTest]
    public IEnumerator Should_LendTower_ForFree_ThenTakeBack()
    {
        yield return Abrir(12, TipoRaca.Anao);
        int ouro = OuroManager.Instance.GetOuro();
        Clicar(2);
        Assert.IsFalse(_hud.MarcarPoder(Estrada()[Estrada().Length / 2].position), "na estrada nao cabe");
        Assert.IsTrue(_hud.MarcarPoder(Clareira));
        yield return null;
        yield return null;
        TorreController torre = Object.FindFirstObjectByType<TorreController>();
        Assert.IsTrue(torre.Provisoria && torre.Nivel == 2);
        Assert.AreEqual(ouro, OuroManager.Instance.GetOuro());
        UnidadeController alvo = Unidade(Clareira + Vector2.right * 3f, Faccao.Inimigo);
        alvo.GetComponent<CircleCollider2D>().isTrigger = false; // a mira só vê corpo sólido
        yield return new WaitForSeconds(4f);
        Assert.Less(alvo.GetVidaAtual(), 1000);
        yield return new WaitForSeconds(PoderDoJogador.TempoDaTorre);
        Assert.IsTrue(torre == null);
        Assert.AreEqual(ouro, OuroManager.Instance.GetOuro());
    }

    [UnityTest]
    public IEnumerator Should_ShakeEveryWalker()
    {
        yield return Abrir(12, TipoRaca.Anao);
        foreach (UnidadeController u in Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None)) if (u.faccao == Faccao.Inimigo) Object.Destroy(u.gameObject);
        yield return null;
        Clicar(3);
        Assert.IsNull(Object.FindFirstObjectByType<PoderDoJogador>(), "sem inimigo nao gasta");
        UnidadeController a = Unidade(Clareira, Faccao.Inimigo), b = Unidade(Clareira + Vector2.right * 15f, Faccao.Inimigo), amigo = Unidade(Clareira, Faccao.Jogador);
        Clicar(3);
        yield return new WaitForSeconds(.5f);
        foreach (UnidadeController u in new[] { a, b })
        {
            Assert.AreEqual(1000 - PoderDoJogador.DanoDoTerremoto, u.GetVidaAtual());
            Assert.IsTrue(EstadoDaUnidade.De(u).Presa);
        }
        Assert.AreEqual(1000, amigo.GetVidaAtual());
    }

    [UnityTest]
    public IEnumerator Should_BreakBarrelOnFirstEnemy()
    {
        yield return Abrir(12, TipoRaca.Anao);
        Vector2 meio = Estrada()[Estrada().Length / 2].position;
        Clicar(4);
        Assert.IsTrue(_hud.MarcarPoder(meio));
        yield return new WaitForSeconds(2f);
        Assert.IsFalse(AreaDeEfeito.Ativas.Any(a => a.Tipo == TipoArea.Oleo), "espera alguem");
        UnidadeController alvo = Unidade(meio, Faccao.Inimigo);
        yield return new WaitForSeconds(1f);
        Assert.IsTrue(AreaDeEfeito.Ativas.Any(a => a.Tipo == TipoArea.Oleo));
        Assert.IsTrue(ElementosDaUnidade.Tem(alvo, Elemento.Oleo));
    }

    private static UnidadeController Andante(Vector2 onde)
    {
        UnidadeController u = Unidade(onde, Faccao.Inimigo);
        EstadoDaUnidade.De(u);
        return u;
    }

    private static void Empurrar(UnidadeController u, Vector2 rumo) => u.GetComponent<Rigidbody2D>().linearVelocity = rumo * 3f;
}
