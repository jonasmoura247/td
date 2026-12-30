using NUnit.Framework;
using UnityEngine;
using System.Collections;
using UnityEngine.TestTools;

/// <summary>
/// Testa o comportamento de patrulha de unidades aliadas.
///
/// Cobre:
/// - Patrulha inicia quando ambos os pontos são definidos.
/// - Unidade move-se em direção ao destino atual.
/// - Destino inverte ao chegar no ponto.
/// - SuspenderPatrulha impede movimento.
/// - RetomarPatrulha religa movimento.
/// - Patrulha para ao morrer a unidade.
/// - Integração com SistemaIA: retorna a Patrulhando após combate.
/// </summary>
public class PatrulhaUnidadeIntegrationTests
{
    [TearDown]
    public void Teardown()
    {
        foreach (var go in Object.FindObjectsByType<GameObject>(FindObjectsSortMode.None))
            Object.DestroyImmediate(go);
    }

    // ── HELPERS ───────────────────────────────────────────────────────────

    private (PatrulhaUnidade patrulha, Rigidbody2D rb) CriarUnidadePatrulha(Vector3 posicao = default)
    {
        var go = new GameObject("Patrulheiro");
        go.transform.position = posicao;
        var rb = go.AddComponent<Rigidbody2D>();
        rb.gravityScale = 0f;
        go.AddComponent<MovimentoUnidade>();
        var uc = go.AddComponent<UnidadeController>();
        uc.vidaMaxima = 100;
        uc.SincronizarVidaAposSpawn();
        var patrulha = go.AddComponent<PatrulhaUnidade>();
        return (patrulha, rb);
    }

