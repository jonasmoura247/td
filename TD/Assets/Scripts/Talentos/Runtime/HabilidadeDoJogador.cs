using System.Linq;
using UnityEngine;

/// <summary>As habilidades aprendidas que mudam regras da partida. As que são só "chance por golpe" vêm do banco, em <see cref="UnidadeModificadores"/>.</summary>
public static class HabilidadeDoJogador
{
    // Goblin
    public const float Desconto = .08f, DanoPorPerto = .05f, Correria = .15f, ChanceMaisUm = .10f, PressaDaRaiva = .30f, TempoDaRaiva = 5f, VidaPerdidaNaHorda = .40f;
    public const float VenenoMaisLongo = .50f, FogoMaisForte = .50f, ExplosaoMaior = .35f, VenenoMaisFraco = .40f;
    public const float ChanceMaoLeve = .10f, VendaComSucata = .85f, ChanceDeFugir = .35f, ChanceDeSuborno = .10f, PoucaVida = .30f;
    public const int MaximoPerto = 5;
    private const float RaioDoBando = 4f, RaioDaRaiva = 8f;

    // Humano
    public const float MenosDeFrente = .25f, ArmaduraPorIrmao = .08f, CasteloMaior = .25f, Chamado = 4f, ChanceDeRevide = .20f, MenosParado = .50f, PassoPerdidoNaParede = .30f;
    public const float ChanceDeMira = .15f, CordaMaior = .20f, ArmaduraFurada = .50f, ChanceDeDupla = .20f, CriticoDaElite = 3f, RitmoPerdidoNaElite = .25f;
    public const float CuraPorSegundo = .01f, DanoDaLuz = .40f, ChanceDeEco = .20f, DanoDaCoragem = .25f, ChanceDeMilagre = .25f, CuraPerdidaNoMilagre = .50f;
    public const int MaximoDeIrmaos = 3;
    private const float RaioDosIrmaos = 4f, RaioDaCoragem = 6f, QuaseParado = .5f;

    private static readonly Color Dourado = new Color32(255, 214, 110, 255), Claro = new Color32(236, 236, 220, 255);

    /// <summary>Os testes fixam a sorte aqui; null = sorteio de verdade.</summary>
    public static float? SorteFixa;

    public static bool Tem(string id) => PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados?.talentos?.nosDesbloqueados is { } nos && nos.Contains(id);
    private static bool Sorte(float chance) => (SorteFixa ?? Random.value) < chance;
    private static bool Fraco(UnidadeController u) => u.GetVidaAtual() <= u.vidaMaxima * PoucaVida;

    // ─── Compra ───

    public static int CustoDaTropa(int custo) => Tem("gob_bando") ? Mathf.RoundToInt(custo * (1f - Desconto)) : custo;

    /// <summary>Quantas tropas vêm em uma compra.</summary>
    public static int PorCompra() => (Tem("gob_horda") ? 2 : 1) + (Tem("gob_mais_um") && Sorte(ChanceMaisUm) ? 1 : 0);

    public static float ParteDaVenda(float normal) => Tem("gob_sucata") ? VendaComSucata : normal;

    // ─── Tropas ───

