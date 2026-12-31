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
    public const int QuantosReforcos = 3, Rajadas = 5, FlechasPorRajada = 6, DanoDaRajada = 10;
    public const float TempoDosReforcos = 20f, RaioDasFlechas = 3.2f, EntreRajadas = .35f, QuedaDaFlecha = .35f;
    public const float RaioDaCura = 4.5f, ParteDaCura = .50f, TempoDoMuro = 8f;
    private const float LongeDaEstrada = 2.5f, MeiaLarguraDoMuro = 2.4f, BeiraDoMuro = 1.4f, FrenteDoMuro = 1.8f, FilaDoMuro = 6f;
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
        },

        ["hum_p_reforcos"] = new Regra { espera = 45f, raio = 2f, pede = new[] { "Toque onde os guerreiros devem chegar" }, recusa = p => PatrulhaUnidade.PodeFicar(p[0]) ? null : "A tropa não consegue ficar aí", usar = p => Novo().StartCoroutineDe(x => x.Reforcar(p[0])) },
        ["hum_p_flechas"] = new Regra { espera = 40f, raio = RaioDasFlechas, pede = new[] { "Toque onde as flechas devem cair" }, usar = p => Novo().StartCoroutineDe(x => x.Flechar(p[0])) },
        ["hum_p_cura"] = new Regra { espera = 45f, raio = RaioDaCura, pede = new[] { "Toque nas tropas que devem se curar" }, recusa = p => Feridas(p[0]).Any() ? null : "Não tem tropa ferida aí", usar = p => Curar(p[0]) },
        ["hum_p_muro"] = new Regra { espera = 50f, raio = MeiaLarguraDoMuro, pede = new[] { "Toque na estrada onde o muro deve ficar" }, recusa = p => Estrada(p[0], out _, out _) ? null : "O muro só fica na estrada", usar = p => Novo().StartCoroutineDe(x => x.Barrar(p[0])) }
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

    // ─── Humano ───

    private IEnumerator Reforcar(Vector2 onde)
    {
        DadosSlotConstrucaoUnidade guerreiro = FindObjectsByType<ControladorHUDColocacaoUnidades>(FindObjectsInactive.Include, FindObjectsSortMode.None)
            .SelectMany(c => c.Definicoes).FirstOrDefault(d => d.prefabUnidade != null && d.prefabUnidade.GetComponent<HumanoGuerreiro>() != null);
        var vieram = new List<UnidadeController>();
        for (int i = 0; guerreiro != null && i < QuantosReforcos; i++)
        {
            Vector2 lugar = onde + new Vector2((i - 1) * 1.4f, i == 1 ? -.5f : 0f);
            if (!PatrulhaUnidade.PodeFicar(lugar)) lugar = onde;
            GameObject prefab = guerreiro.ObterPrefabAleatorio(out bool feminino);
            vieram.Add(ServicoColocacaoUnidade.Nascer(UnidadesManager.Instancia, prefab, guerreiro.ObterNomeInstancia(prefab, feminino), lugar));
            EfeitoVisual.Tocar("poeira", lugar, 12f, 20);
        }
        yield return new WaitForSeconds(TempoDosReforcos);
        foreach (UnidadeController u in vieram.Where(u => u != null && u.EstaVivo))
        {
            EfeitoVisual.Tocar("poeira", u.transform.position, 12f, 20);
            Destroy(u.gameObject);
        }
        Destroy(gameObject);
    }

    private IEnumerator Flechar(Vector2 meio)
    {
        for (int r = 0; r < Rajadas; r++)
        {
            for (int i = 0; i < FlechasPorRajada; i++)
            {
                float volta = Random.value * 2f * Mathf.PI, longe = Mathf.Sqrt(Random.value) * RaioDasFlechas;
                StartCoroutine(CairFlecha(meio + new Vector2(Mathf.Cos(volta), Mathf.Sin(volta) / 2f) * longe, Random.value * EntreRajadas));
            }
            yield return new WaitForSeconds(EntreRajadas);
            foreach (UnidadeController u in Combinacoes.Vizinhos(meio, RaioDasFlechas, Faccao.Inimigo))
                ServicoAplicacaoDano.Aplicar(u, u.transform.position, DanoDaRajada, PedidoDanoFlutuante.Criar(DanoDaRajada, TipoDanoCombate.Fisico), false, tiro: true);
        }
        yield return new WaitForSeconds(EntreRajadas + QuedaDaFlecha);
        Destroy(gameObject);
    }

    private IEnumerator CairFlecha(Vector2 onde, float espera)
    {
        yield return new WaitForSeconds(espera);
        EfeitoVisual flecha = EfeitoVisual.Tocar("flecha", onde + Vector2.up * AlturaDaQueda, 1f, PorCimaDeTudo, QuedaDaFlecha + .1f);
        for (float t = 0f; t < QuedaDaFlecha; t += Time.deltaTime)
        {
            if (flecha != null) flecha.transform.position = onde + Vector2.up * (AlturaDaQueda * (1f - t / QuedaDaFlecha));
            yield return null;
        }
        if (flecha != null) Destroy(flecha.gameObject);
        EfeitoVisual.Tocar("flecha", onde, 1f, 1, 1.2f); // fica cravada
    }

    private static IEnumerable<UnidadeController> Feridas(Vector2 onde) => Combinacoes.Vizinhos(onde, RaioDaCura, Faccao.Jogador).Where(u => u.GetVidaAtual() < u.vidaMaxima);

    private static void Curar(Vector2 onde)
    {
        var verde = new Color32(120, 224, 96, 255);
        if (EfeitoVisual.Tocar("onda", onde, 9f, -1) is EfeitoVisual onda) onda.Pintar(verde, 1.8f);
        foreach (UnidadeController u in Feridas(onde).ToArray())
        {
            int cura = Mathf.Min(u.vidaMaxima - u.GetVidaAtual(), Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * ParteDaCura * HabilidadeDoJogador.ForcaDaCura)));
            u.CurarVida(cura);
            TextoDanoFlutuante.Criar(u.transform.position + Vector3.up * 2.6f, "+" + cura, verde, 40, 1.2f);
            if (EfeitoVisual.Tocar("cura", u.transform.position, 1f, 140, 1.1f, 0f, u.transform) is EfeitoVisual cruz) cruz.Desvio = Vector3.up * 2.2f;
        }
    }

    /// <summary>O ponto da estrada mais perto dali e para onde ela vai.</summary>
    private static bool Estrada(Vector2 p, out Vector2 centro, out Vector2 rumo)
    {
        (centro, rumo) = (p, Vector2.zero);
        float menor = LongeDaEstrada;
        var ondas = FindFirstObjectByType<WaveManager>(FindObjectsInactive.Include);
        if (ondas == null || ondas.Rotas == null) return false;
        foreach (Transform rota in ondas.Rotas)
            for (int i = 1; i < rota.childCount; i++)
            {
                Vector2 a = rota.GetChild(i - 1).position, ab = (Vector2)rota.GetChild(i).position - a;
                Vector2 q = a + ab * Mathf.Clamp01(Vector2.Dot(p - a, ab) / Mathf.Max(.0001f, ab.sqrMagnitude));
                if (Vector2.Distance(p, q) >= menor) continue;
                (menor, centro, rumo) = (Vector2.Distance(p, q), q, ab.normalized);
            }
        return rumo != Vector2.zero;
    }

    /// <summary>Segura quem anda pelo chão e chega pela frente. Voador passa por cima e chefe derruba.</summary>
    private IEnumerator Barrar(Vector2 onde)
    {
        Estrada(onde, out Vector2 centro, out Vector2 rumo);
        var lado = new Vector2(-rumo.y, rumo.x);
        var escudos = new List<EfeitoVisual>();
        for (int i = -1; i <= 1; i++)
        {
            Vector2 lugar = centro + lado * (i * 1.35f);
            EfeitoVisual.Tocar("poeira", lugar, 12f, 20);
            escudos.Add(EfeitoVisual.Tocar("muro", lugar, 1f, 2, TempoDoMuro));
        }
        bool deram = false;
        for (float t = 0f; t < TempoDoMuro && !deram; t += Time.deltaTime)
        {
            foreach (UnidadeController u in Combinacoes.Vizinhos(centro, FilaDoMuro * 2f, Faccao.Inimigo))
            {
                Vector2 d = (Vector2)u.transform.position - centro;
                float frente = Vector2.Dot(d, rumo), beira = Vector2.Dot(d, lado);
                if (u.Voa || frente > 0f || frente < -FilaDoMuro || Mathf.Abs(beira) > MeiaLarguraDoMuro) continue;
                bool encostou = frente >= -FrenteDoMuro;
                if (u.Chefe && encostou) { deram = true; Combinacoes.Avisar(u, "Derrubou o muro!", new Color32(255, 120, 90, 255)); break; }
                EstadoDaUnidade.De(u).Barrar(encostou ? rumo : Vector2.zero, Mathf.Abs(beira) < BeiraDoMuro ? Vector2.zero : lado * Mathf.Sign(beira), .1f);
            }
            yield return null;
        }
        foreach (EfeitoVisual e in escudos.Where(e => e != null))
        {
            EfeitoVisual.Tocar("poeira", e.transform.position, 12f, 20);
            Destroy(e.gameObject);
        }
        Destroy(gameObject);
    }
}