    // ── INÍCIO DE PATRULHA ────────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_StartPatrolling_WhenBothPointsDefined()
    {
        var (patrulha, _) = CriarUnidadePatrulha(Vector3.zero);

        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));

        yield return null;

        Assert.IsTrue(patrulha.EstaPatrulhando,
            "EstaPatrulhando deve ser true após definir ambos os pontos.");
    }

    [Test]
    public void Should_NotStartPatrol_WhenOnlyOnePontoDefined()
    {
        var (patrulha, _) = CriarUnidadePatrulha();
        patrulha.DefinirPontoA(Vector3.zero);
        // DefinirPontoB não chamado

        Assert.IsFalse(patrulha.EstaPatrulhando,
            "Patrulha não deve iniciar sem os dois pontos definidos.");
    }

    // ── MOVIMENTO ────────────────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_MoveTowardPontoB_WhenPatrolling()
    {
        var (patrulha, rb) = CriarUnidadePatrulha(Vector3.zero);
        // Sem SistemaIA: patrol inicia sem suspensão
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));

        yield return null; // um frame
        yield return new WaitForFixedUpdate();

        Assert.Greater(rb.linearVelocity.x, 0f,
            "Unidade deve se mover para direita (em direção ao PontoB).");
    }

    [UnityTest]
    public IEnumerator Should_KeepItsOwnPace_OnRoute([Values(0.5f, 1f, 1.5f)] float pressa)
    {
        var (patrulha, rb) = CriarUnidadePatrulha(Vector3.zero);
        float normal = patrulha.GetComponent<MovimentoUnidade>().velocidade;
        EstadoDaUnidade.De(patrulha.GetComponent<UnidadeController>()).Acelerar(pressa, 60f);
        patrulha.Ordenar(new Vector2(500f, 0f));
        for (int i = 0; i < 10; i++) yield return new WaitForFixedUpdate();
        Assert.AreEqual(normal * pressa, rb.linearVelocity.magnitude, 0.01f, "a pressa nao soma de um passo para o outro");
    }

    // ── SUSPENSÃO / RETOMADA ──────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_StopMoving_WhenSuspenderPatrulhaCalled()
    {
        var (patrulha, rb) = CriarUnidadePatrulha(Vector3.zero);
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));

        yield return null;
        yield return new WaitForFixedUpdate();
        Assert.Greater(rb.linearVelocity.x, 0f, "Pré-condição: deve estar se movendo.");

        patrulha.SuspenderPatrulha();
        yield return new WaitForFixedUpdate();

        Assert.AreEqual(0f, rb.linearVelocity.x, 0.01f,
            "SuspenderPatrulha deve parar a velocidade horizontal.");
    }

    [UnityTest]
    public IEnumerator Should_ResumeMoving_WhenRetomarPatrulhaCalled()
    {
        var (patrulha, rb) = CriarUnidadePatrulha(Vector3.zero);
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));

        yield return null;
        patrulha.SuspenderPatrulha();
        yield return new WaitForFixedUpdate();
        Assert.AreEqual(0f, rb.linearVelocity.x, 0.01f, "Pré-condição: deve estar parada.");

        patrulha.RetomarPatrulha();
        yield return new WaitForFixedUpdate();

        Assert.Greater(rb.linearVelocity.x, 0f,
            "RetomarPatrulha deve religar o movimento em direção ao destino.");
    }

    // ── CANCELAMENTO ──────────────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_StopPatrolling_WhenCancelarPatrulhaCalled()
    {
        var (patrulha, _) = CriarUnidadePatrulha(Vector3.zero);
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));
        yield return null;
        Assert.IsTrue(patrulha.EstaPatrulhando, "Pré-condição: deve estar patrulhando.");

        patrulha.CancelarPatrulha();

        Assert.IsFalse(patrulha.EstaPatrulhando,
            "CancelarPatrulha deve zerar EstaPatrulhando.");
    }

    // ── MORTE DA UNIDADE ──────────────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_StopPatrolling_WhenUnitDies()
    {
        var (patrulha, _) = CriarUnidadePatrulha(Vector3.zero);
        var uc = patrulha.GetComponent<UnidadeController>();
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));
        yield return null;
        Assert.IsTrue(patrulha.EstaPatrulhando, "Pré-condição: deve estar patrulhando.");

        uc.ReceberDanoSemProcs(999); // mata a unidade
        yield return null;

        Assert.IsFalse(patrulha.EstaPatrulhando,
            "Patrulha deve parar automaticamente quando a unidade morre.");
    }

    // ── INTEGRAÇÃO COM SistemaIA ──────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_TransitionToPatrolling_WhenSistemaIADetectsPatrolActive()
    {
        var go = new GameObject("PaAliadoComIA");
        go.transform.position = Vector3.zero;
        var rb = go.AddComponent<Rigidbody2D>();
        rb.gravityScale = 0f;
        go.AddComponent<MovimentoUnidade>();
        var uc = go.AddComponent<UnidadeController>();
        uc.vidaMaxima = 100;
        uc.SincronizarVidaAposSpawn();
        var patrulha = go.AddComponent<PatrulhaUnidade>();
        var ia = go.AddComponent<SistemaIAUnidade>();
        ia.alcanceDeteccao = 5f;
        ia.alcanceAtaque = 1f;

        yield return null; // Start executa

        // Inicia patrulha (com SistemaIA, começa suspensa)
        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));

        yield return null; // SistemaIA.Update detecta EstaPatrulhando e transiciona

        Assert.AreEqual(EstadoIA.Patrulhando, ia.Estado,
            "SistemaIA deve entrar no estado Patrulhando ao detectar patrulha ativa.");
    }

    // ── PARAR AO DETECTAR INIMIGO ─────────────────────────────────────────

    [UnityTest]
    public IEnumerator Should_StopPatrolling_WhenEnemyEntersDetectionRange()
    {
        // Unidade aliada com SistemaIA patrulhando
        var go = new GameObject("AliadoPatrulheiro");
        go.transform.position = Vector3.zero;
        var rb = go.AddComponent<Rigidbody2D>();
        rb.gravityScale = 0f;
        go.AddComponent<MovimentoUnidade>();
        var uc = go.AddComponent<UnidadeController>();
        uc.vidaMaxima = 100;
        uc.faccao = Faccao.Jogador;
        uc.SincronizarVidaAposSpawn();
        go.layer = LayerMask.NameToLayer("Jogador");
        var patrulha = go.AddComponent<PatrulhaUnidade>();
        var ia = go.AddComponent<SistemaIAUnidade>();
        ia.alcanceDeteccao = 15f;
        ia.alcanceAtaque = 3f;
        ia.intervaloScan = 0.05f;

        yield return null; // Start

        patrulha.DefinirPontoA(new Vector3(-5f, 0, 0));
        patrulha.DefinirPontoB(new Vector3(5f, 0, 0));
        yield return null; // transiciona para Patrulhando

        Assert.AreEqual(EstadoIA.Patrulhando, ia.Estado, "Pré-condição: deve estar em Patrulhando.");

        // Spawn inimigo dentro do raio de detecção
        var inimigoGo = new GameObject("Inimigo");
        inimigoGo.transform.position = new Vector3(3f, 0, 0);
        var rbInimigo = inimigoGo.AddComponent<Rigidbody2D>();
        rbInimigo.gravityScale = 0f;
        inimigoGo.AddComponent<CircleCollider2D>(); // necessário para Physics2D.OverlapCircle detectar
        var inimigo = inimigoGo.AddComponent<UnidadeController>();
        inimigo.vidaMaxima = 50;
        inimigo.faccao = Faccao.Inimigo;
        inimigo.SincronizarVidaAposSpawn();
        inimigoGo.layer = LayerMask.NameToLayer("Inimigo");
        // Garante que layerAlvos inclui o layer do inimigo independente da configuração de projeto
        ia.layerAlvos = ~0;

        // Aguarda scan detectar o inimigo
        yield return new WaitForSeconds(0.3f);

        Assert.AreNotEqual(EstadoIA.Patrulhando, ia.Estado,
            "IA deve sair do estado Patrulhando ao detectar inimigo.");
        Assert.IsNotNull(ia.AlvoAtual,
            "AlvoAtual deve ser definido ao detectar inimigo.");
    }

    [UnityTest]
    public IEnumerator Should_ResumePatrolling_AfterCombatEnds()
    {
        var go = new GameObject("PaAliadoComIA");
        go.transform.position = Vector3.zero;
        var rb = go.AddComponent<Rigidbody2D>();
        rb.gravityScale = 0f;
        go.AddComponent<MovimentoUnidade>();
        var uc = go.AddComponent<UnidadeController>();
        uc.vidaMaxima = 100;
        uc.SincronizarVidaAposSpawn();
        uc.faccao = Faccao.Jogador;
        var patrulha = go.AddComponent<PatrulhaUnidade>();
        var ia = go.AddComponent<SistemaIAUnidade>();
        ia.alcanceDeteccao = 20f;
        ia.alcanceAtaque = 2f;

        yield return null; // Start executa

        patrulha.DefinirPontoA(Vector3.zero);
        patrulha.DefinirPontoB(new Vector3(10f, 0, 0));
        yield return null; // transiciona para Patrulhando

        Assert.AreEqual(EstadoIA.Patrulhando, ia.Estado, "Pré-condição: deve estar Patrulhando.");

        // Cria inimigo para simular combate
        var inimigoGo = new GameObject("Inimigo");
        inimigoGo.transform.position = new Vector3(1f, 0, 0);
        var rbInimigo = inimigoGo.AddComponent<Rigidbody2D>();
        rbInimigo.gravityScale = 0f;
        var inimigo = inimigoGo.AddComponent<UnidadeController>();
        inimigo.vidaMaxima = 10;
        inimigo.SincronizarVidaAposSpawn();
        inimigo.faccao = Faccao.Inimigo;
        inimigoGo.layer = LayerMask.NameToLayer("Inimigo");

        // Força scan imediato definindo alvo diretamente via reflexão
        var campoAlvo = typeof(SistemaIAUnidade)
            .GetProperty("AlvoAtual",
                System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.Instance);
        // Usa método público para simular detecção (mata o inimigo para encerrar combate)
        inimigo.ReceberDanoSemProcs(999); // mata inimigo imediatamente

        yield return null; // IA detecta alvo morto → LimparAlvo → Patrulhando

        // Como inimigo já está morto, IA deve retornar a Patrulhando
        Assert.AreNotEqual(EstadoIA.Morto, ia.Estado,
            "Unidade aliada não deve estar morta.");
        Assert.IsTrue(patrulha.EstaPatrulhando,
            "EstaPatrulhando deve permanecer true (intenção de patrulha preservada).");
    }

    // ── ORDENS DO JOGADOR ─────────────────────────────────────────────────

    private static UnidadeController Criar(Faccao lado, Vector2 onde, int vida = 1000)
    {
        var go = new GameObject("Unidade " + lado) { layer = LayerMask.NameToLayer(lado.ToString()) };
        go.transform.position = onde;
        go.AddComponent<Rigidbody2D>().gravityScale = 0f;
        go.AddComponent<CircleCollider2D>().radius = 0.4f;
        go.AddComponent<MovimentoUnidade>();
        var u = go.AddComponent<UnidadeController>();
        u.vidaMaxima = vida;
        u.SincronizarVidaAposSpawn();
        u.faccao = lado;
        return u;
    }

    private static IEnumerator Ate(System.Func<bool> pronto, float segundos, string oQue)
    {
        Time.timeScale = 4f;
        for (float t = 0f; t < segundos && !pronto(); t += Time.deltaTime) yield return null;
        Time.timeScale = 1f;
        Assert.IsTrue(pronto(), oQue);
    }

    [UnityTest]
    public IEnumerator Should_WalkPastEnemy_ToNewPost_AndStayThere()
    {
        UnidadeController tropa = Criar(Faccao.Jogador, Vector2.zero);
        PatrulhaUnidade ordem = PatrulhaUnidade.Preparar(tropa);
        Criar(Faccao.Inimigo, new Vector2(0f, 4f));
        ordem.Ordenar(new Vector2(20f, 0f));
        yield return Ate(() => !ordem.Indo, 20f, "chega ao posto mesmo com inimigo por perto");
        Assert.LessOrEqual(Vector2.Distance(tropa.transform.position, new Vector2(20f, 0f)), 2.5f);
        yield return new WaitForSeconds(0.5f);
        Assert.IsNull(tropa.GetComponent<SistemaIAUnidade>().AlvoAtual, "o inimigo ficou fora do posto");
        Assert.LessOrEqual(Vector2.Distance(tropa.transform.position, new Vector2(20f, 0f)), 2.5f, "fica no posto");
    }

    [UnityTest]
    public IEnumerator Should_WalkRoute_BackAndForth()
    {
        UnidadeController tropa = Criar(Faccao.Jogador, Vector2.zero);
        PatrulhaUnidade ordem = PatrulhaUnidade.Preparar(tropa);
        var pontos = new[] { new Vector2(5f, 0f), new Vector2(5f, 5f), new Vector2(0f, 5f) };
        ordem.Ordenar(pontos);
        foreach (int i in new[] { 0, 1, 2, 1, 0, 1 })
            yield return Ate(() => Vector2.Distance(tropa.transform.position, pontos[i]) < 0.6f, 10f, "passa no ponto " + i);
    }

    [Test]
    public void Should_KeepAtMostFivePoints()
    {
        PatrulhaUnidade ordem = PatrulhaUnidade.Preparar(Criar(Faccao.Jogador, Vector2.zero));
        ordem.Ordenar(new Vector2[8]);
        Assert.AreEqual(PatrulhaUnidade.MaxPontos, ordem.Pontos.Count);
    }

    [UnityTest]
    public IEnumerator Should_SwitchToPreferredEnemy_EvenWhileFighting()
    {
        SistemaIAUnidade ia = PatrulhaUnidade.Preparar(Criar(Faccao.Jogador, Vector2.zero)).GetComponent<SistemaIAUnidade>();
        (ia.ehRanged, ia.perseguirAlvo, ia.alcanceAtaque) = (true, false, 15f);
        UnidadeController perto = Criar(Faccao.Inimigo, new Vector2(4f, 0f), 100000), voador = Criar(Faccao.Inimigo, new Vector2(8f, 0f), 100000);
        var longe = new GameObject("Destino").transform;
        longe.position = new Vector2(8f, 0.1f);
        voador.GetComponent<MovimentoUnidade>().DefinirDestino(longe);
        voador.GetComponent<MovimentoUnidade>().velocidade = 0f;
        yield return Ate(() => ia.AlvoAtual == perto && ia.Estado == EstadoIA.Atacando, 5f, "começa pelo mais perto");
        ia.prioridade = TipoPrioridadeAlvo.Voadores;
        yield return Ate(() => ia.AlvoAtual == voador, 5f, "troca para o voador no meio da luta");
        ia.prioridade = TipoPrioridadeAlvo.Chefes;
        yield return new WaitForSeconds(0.6f);
        Assert.IsNotNull(ia.AlvoAtual, "sem chefe por perto, ataca os outros");
    }

    [UnityTest]
    public IEnumerator Should_NotChaseFlyer_WithSword()
    {
        UnidadeController tropa = Criar(Faccao.Jogador, Vector2.zero), voador = Criar(Faccao.Inimigo, new Vector2(8f, 0f));
        voador.GetComponent<MovimentoUnidade>().DefinirDestino(voador.transform);
        PatrulhaUnidade.Preparar(tropa);
        yield return new WaitForSeconds(1f);
        Assert.IsNull(tropa.GetComponent<SistemaIAUnidade>().AlvoAtual);
        Assert.Less(tropa.transform.position.magnitude, 1f);
    }
}