    public static void AoNascer(UnidadeController u)
    {
        if (Tem("gob_correria")) EstadoDaUnidade.De(u).Passo = 1f + Correria;
        if (Tem("gob_horda") && u is not MineiroAliadoController) u.vidaMaxima = Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * (1f - VidaPerdidaNaHorda)));
        if (Tem("hum_parede") && u is HumanoGuerreiro) EstadoDaUnidade.De(u).Passo = 1f - PassoPerdidoNaParede;
        if (Tem("hum_bencao") && !u.TryGetComponent(out RegeneracaoVida _)) u.gameObject.AddComponent<RegeneracaoVida>().vidaPorSegundo = u.vidaMaxima * CuraPorSegundo * ForcaDaCura;
    }

    public static float Dano(UnidadeController u) =>
        u.faccao == Faccao.Jogador && Tem("gob_empurra") ? 1f + DanoPorPerto * Mathf.Min(MaximoPerto, Combinacoes.Vizinhos(u.transform.position, RaioDoBando, Faccao.Jogador).Count(v => v != u)) : 1f;

    /// <summary>Verdadeiro se a tropa escapou deste golpe.</summary>
    public static bool Escapou(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador || !Tem("gob_fuga") || !Fraco(u) || !Sorte(ChanceDeFugir)) return false;
        Combinacoes.Avisar(u, "Escapou!", Claro);
        return true;
    }

    // ─── Golpes ───

    /// <summary>O dano de um golpe ou tiro, visto quem bate e quem leva.</summary>
    public static int DanoDoGolpe(UnidadeController autor, UnidadeController alvo, int dano, out bool critico)
    {
        critico = false;
        if (autor == null || alvo == null || autor.faccao == alvo.faccao) return dano;
        float vezes = 1f;
        if (autor.faccao == Faccao.Jogador)
        {
            if (Tem("hum_luz") && MortoVivo(alvo)) vezes += DanoDaLuz;
            if (Tem("hum_coragem") && autor is not HeroiPirataController && Combinacoes.Vizinhos(autor.transform.position, RaioDaCoragem, Faccao.Jogador).Any(v => v is HeroiPirataController)) vezes += DanoDaCoragem;
            if (autor is HumanoArqueiroController)
            {
                critico = Tem("hum_mira") && Sorte(ChanceDeMira);
                if (critico) vezes *= Tem("hum_elite") ? CriticoDaElite : autor.multiplicadorCritico;
                if (Tem("hum_ponta")) vezes *= Furar(alvo);
            }
        }
        else if (alvo is HumanoGuerreiro)
        {
            if (Tem("hum_escudo") && DeFrente(alvo, autor)) vezes *= 1f - MenosDeFrente;
            if (Tem("hum_lado")) vezes *= 1f - ArmaduraPorIrmao * Mathf.Min(MaximoDeIrmaos, Combinacoes.Vizinhos(alvo.transform.position, RaioDosIrmaos, Faccao.Jogador).Count(v => v != alvo && v is HumanoGuerreiro));
            if (Tem("hum_parede") && Parado(alvo)) vezes *= 1f - MenosParado;
        }
        return vezes == 1f ? dano : Mathf.Max(1, Mathf.RoundToInt(dano * vezes));
    }

    public static bool MortoVivo(UnidadeController u) => u is MobEsqueleto or MobZumbie or MobMumia or MobFarao or MobCorpoSeco or MobFantasma or MobEspirito or MobSemCabeca or MobLich;

    private static bool Parado(UnidadeController u) => !u.TryGetComponent(out Rigidbody2D rb) || rb.linearVelocity.magnitude < QuaseParado;

    /// <summary>Sem animação não há costas: conta como de frente.</summary>
    private static bool DeFrente(UnidadeController alvo, UnidadeController autor)
    {
        if (!alvo.TryGetComponent(out AnimadorCriatura a)) return true;
        int d = Mathf.Abs(DirecaoIsometrica.De(autor.transform.position - alvo.transform.position, a.Direcao) - a.Direcao);
        return Mathf.Min(d, DirecaoIsometrica.Total - d) <= 1;
    }

    /// <summary>Quanto o tiro cresce para a armadura segurar só metade do que seguraria.</summary>
    private static float Furar(UnidadeController alvo)
    {
        if (!alvo.TryGetComponent(out ResistenciaDano r) || r.Rachada || r.resistenciaFisica <= 0f || r.resistenciaFisica >= 1f) return 1f;
        return (1f - r.resistenciaFisica * (1f - ArmaduraFurada)) / (1f - r.resistenciaFisica);
    }

    /// <summary>O guerreiro devolve o golpe de quem bateu de perto?</summary>
    public static bool Revida(UnidadeController alvo, UnidadeController autor) =>
        alvo.faccao == Faccao.Jogador && alvo is HumanoGuerreiro && alvo.EstaVivo && autor.EstaVivo && Tem("hum_revide") &&
        Vector2.Distance(alvo.transform.position, autor.transform.position) <= RaioDosIrmaos && !(autor.AtacaDeLonge) && Sorte(ChanceDeRevide);

    /// <summary>A flecha dupla e o eco da magia.</summary>
    public static bool RepeteOTiro(UnidadeController u) => u.faccao == Faccao.Jogador &&
        (u is HumanoArqueiroController && Tem("hum_dupla") && Sorte(ChanceDeDupla) || u is HumanoFeiticeiraController && Tem("hum_eco") && Sorte(ChanceDeEco));

    public static float AlcanceDoArqueiro => Tem("hum_corda") ? 1f + CordaMaior : 1f;

    public static float Ritmo(UnidadeController u) => u is HumanoArqueiroController && u.faccao == Faccao.Jogador && Tem("hum_elite") ? 1f - RitmoPerdidoNaElite : 1f;

    /// <summary>Quanto mais perto o guerreiro parece para o inimigo que escolhe em quem bater.</summary>
    public static float Atracao(UnidadeController alvo) => alvo.faccao == Faccao.Jogador && alvo is HumanoGuerreiro && Tem("hum_segura") ? Chamado : 0f;

    // ─── Vida ───

    public static int VidaDoCastelo(int vida) => Tem("hum_pedra") ? Mathf.RoundToInt(vida * (1f + CasteloMaior)) : vida;

    /// <summary>O Milagre enfraquece a cura comum.</summary>
    public static float ForcaDaCura => Tem("hum_milagre") ? 1f - CuraPerdidaNoMilagre : 1f;

    /// <summary>Verdadeiro se a tropa que ia cair volta com metade da vida.</summary>
    public static bool Milagre(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador || !Tem("hum_milagre") || !Sorte(ChanceDeMilagre)) return false;
        Combinacoes.Avisar(u, "Milagre!", Dourado);
        if (EfeitoVisual.Tocar("onda", u.transform.position, 10f, -1) is EfeitoVisual onda) onda.Pintar(Dourado, .8f);
        return true;
    }

    // ─── Inimigos ───

    public static float DanoPorTempo(UnidadeController u, TipoEfeitoStatusDot tipo) =>
        u.faccao != Faccao.Inimigo ? 1f : tipo == TipoEfeitoStatusDot.Queimadura ? Tem("gob_pavio") ? 1f + FogoMaisForte : 1f : Tem("gob_tudo_explode") ? 1f - VenenoMaisFraco : 1f;

    public static int DuracaoDoVeneno(UnidadeController u, int ticks) => u.faccao == Faccao.Inimigo && Tem("gob_gosma") ? Mathf.RoundToInt(ticks * (1f + VenenoMaisLongo)) : ticks;

    public static float TamanhoDaExplosao => Tem("gob_estouro") ? 1f + ExplosaoMaior : 1f;

    /// <summary>Depois de um golpe: o inimigo quase sem vida pode ir embora.</summary>
    public static void AoFerir(UnidadeController u)
    {
        if (!u.EstaVivo || u.faccao != Faccao.Inimigo || u.Chefe || u.Voa || !Tem("gob_suborno") || !Fraco(u) || u.TryGetComponent(out Desistente _) || !u.TryGetComponent(out MovimentoUnidade m) || m.TotalPontosNaRota == 0 || !Sorte(ChanceDeSuborno)) return;
        u.gameObject.AddComponent<Desistente>();
        Combinacoes.Avisar(u, "Desistiu!", Dourado);
    }

    public static void AoMorrer(UnidadeController u)
    {
        if (u.faccao == Faccao.Inimigo)
        {
            if (Tem("gob_tudo_explode") && u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Veneno)) Combinacoes.Explodir(u, 1f, "Explodiu!");
        }
        else if (Tem("gob_raiva"))
            foreach (UnidadeController v in Combinacoes.Vizinhos(u.transform.position, RaioDaRaiva, Faccao.Jogador))
                if (v != u && v is not MineiroAliadoController) EstadoDaUnidade.De(v).Enfurecer(1f, TempoDaRaiva, 1f + PressaDaRaiva);
    }

    // ─── Ouro ───

    public static int OuroPorMorte(int ouro)
    {
        if (Tem("gob_saqueador")) ouro *= 2;
        return Tem("gob_mao_leve") && Sorte(ChanceMaoLeve) ? ouro * 2 : ouro;
    }

    /// <summary>O Saqueador não ganha ouro da mina entre uma onda e outra.</summary>
    public static int OuroDaMina(int ouro) => Tem("gob_saqueador") && Object.FindFirstObjectByType<WaveManager>() is { OndaAtiva: false } ? 0 : ouro;
}

/// <summary>Inimigo que aceitou o suborno: larga a luta e volta por onde veio.</summary>
[RequireComponent(typeof(UnidadeController), typeof(MovimentoUnidade))]
public class Desistente : MonoBehaviour
{
    private UnidadeController _unidade;
    private MovimentoUnidade _movimento;
    private SistemaIAUnidade _ia;

    private void Awake()
    {
        (_unidade, _movimento, _ia) = (GetComponent<UnidadeController>(), GetComponent<MovimentoUnidade>(), GetComponent<SistemaIAUnidade>());
        if (_ia != null) _ia.LimparAlvo();
        _movimento.DarMeiaVolta();
    }

    private void Update()
    {
        if (!_unidade.EstaVivo) return;
        // Outro efeito pode ter religado a luta ou parado o passo.
        if (_ia != null) _ia.enabled = false;
        _unidade.enabled = false;
        if (!_movimento.EstaMovimentando()) _movimento.ContinuarMovimento();
        if (_movimento.ChegouAoFim) Destroy(gameObject);
    }
}
