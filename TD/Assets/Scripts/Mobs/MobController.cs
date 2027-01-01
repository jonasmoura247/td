using System.Collections;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>
/// Base de todos os mobs inimigos do mundo (não-Goblins).
/// Garante facção Inimigo, multiplicador de dano configurável e
/// ponto de extensão para comportamentos únicos por criatura.
/// </summary>
public class MobController : UnidadeController
{
    private const float NovaTentativa = 0.25f;

    [Header("Configurações do Mob")]
    [SerializeField] protected float multiplicadorDano = 1f;

    [Tooltip("Veneno ou fogo que esta criatura passa.")]
    [SerializeField] protected DefinicaoDanoPorTempoSO mal;

    [Tooltip("Quem esta criatura chama para a estrada.")]
    [SerializeField] protected GameObject servo;

    protected int bonusDanoFixo = 0;
    private bool _intocavel;
    private int _roubado;
    protected int Roubado => _roubado;
    private float _proximaHabilidade;
    private bool _usando; // a runa do Silêncio já foi sorteada para este uso

    /// <summary>Chance (0 a 1) de a habilidade acontecer em cada oportunidade.</summary>
    [System.NonSerialized] public float chance = 1f;

    protected bool Sorte() => Random.value < chance && (_usando || !Calou());

    // A runa do Silêncio: a habilidade ia sair e falha.
    private bool Calou()
    {
        if (!RunaEstadoInimigo.Saiu(this, TipoEfeitoRuna.Calar)) return false;
        Combinacoes.Avisar(this, "Falhou!", Cinza);
        return true;
    }

    /// <summary>Segundos entre dois usos da habilidade.</summary>
    protected virtual float Recarga => 0f;

    /// <summary>Usa a habilidade. Falso se não havia em quem usar: tenta de novo logo.</summary>
    protected virtual bool UsarHabilidade() => false;

    protected Faccao OutroLado => faccao == Faccao.Inimigo ? Faccao.Jogador : Faccao.Inimigo;

    protected static WaveManager Ondas => FindFirstObjectByType<WaveManager>();

    /// <param name="vaiReto">Vai direto ao castelo, por cima da água e fora da estrada.</param>
    protected void Ser(int vida, int dano, float velocidade, bool vaiReto = false)
    {
        (vidaMaxima, danoBase, movimento.velocidade) = (vida, dano, velocidade);
        if (vaiReto) gameObject.AddComponent<ComportamentoVoador>();
    }

    public override bool Defender() => _intocavel;

    protected override void Morrer()
    {
        if (estaVivo && _roubado > 0 && OuroManager.Instance != null)
        {
            OuroManager.Instance.SetOuro(OuroManager.Instance.GetOuro() + _roubado);
            Combinacoes.Avisar(this, "+" + _roubado + " de volta", Dourado);
        }
        base.Morrer();
    }

    protected override void Awake()
    {
        faccao = Faccao.Inimigo;
        base.Awake();
    }

    protected virtual void Update()
    {
        if (Recarga > 0f && estaVivo) TentarHabilidade();
    }

    protected bool TentarHabilidade()
    {
        if (Time.time < _proximaHabilidade) return false;
        _usando = true;
        bool usou = Calou() || UsarHabilidade();
        _usando = false;
        _proximaHabilidade = Time.time + (usou ? Recarga : NovaTentativa);
        return usou;
    }

    public virtual int GetDanoFinal()
    {
        return Mathf.RoundToInt(danoBase * multiplicadorDano) + bonusDanoFixo;
    }

    public override int GetDanoAtaque() => AplicarModificadoresTalentosDano(GetDanoFinal());

    /// <summary>Quantos da mesma espécie estão por perto, sem contar este.</summary>
    protected int Bando(float raio) => Combinacoes.Vizinhos(transform.position, raio, faccao).Count(u => u != this && u.GetType() == GetType());

