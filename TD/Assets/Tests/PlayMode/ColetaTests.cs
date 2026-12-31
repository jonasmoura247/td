#if UNITY_EDITOR
using System.Collections;
using System.Linq;
using NUnit.Framework;
using UnityEditor;
using UnityEngine;
using UnityEngine.TestTools;

/// <summary>Mina, corte de árvore e entrega, com o trabalhador de verdade.</summary>
public class ColetaTests
{
    private const string T = "Assets/Resources/Trabalhadores/", Elfo = T + "ElfoMineiro/ElfoMineiro.prefab", Lenhador = T + "AnaoLenhador/AnaoLenhadorNegro.prefab";
    private float _crescer;

    [SetUp]
    public void Preparar()
    {
        _crescer = ArvoreDeCorte.TempoParaCrescer;
        new GameObject("Ouro").AddComponent<OuroManager>();
        new GameObject("Castelo") { tag = "Castelo" }.transform.position = new Vector3(0f, 8f);
    }

    [TearDown]
    public void Limpar()
    {
        (Time.timeScale, ArvoreDeCorte.TempoParaCrescer) = (1f, _crescer);
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None)) if (go != null) Object.DestroyImmediate(go);
    }

    private static MineiroAliadoController Criar(string prefab = Elfo) =>
        Object.Instantiate(AssetDatabase.LoadAssetAtPath<GameObject>(prefab), Vector3.zero, Quaternion.identity).GetComponent<MineiroAliadoController>();

    private static ArvoreDeCorte Plantar(float x)
    {
        var a = new GameObject("Arvore") { transform = { position = new Vector3(x, 0f) } }.AddComponent<ArvoreDeCorte>();
        a.Vestir("Recursos/natural");
        return a;
    }

    private static IEnumerator Ate(System.Func<bool> pronto, float limite, string oQue)
    {
        for (float t = 0f; t < limite && !pronto(); t += Time.deltaTime) yield return null;
        Assert.IsTrue(pronto(), oQue);
    }

    // Volta com a carga nas costas, põe no chão do castelo, e só então o valor entra; a carga fica ali e some.
    private static IEnumerator VerEntrega(MineiroAliadoController m)
    {
        var anim = m.GetComponent<AnimadorCriatura>();
        int antes = OuroManager.Instance.GetOuro() + OuroManager.Instance.Madeira.GetOuro();
        yield return Ate(() => anim.Acao == AcaoCriatura.Carregar, 2f, "anda carregado");
        yield return Ate(() => anim.Acao != AcaoCriatura.Carregar, 15f, "chegou");
        Assert.AreEqual(AcaoCriatura.Largar, anim.Acao, "carrega ate o castelo e larga");
        Assert.Less(Vector2.Distance(m.transform.position, MineiroAliadoController.PortaDoCastelo), 1.5f);
        Assert.AreEqual(antes, OuroManager.Instance.GetOuro() + OuroManager.Instance.Madeira.GetOuro(), "so vale depois de largar");
        yield return Ate(() => m.Carga == 0, 5f, "entregou");
        var carga = Object.FindFirstObjectByType<CorpoCaindo>();
        Assert.IsNotNull(carga, "a carga fica no chao");
        yield return null;
        yield return Ate(() => anim.Acao != AcaoCriatura.Largar && anim.Acao != AcaoCriatura.Carregar, 1f, "sai de maos vazias");
        yield return Ate(() => carga == null, 5f, "a carga some");
    }

    [UnityTest]
    public IEnumerator Should_EnterMine_Vanish_AndBringGold()
    {
        new GameObject("Mina") { transform = { position = new Vector3(5f, 0f) } }.AddComponent<MinaDeOuro>();
        MineiroAliadoController m = Criar();
        int golpes = 0;
        m.OnAtaqueExecutado += () => golpes++;
        Time.timeScale = 4f;
        yield return Ate(() => m.DentroDaMina, 15f, "entrou");
        Assert.AreEqual(0, golpes, "entra direto, sem golpe na porta");
        Assert.IsFalse(m.GetComponent<SpriteRenderer>().enabled, "some na porta");
        Assert.IsTrue(m.GetComponents<Collider2D>().All(c => !c.enabled), "ninguem alcanca");
        ServicoAplicacaoDano.Aplicar(m, m.transform.position, 50, default, false);
        Assert.AreEqual(m.vidaMaxima, m.GetVidaAtual(), "la dentro nao leva dano");
        Assert.AreEqual(0, OuroManager.Instance.GetOuro());

        yield return Ate(() => !m.DentroDaMina, 10f, "saiu");
        Assert.IsTrue(m.GetComponent<SpriteRenderer>().enabled);
        int carga = m.Carga;
        Assert.That(carga, Is.InRange(1, 10));
        yield return VerEntrega(m);
        Assert.AreEqual(carga, OuroManager.Instance.GetOuro());
        Assert.AreEqual(ColetaRegras.MadeiraInicial, OuroManager.Instance.Madeira.GetOuro());
        yield return Ate(() => m.DentroDaMina, 15f, "volta para outra viagem");
    }

    [UnityTest]
    public IEnumerator Should_WalkAroundMine_AndEnterFromFront([Values(0f, 5f, -5f)] float lado)
    {
        // Ele nasce atrás do morro: o caminho reto passaria por cima da pedra.
        var mina = new GameObject("Mina") { transform = { position = new Vector3(lado, -8f) } }.AddComponent<MinaDeOuro>();
        MineiroAliadoController m = Criar();
        m.transform.position = new Vector3(0f, -1f);
        Time.timeScale = 4f;
        for (float t = 0f; t < 25f && !m.DentroDaMina; t += Time.deltaTime)
        {
            Assert.IsFalse(mina.Pedra.Contains(m.transform.position), "pisou na pedra em " + m.transform.position);
            yield return null;
        }
        Assert.IsTrue(m.DentroDaMina, "entrou");
        Assert.LessOrEqual(m.transform.position.y, mina.Porta.y + 0.3f, "entrou pela frente");
        yield return Ate(() => !m.DentroDaMina, 10f, "saiu");
        while (m.Carga > 0 && Vector2.Distance(m.transform.position, MineiroAliadoController.PortaDoCastelo) > 1.5f)
        {
            Assert.IsFalse(mina.Pedra.Contains(m.transform.position), "na volta pisou na pedra em " + m.transform.position);
            yield return null;
        }
    }

    [UnityTest]
    public IEnumerator Should_LeaveMine_Drop_AndDance_WhenMatchEnds()
    {
        new GameObject("Mina") { transform = { position = new Vector3(3f, 0f) } }.AddComponent<MinaDeOuro>();
        MineiroAliadoController m = Criar();
        Time.timeScale = 4f;
        yield return Ate(() => m.DentroDaMina, 15f, "entrou");
        m.Festejar();
        yield return null;
        Assert.IsFalse(m.DentroDaMina);
        Assert.IsTrue(m.GetComponent<SpriteRenderer>().enabled, "aparece para a festa");
        Vector3 onde = m.transform.position;
        yield return new WaitForSeconds(12f);
        Assert.AreEqual(AcaoCriatura.Dancar, m.GetComponent<AnimadorCriatura>().Acao);
        Assert.Less(Vector2.Distance(onde, m.transform.position), 0.1f, "nao volta a trabalhar");
        Assert.AreEqual(0, OuroManager.Instance.GetOuro());
    }

    [UnityTest]
    public IEnumerator Should_FellTree_BringWood_AndGrowAgain()
    {
        ArvoreDeCorte.TempoParaCrescer = 6f;
        ArvoreDeCorte arvore = Plantar(6f);
        Sprite emPe = arvore.GetComponent<SpriteRenderer>().sprite;
        MineiroAliadoController m = Criar(Lenhador);
        Time.timeScale = 4f;
        yield return Ate(() => !arvore.EmPe, 25f, "caiu");
        yield return Ate(() => m.Carga > 0, 10f, "pegou a lenha");
        Assert.AreEqual("toco", arvore.GetComponent<SpriteRenderer>().sprite.name);
        int carga = m.Carga;
        yield return VerEntrega(m);
        Assert.AreEqual(ColetaRegras.MadeiraInicial + carga, OuroManager.Instance.Madeira.GetOuro());
        Assert.AreEqual(0, OuroManager.Instance.GetOuro());
        yield return Ate(() => arvore.EmPe, 10f, "cresceu de novo");
        Assert.AreEqual(emPe, arvore.GetComponent<SpriteRenderer>().sprite);
    }

    [UnityTest]
    public IEnumerator Should_NotShareTree_AndFreeIt_WhenWorkerDies()
    {
        ArvoreDeCorte perto = Plantar(4f), longe = Plantar(12f);
        MineiroAliadoController a = Criar(Lenhador), b = Criar(Lenhador);
        yield return null;
        yield return null;
        yield return null;
        Assert.IsFalse(perto.Livre);
        Assert.IsFalse(longe.Livre);
        Object.Destroy(a.gameObject);
        Object.Destroy(b.gameObject);
        yield return null;
        Assert.IsTrue(perto.Livre && longe.Livre, "a arvore de quem morreu volta a ficar livre");
    }
}
#endif
