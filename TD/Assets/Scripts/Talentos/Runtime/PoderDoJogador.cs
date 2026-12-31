using System.Collections;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Os poderes que o jogador usa na batalha. Cada uso cria um destes, que faz o serviço e some.</summary>
public class PoderDoJogador : MonoBehaviour
{
    public const int Bombas = 7, DanoDaBomba = 45, MaximoNoTunel = 8;
    public const float RaioDaChuva = 3f, RaioDaBomba = 2.2f, Queda = .6f, EntreBombas = .16f, AlturaDaQueda = 11f;
    public const float RaioDaGosma = 2.65f, TempoDaGosma = 8f, RitmoNaGosma = .5f;
    public const float PressaDoGrito = .4f, TempoDoGrito = 8f, RaioDoTunel = 4f;
    private const int PorCimaDeTudo = 4000;

    /// <summary>O que o jogador precisa marcar no mapa antes de usar (nada, um ponto ou dois) e quanto tempo espera depois.</summary>
    public class Regra
    {
        public float espera, raio;
        public string[] pede;
        /// <summary>Por que não pode ser aqui, ou null.</summary>
        public System.Func<List<Vector2>, string> recusa = _ => null;
        public System.Action<List<Vector2>> usar;
    }

    private static readonly Dictionary<string, Regra> Todos = new()
    {
        ["gob_p_bombas"] = new Regra { espera = 45f, raio = RaioDaChuva, pede = new[] { "Toque onde as bombas devem cair" }, usar = p => Novo().StartCoroutineDe(x => x.Chover(p[0])) },
        ["gob_p_gosma"] = new Regra { espera = 40f, raio = RaioDaGosma, pede = new[] { "Toque onde a gosma deve ficar" }, usar = p => AreaDeEfeito.Criar(TipoArea.Gosma, p[0], RaioDaGosma, TempoDaGosma) },
        ["gob_p_grito"] = new Regra { espera = 50f, pede = new string[0], recusa = _ => Tropas().Any() ? null : "Você não tem tropas no mapa", usar = _ => Gritar() },
        ["gob_p_tunel"] = new Regra
        {
            espera = 30f, raio = RaioDoTunel, pede = new[] { "Toque nas tropas que vão entrar no túnel", "Toque onde elas devem sair" },
            recusa = p => p.Count == 1 ? No(p[0]).Any() ? null : "Não tem tropa aí" : PatrulhaUnidade.PodeFicar(p[1]) ? null : "A tropa não consegue ficar aí",
            usar = p => Novo().StartCoroutineDe(x => x.Cavar(p[0], p[1]))
        }
    };

    public static Regra De(string id) => Todos.TryGetValue(id, out Regra r) ? r : null;

    private static PoderDoJogador Novo() => new GameObject("Poder").AddComponent<PoderDoJogador>();
    private void StartCoroutineDe(System.Func<PoderDoJogador, IEnumerator> qual) => StartCoroutine(qual(this));

    private static IEnumerable<PatrulhaUnidade> Tropas() =>
        FindObjectsByType<PatrulhaUnidade>(FindObjectsSortMode.None).Where(t => t.TryGetComponent(out UnidadeController u) && u.EstaVivo && u.faccao == Faccao.Jogador && u is not MineiroAliadoController);

    private static PatrulhaUnidade[] No(Vector2 onde) =>
        Tropas().OrderBy(t => Longe(t.transform.position, onde)).TakeWhile(t => Longe(t.transform.position, onde) <= RaioDoTunel).Take(MaximoNoTunel).ToArray();

    private static float Longe(Vector2 a, Vector2 b) => new Vector2(a.x - b.x, (a.y - b.y) * 2f).magnitude;

    /// <summary>Pontos espalhados no círculo deitado no chão; o primeiro é o meio.</summary>
    private static Vector2 Espalhado(Vector2 meio, float raio, int i, int total)
    {
        float volta = i * 2.4f, longe = raio * Mathf.Sqrt(i / Mathf.Max(1f, total - 1f));
        return meio + new Vector2(Mathf.Cos(volta), Mathf.Sin(volta) / 2f) * longe;
    }