    protected static readonly Color Dourado = new Color32(255, 214, 90, 255), Gelo = new Color32(170, 230, 255, 255), Fogo = new Color32(255, 140, 50, 255),
        Roxo = new Color32(206, 130, 255, 255), Verde = new Color32(160, 230, 90, 255), Cinza = new Color32(214, 220, 230, 255);

    /// <summary>As tropas do outro lado em volta desta criatura.</summary>
    protected List<UnidadeController> EmVolta(float raio) => Combinacoes.Vizinhos(transform.position, raio, OutroLado);

    /// <summary>A tropa mais perto. Mercenário e mineiro não contam.</summary>
    protected UnidadeController TropaPerto(float raio) => EmVolta(raio)
        .Where(u => u is not (HeroiPirataController or MineiroAliadoController) && !EstadoDaUnidade.Invisivel(u))
        .OrderBy(u => Vector2.Distance(u.transform.position, transform.position)).FirstOrDefault();

    /// <summary>A tropa vira estátua: não anda, não luta e não se mexe. Falso se ainda descansa do último feitiço.</summary>
    protected static bool Petrificar(UnidadeController u, float segundos, Color cor, string aviso)
    {
        if (!EstadoDaUnidade.De(u).Atordoar(segundos, "estatua")) return false; // sem marca: o corpo todo já mostra
        CorpoDiferente.De(u)?.VirarEstatua(cor, segundos);
        if (u.TryGetComponent(out AnimadorCriatura animador)) animador.Travar(segundos);
        EfeitoVisual.Tocar("poeira", u.transform.position, 14f, 2)?.Pintar(cor);
        Combinacoes.Avisar(u, aviso, cor);
        return true;
    }

    /// <summary>Traz o servo desta criatura, seguindo a mesma estrada. Só com uma onda no mapa.</summary>
    protected UnidadeController Chamar(Vector3 onde, float forca) => Ondas.Reforcar(this, onde, forca, 1f, servo);

    protected List<UnidadeController> Aliados(float raio)
    {
        List<UnidadeController> l = Combinacoes.Vizinhos(transform.position, raio, faccao);
        l.Remove(this);
        return l;
    }

    /// <summary>Aro que cresce no chão, com a palavra em cima.</summary>
    protected void Onda(Color cor, string aviso, float escala = 1f)
    {
        EfeitoVisual.Tocar("onda", transform.position, 14f, -1)?.Pintar(cor, escala);
        Combinacoes.Avisar(this, aviso, cor);
    }

    /// <summary>Passa o veneno ou o fogo desta criatura.</summary>
    protected void Contaminar(UnidadeController u, float forca = 0.5f)
    {
        if (mal != null && u.EstaVivo) ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(mal, forca);
    }

