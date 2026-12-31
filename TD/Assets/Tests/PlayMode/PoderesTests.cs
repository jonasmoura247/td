using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.TestTools;
using UnityEngine.UI;

/// <summary>Protege os 4 poderes do goblin, usados pelos botões no Mapa_1 de verdade.</summary>
public class PoderesTests
{
    private static readonly Vector2 Clareira = new Vector2((420f - 960f) / 32f, (540f - 420f) / 32f);
    private HudPartida _hud;

    private IEnumerator Abrir(int nivel)
    {
        LogAssert.ignoreFailingMessages = true; // avisos antigos do mapa não são assunto destes testes
        var d = new DadosSlotSave { ocupado = true, raca = TipoRaca.Goblin };
        while (d.ObterNivelRaca(TipoRaca.Goblin) < nivel) d.AdicionarExpPermanenteRaca(TipoRaca.Goblin, 50);
        Assert.AreEqual(nivel, d.ObterNivelRaca(TipoRaca.Goblin));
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
}