    private IEnumerator Chover(Vector2 meio)
    {
        for (int i = 0; i < Bombas; i++)
        {
            StartCoroutine(Cair(Espalhado(meio, RaioDaChuva - .8f, i, Bombas)));
            yield return new WaitForSeconds(EntreBombas);
        }
        yield return new WaitForSeconds(Queda + .5f);
        Destroy(gameObject);
    }

    private IEnumerator Cair(Vector2 onde)
    {
        if (EfeitoVisual.Tocar("luzdentro", onde, 1f, -1, Queda) is EfeitoVisual sombra) sombra.Pintar(new Color(0f, 0f, 0f, .4f), .35f);
        EfeitoVisual bomba = EfeitoVisual.Tocar("bomba", onde + Vector2.up * AlturaDaQueda, 9f, PorCimaDeTudo, Queda + 1f);
        for (float t = 0f; t < Queda; t += Time.deltaTime)
        {
            if (bomba != null) bomba.transform.position = onde + Vector2.up * (AlturaDaQueda * (1f - t / Queda * (t / Queda)));
            yield return null;
        }
        if (bomba != null) Destroy(bomba.gameObject);
        if (EfeitoVisual.Tocar("fogo", onde, 16f, 24) is EfeitoVisual fogo) fogo.Pintar(Color.white, 1.4f);
        TiroDeTorre.MarcarChao(onde, new Color(1f, .7f, .2f), 1f, .8f);
        TremorDaCamera.Tremer();
        foreach (UnidadeController u in Combinacoes.Vizinhos(onde, RaioDaBomba, Faccao.Inimigo))
            ServicoAplicacaoDano.Aplicar(u, u.transform.position, DanoDaBomba, PedidoDanoFlutuante.Criar(DanoDaBomba, TipoDanoCombate.Fisico), false);
    }

    private static void Gritar()
    {
        var dourado = new Color32(255, 214, 110, 255);
        foreach (PatrulhaUnidade t in Tropas())
        {
            Combinacoes.Avisar(t.GetComponent<UnidadeController>(), "Ao ataque!", dourado);
            if (EfeitoVisual.Tocar("onda", t.transform.position, 10f, -1) is EfeitoVisual onda) onda.Pintar(dourado, .7f);
            EstadoDaUnidade.De(t.GetComponent<UnidadeController>()).Enfurecer(1f, TempoDoGrito, 1f + PressaDoGrito);
            EfeitoVisual.Tocar("grito", t.transform.position, 8f, -1, 1.2f);
        }
    }

    private IEnumerator Cavar(Vector2 entrada, Vector2 saida)
    {
        PatrulhaUnidade[] vao = No(entrada);
        float aberto = 1.4f + .15f * vao.Length;
        foreach (Vector2 boca in new[] { entrada, saida })
        {
            EfeitoVisual.Tocar("poeira", boca, 8f, 60);
            EfeitoVisual.Tocar("tunel", boca, 1f, 1, aberto);
        }
        yield return new WaitForSeconds(.5f);
        for (int i = 0; i < vao.Length; i++)
        {
            if (vao[i] == null || !vao[i].GetComponent<UnidadeController>().EstaVivo) continue;
            Vector2 lugar = Espalhado(saida + Vector2.down * .5f, 2.2f, i, MaximoNoTunel);
            if (!PatrulhaUnidade.PodeFicar(lugar)) lugar = saida;
            EfeitoVisual.Tocar("poeira", vao[i].transform.position, 12f, 20);
            vao[i].transform.position = lugar;
            vao[i].GetComponent<Rigidbody2D>().position = lugar;
            vao[i].Ordenar(lugar);
            EfeitoVisual.Tocar("poeira", lugar, 12f, 20);
            yield return new WaitForSeconds(.15f);
        }
        Destroy(gameObject);
    }
}