    protected static bool Queima(UnidadeController u) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Queimadura);

    /// <summary>Tira ouro do jogador; volta tudo quando esta criatura morre.</summary>
    protected bool Roubar(int quanto)
    {
        if (faccao == Faccao.Jogador) return false; // do nosso lado, não rouba da gente
        OuroManager cofre = OuroManager.Instance;
        quanto = cofre == null ? 0 : Mathf.Min(quanto, cofre.GetOuro());
        if (quanto <= 0) return false;
        cofre.SetOuro(cofre.GetOuro() - quanto);
        _roubado += quanto;
        Combinacoes.Avisar(this, "-" + quanto + " de ouro!", Dourado);
        return true;
    }

    /// <summary>Corre mais por um tempo.</summary>
    protected IEnumerator Arrancar(float passo, float segundos)
    {
        EstadoDaUnidade.De(this).Passo = passo;
        yield return new WaitForSeconds(segundos);
        EstadoDaUnidade.De(this).Passo = 1f;
    }

    /// <summary>Atravessa a defesa: ninguém segura e, se <paramref name="intocavel"/>, ninguém acerta.</summary>
    protected IEnumerator Passar(float passo, float segundos, bool intocavel = true)
    {
        var ia = GetComponent<SistemaIAUnidade>();
        bool pensava = ia != null && ia.enabled;
        if (pensava) { ia.LimparAlvo(); ia.enabled = false; }
        LayerMask antes = rb.excludeLayers;
        rb.excludeLayers = antes | LayerMask.GetMask("Jogador");
        _intocavel = intocavel;
        yield return Arrancar(passo, segundos);
        _intocavel = false;
        rb.excludeLayers = antes;
        if (pensava) ia.enabled = true;
    }

    /// <summary>Puxa ou empurra uma tropa até um ponto.</summary>
    protected IEnumerator Levar(UnidadeController u, Vector3 ate, float segundos)
    {
        Vector3 de = u.transform.position;
        for (float t = 0f; t < segundos && u != null && u.EstaVivo; t += Time.deltaTime)
        {
            u.transform.position = Vector3.Lerp(de, ate, t / segundos);
            yield return null;
        }
    }

    /// <summary>Empurra para longe desta criatura.</summary>
    protected void Empurrar(UnidadeController u, float distancia)
    {
        Vector3 d = u.transform.position - transform.position;
        StartCoroutine(Levar(u, u.transform.position + (d.sqrMagnitude > 0.01f ? d.normalized : Vector3.right) * distancia, 0.25f));
    }

    /// <summary>Pula (ou vai por baixo da terra, com altura 0) até a tropa e bate na chegada.</summary>
    protected IEnumerator Saltar(UnidadeController alvo, float altura, float tempoNoAr, float vezes, bool some = false)
    {
        var ia = GetComponent<SistemaIAUnidade>();
        bool pensava = ia != null && ia.enabled;
        if (ia != null) ia.enabled = false;
        rb.simulated = false; // no ar não esbarra em nada
        if (some) GetComponent<SpriteRenderer>().enabled = false;
        else NotificarAtaque();
        Vector3 saida = transform.position, chegada = saida;
        for (float t = 0f; t < tempoNoAr && estaVivo; t += Time.deltaTime)
        {
            float u = t / tempoNoAr;
            if (alvo != null) chegada = alvo.transform.position + (saida - alvo.transform.position).normalized;
            transform.position = Vector3.Lerp(saida, chegada, u) + Vector3.up * (altura * 4f * u * (1f - u));
            yield return null;
        }
        if (!estaVivo) yield break;
        transform.position = chegada;
        rb.simulated = true;
        if (some) { GetComponent<SpriteRenderer>().enabled = true; NotificarAtaque(); }
        if (ia != null) ia.enabled = pensava;
        EfeitoVisual.Tocar("poeira", chegada, 14f, 2);
        Descer();
        if (alvo != null && alvo.EstaVivo) Ferir(alvo, vezes: vezes);
    }

    protected TorreController TorreParaEnfeiticar(float raio) => TorresParaEnfeiticar(raio).FirstOrDefault();

    /// <summary>As torres em volta que podem ser enfeitiçadas agora, da mais perto para a mais longe.</summary>
    protected IEnumerable<TorreController> TorresParaEnfeiticar(float raio) =>
        FindObjectsByType<TorreController>(FindObjectsSortMode.None)
            .Where(t => t.PodeEnfeiticar && Vector2.Distance(t.transform.position, transform.position) <= raio)
            .OrderBy(t => Vector2.Distance(t.transform.position, transform.position));

    /// <summary>Joga um efeito até o alvo e avisa quando chega.</summary>
    protected IEnumerator Jogar(string efeito, Transform alvo, float altura, float segundos, System.Action chegou)
    {
        EfeitoVisual voando = EfeitoVisual.Tocar(efeito, transform.position + Vector3.up, 10f, 140, segundos + 0.1f);
        Vector3 saida = transform.position + Vector3.up * 1.4f;
        for (float t = 0f; t < segundos; t += Time.deltaTime)
        {
            if (alvo == null) break;
            if (voando != null) voando.transform.position = Vector3.Lerp(saida, alvo.position + Vector3.up * altura, t / segundos);
            yield return null;
        }
        if (voando != null) Destroy(voando.gameObject);
        if (alvo != null) chegou();
    }
}
