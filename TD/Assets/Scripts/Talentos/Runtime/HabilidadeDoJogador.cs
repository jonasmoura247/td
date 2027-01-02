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

    // Elfo
    public const float PressaDaLeveza = .15f, ChanceDeCurva = .20f, ChanceDeBrisa = .15f, DanoDeLonge = .40f, DanoPerdidoNaTempestade = .30f;
    public const float SeivaPorSegundo = .02f, ParteDoEspinho = .30f, TorreMaisCara = .20f;
    public const float ChanceDeEsquiva = .15f, DanoPelasCostas = .50f, ChanceDeMarca = .20f, DanoNoMarcado = .25f, TempoDaMarca = 5f, ChanceDeSumir = .30f, TempoSumido = 4f, VidaPerdidaNoFantasma = .50f;
    public const float Longe = 10f, RaioDaSeiva = 6f;
    private const float RaioDaCurva = 6f, ForcaDaBrisa = 1.8f;

    // Anão
    public const float ParteDaCarga = .50f, DanoDePerto = .40f, PressaDaRecarga = .20f, ParteDoTiroPesado = .50f, AlcancePerdidoNoPesado = .25f;
    public const float MenosComAco = .15f, FeiticoMaisCurto = .50f, DescontoDaMelhoria = .20f, ChanceDeResistir = .25f, ChanceDeMartelada = .20f, TempoDaMartelada = 1.2f;
    public const float OuroDaPicareta = .25f, PressaDoCarrinho = .25f, ChanceDeVeio = .15f, ChanceDeGole = .10f, CuraDoGole = .10f, DanoDoGole = .25f, TempoDoGole = 5f, DanoPorCem = .05f, MaximoDaFebre = .50f, TudoMaisCaro = .20f;
    public const float Perto = 5f;
    public const int TirosComOleo = 5;
    private const float RaioDoTiro = 2.4f;

    private static readonly Color Dourado = new Color32(255, 214, 110, 255), Claro = new Color32(236, 236, 220, 255), Folha = new Color32(150, 226, 110, 255);

    /// <summary>Os testes fixam a sorte aqui; null = sorteio de verdade.</summary>
    public static float? SorteFixa;

    public static bool Tem(string id) => PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados?.talentos?.nosDesbloqueados is { } nos && nos.Contains(id);
    internal static bool Sorte(float chance) => (SorteFixa ?? Random.value) < chance;
    private static bool Fraco(UnidadeController u) => u.GetVidaAtual() <= u.vidaMaxima * PoucaVida;

    // ─── Compra ───

    public static int CustoDaTropa(int custo) => Mathf.RoundToInt(custo * (Tem("gob_bando") ? 1f - Desconto : 1f) * Febre);

    public static int CustoDaTorre(int custo) => Mathf.RoundToInt(custo * (Tem("elf_desperta") ? 1f + TorreMaisCara : 1f) * ReliquiaDoJogador.PrecoDaObra * Febre);

    public static int CustoDeMelhorar(int custo) => Mathf.RoundToInt(custo * (Tem("ana_desconto") ? 1f - DescontoDaMelhoria : 1f) * Febre);

    private static float Febre => Tem("ana_febre") ? 1f + TudoMaisCaro : 1f;

    /// <summary>Quantas tropas vêm em uma compra.</summary>
    public static int PorCompra() => ((Tem("gob_horda") ? 2 : 1) + (Tem("gob_mais_um") && Sorte(ChanceMaisUm) ? 1 : 0)) * (ReliquiaDoJogador.EmDupla() ? 2 : 1);

    public static float ParteDaVenda(float normal) => Tem("gob_sucata") ? VendaComSucata : normal;

    // ─── Tropas ───

    public static void AoNascer(UnidadeController u)
    {
        if (Tem("gob_correria")) EstadoDaUnidade.De(u).Passo = 1f + Correria;
        if (Tem("gob_horda") && u is not MineiroAliadoController) u.vidaMaxima = Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * (1f - VidaPerdidaNaHorda)));
        if (Tem("hum_parede") && u is HumanoGuerreiro) EstadoDaUnidade.De(u).Passo = 1f - PassoPerdidoNaParede;
        if (Tem("elf_fantasma") && u is ElfoAssassino)
        {
            u.vidaMaxima = Mathf.Max(1, Mathf.RoundToInt(u.vidaMaxima * (1f - VidaPerdidaNoFantasma)));
            EstadoDaUnidade.De(u).VirarFantasma();
        }
        if (Tem("ana_carrinho") && u is MineiroAliadoController { Fazendo: MineiroAliadoController.Trabalho.Ouro }) EstadoDaUnidade.De(u).Passo = 1f + PressaDoCarrinho;
        if (Tem("elf_seiva") && !u.TryGetComponent(out RegeneracaoVida _))
        {
            var seiva = u.gameObject.AddComponent<RegeneracaoVida>();
            (seiva.vidaPorSegundo, seiva.soPertoDeArvore) = (u.vidaMaxima * SeivaPorSegundo, true);
        }
        if (Tem("hum_bencao") && !u.TryGetComponent(out RegeneracaoVida _)) u.gameObject.AddComponent<RegeneracaoVida>().vidaPorSegundo = u.vidaMaxima * CuraPorSegundo * ForcaDaCura;
        ReliquiaDoJogador.AoNascer(u);
    }

    public static float Dano(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador) return ReliquiaDoJogador.DanoDoInimigo(u);
        if (Tem("gob_empurra")) return ReliquiaDoJogador.DanoDaTropa * (1f + DanoPorPerto * Mathf.Min(MaximoPerto, Combinacoes.Vizinhos(u.transform.position, RaioDoBando, Faccao.Jogador).Count(v => v != u)));
        return ReliquiaDoJogador.DanoDaTropa * (Tem("ana_febre") && OuroManager.Instance != null ? 1f + Mathf.Min(MaximoDaFebre, OuroManager.Instance.GetOuro() / 100 * DanoPorCem) : 1f);
    }

    /// <summary>Verdadeiro se a tropa escapou deste golpe.</summary>
    public static bool Escapou(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador) return false;
        bool fugiu = Tem("gob_fuga") && Fraco(u) && Sorte(ChanceDeFugir), esquivou = Tem("elf_passo") && Sorte(ChanceDeEsquiva) || ReliquiaDoJogador.Escapou(u) || Sorte(ItensDeHeroi.ChanceDeDesviar(u));
        if (!fugiu && !esquivou) return false;
        Combinacoes.Avisar(u, fugiu ? "Escapou!" : "Esquivou!", Claro);
        return true;
    }

    // ─── Golpes ───

    /// <summary>O dano de um golpe ou tiro, visto quem bate e quem leva.</summary>
    public static int DanoDoGolpe(UnidadeController autor, UnidadeController alvo, int dano, out bool critico)
    {
        critico = false;
        if (autor == null || alvo == null || autor.faccao == alvo.faccao) return dano;
        float vezes = 1f, distancia = Vector2.Distance(autor.transform.position, alvo.transform.position);
        if (autor.faccao == Faccao.Jogador)
        {
            if (Tem("hum_luz") && MortoVivo(alvo)) vezes += DanoDaLuz;
            if (Tem("hum_coragem") && autor is not HeroiPirataController && Combinacoes.Vizinhos(autor.transform.position, RaioDaCoragem, Faccao.Jogador).Any(v => v is HeroiPirataController)) vezes += DanoDaCoragem;
            vezes += ReliquiaDoJogador.DanoDoGolpe(autor, alvo);
            if (autor is HumanoArqueiroController)
            {
                critico = Tem("hum_mira") && Sorte(ChanceDeMira);
                if (critico) vezes *= Tem("hum_elite") ? CriticoDaElite : autor.multiplicadorCritico;
                if (Tem("hum_ponta")) vezes *= Furar(alvo);
            }
            if (autor is ElfoAssassino)
            {
                if (Tem("elf_emboscada") && !DeFrente(alvo, autor)) vezes += DanoPelasCostas;
                if (Tem("elf_aguia") && distancia >= Longe) vezes += DanoDeLonge;
                if (Tem("elf_tempestade")) vezes *= 1f - DanoPerdidoNaTempestade;
            }
            if (autor is AnaoBucaneiro && Tem("ana_chumbo") && distancia <= Perto) vezes += DanoDePerto;
            if (!critico && ReliquiaDoJogador.Critico()) (critico, vezes) = (true, vezes * autor.multiplicadorCritico);
        }
        else if (Tem("ana_aco")) vezes = 1f - MenosComAco;
        else if (alvo is HumanoGuerreiro)
        {
            if (Tem("hum_escudo") && DeFrente(alvo, autor)) vezes *= 1f - MenosDeFrente;
            if (Tem("hum_lado")) vezes *= 1f - ArmaduraPorIrmao * Mathf.Min(MaximoDeIrmaos, Combinacoes.Vizinhos(alvo.transform.position, RaioDosIrmaos, Faccao.Jogador).Count(v => v != alvo && v is HumanoGuerreiro));
            if (Tem("hum_parede") && Parado(alvo)) vezes *= 1f - MenosParado;
        }
        if (alvo.faccao == Faccao.Jogador) vezes *= ReliquiaDoJogador.DanoNa(alvo);
        vezes *= ItensDeHeroi.NoGolpe(autor, alvo);
        return vezes == 1f ? dano : Mathf.Max(1, Mathf.RoundToInt(dano * vezes));
    }

    public static bool MortoVivo(UnidadeController u) => u is MobEsqueleto or MobZumbie or MobMumia or MobFarao or MobCorpoSeco or MobFantasma or MobEspirito or MobSemCabeca or MobLich;

    internal static bool Parado(UnidadeController u) => !u.TryGetComponent(out Rigidbody2D rb) || rb.linearVelocity.magnitude < QuaseParado;

    /// <summary>Sem animação não há costas: conta como de frente.</summary>
    internal static bool DeFrente(UnidadeController alvo, UnidadeController autor)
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

    /// <summary>A flecha dupla, o eco da magia e a aljava do mercenário.</summary>
    public static bool RepeteOTiro(UnidadeController u) => u.faccao == Faccao.Jogador &&
        (u is HumanoArqueiroController && Tem("hum_dupla") && Sorte(ChanceDeDupla) || u is HumanoFeiticeiraController && Tem("hum_eco") && Sorte(ChanceDeEco) || Sorte(ItensDeHeroi.ChanceDeOutraFlecha(u)));

    /// <summary>O inimigo que leva a flecha curva, ou null.</summary>
    public static Transform OutroAlvo(UnidadeController u, Transform alvo)
    {
        if (u.faccao != Faccao.Jogador || u is not ElfoAssassino || !Tem("elf_curva") || !Sorte(ChanceDeCurva)) return null;
        UnidadeController outro = Combinacoes.Vizinhos(alvo.position, RaioDaCurva, Faccao.Inimigo).Where(v => v.transform != alvo).OrderBy(v => Vector2.Distance(v.transform.position, alvo.position)).FirstOrDefault();
        return outro != null ? outro.transform : null;
    }

    /// <summary>Depois que o golpe ou tiro de uma tropa pega, tenha ou não matado.</summary>
    public static void AoPegar(UnidadeController autor, UnidadeController alvo)
    {
        if (autor.faccao == Faccao.Inimigo && alvo.faccao == Faccao.Jogador)
        {
            ReliquiaDoJogador.AoApanhar(alvo, autor);
            ItensDeHeroi.AoApanhar(alvo, autor);
        }
        if (autor.faccao != Faccao.Jogador || alvo.faccao == Faccao.Jogador) return;
        ItensDeHeroi.AoPegar(autor, alvo);
        ReliquiaDoJogador.AoBater(autor, alvo);
        if (Tem("ana_pesado") && autor is AnaoBucaneiro) Estourar(alvo, Mathf.Max(1, Mathf.RoundToInt(autor.GetDanoAtaque() * ParteDoTiroPesado)));
        if (Tem("ana_cerveja") && autor.EstaVivo && Sorte(ChanceDeGole))
        {
            autor.CurarVida(Mathf.Max(1, Mathf.RoundToInt(autor.vidaMaxima * CuraDoGole)));
            EstadoDaUnidade.De(autor).Enfurecer(1f + DanoDoGole, TempoDoGole);
            Combinacoes.Avisar(autor, "Um gole!", Dourado);
        }
        if (!alvo.EstaVivo)
        {
            if (autor.EstaVivo && RunaEstadoInimigo.Saiu(alvo, TipoEfeitoRuna.CurarQuemMata)) autor.CurarVida(Mathf.CeilToInt(autor.vidaMaxima * RunaEstadoInimigo.Valor(alvo, TipoEfeitoRuna.CurarQuemMata)));
            if (!Tem("elf_sumico") || !autor.EstaVivo || !Sorte(ChanceDeSumir)) return;
            EstadoDaUnidade.De(autor).Sumir(TempoSumido);
            Combinacoes.Avisar(autor, "Sumiu!", Claro);
            return;
        }
        if (Tem("elf_marca") && Sorte(ChanceDeMarca)) EstadoDaUnidade.De(alvo).Marcar(TempoDaMarca);
        if (Tem("elf_brisa") && !alvo.Chefe && Sorte(ChanceDeBrisa)) EstadoDaUnidade.De(alvo).Empurrar(alvo.transform.position - autor.transform.position, ForcaDaBrisa);
        if (Tem("ana_martelada") && autor is AnaoGuerreiro && Sorte(ChanceDeMartelada) && EstadoDaUnidade.De(alvo).Atordoar(TempoDaMartelada)) Combinacoes.Avisar(alvo, "Atordoou!", Dourado);
        ReliquiaDoJogador.AoPegar(autor, alvo);
    }

    /// <summary>Uma explosão pequena: fere quem está em volta do alvo.</summary>
    internal static void Estourar(UnidadeController alvo, int dano)
    {
        if (EfeitoVisual.Tocar("fogo", alvo.transform.position, 18f, 24) is EfeitoVisual fogo) fogo.Pintar(Color.white, .7f);
        foreach (UnidadeController v in Combinacoes.Vizinhos(alvo.transform.position, RaioDoTiro, Faccao.Inimigo))
            if (v != alvo) Combinacoes.Ferir(v, dano, ElementosDaUnidade.Fogo);
    }

    /// <summary>Quem bate de perto em uma tropa com espinhos se fere.</summary>
    public static void Espinhar(UnidadeController alvo, UnidadeController autor, int dano)
    {
        float parte = (Tem("elf_espinhos") ? ParteDoEspinho : 0f) + ReliquiaDoJogador.ParteDevolvida;
        if (alvo.faccao != Faccao.Jogador || parte == 0f || !autor.EstaVivo || autor.AtacaDeLonge || Vector2.Distance(alvo.transform.position, autor.transform.position) > RaioDosIrmaos) return;
        Combinacoes.Ferir(autor, Mathf.Max(1, Mathf.RoundToInt(dano * parte)), Folha);
    }

    public static float AlcanceDoAnao(UnidadeController u) => u is AnaoBucaneiro && u.faccao == Faccao.Jogador && Tem("ana_pesado") ? 1f - AlcancePerdidoNoPesado : 1f;

    public static float AlcanceDoArqueiro => Tem("hum_corda") ? 1f + CordaMaior : 1f;

    public static float Ritmo(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador) return 1f;
        float uivo = ReliquiaDoJogador.Ritmo(u);
        if (Tem("elf_leveza")) return uivo * (1f + PressaDaLeveza);
        if (u is AnaoBucaneiro && Tem("ana_recarga")) return uivo * (1f + PressaDaRecarga);
        return u is HumanoArqueiroController && Tem("hum_elite") ? uivo * (1f - RitmoPerdidoNaElite) : uivo;
    }

    /// <summary>Quanto mais perto o guerreiro parece para o inimigo que escolhe em quem bater.</summary>
    public static float Atracao(UnidadeController alvo) => alvo.faccao == Faccao.Jogador && alvo is HumanoGuerreiro && Tem("hum_segura") ? Chamado : 0f;

    // ─── Vida ───

    public static int VidaDoCastelo(int vida) => Mathf.RoundToInt(vida * (Tem("hum_pedra") ? 1f + CasteloMaior : 1f) * ReliquiaDoJogador.VidaDoCastelo);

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

    // ─── Torres ───

    /// <summary>Até que nível esta torre sobe. Com a Obra-prima, uma passa do limite e as outras param antes.</summary>
    public static int NivelMaximo(TorreController torre)
    {
        if (!Tem("ana_obra")) return TorreEconomia.NivelMaximo;
        bool jaTem = TorresManager.Instancia != null && TorresManager.Instancia.TorresRegistadas.Any(t => t != null && t != torre && !t.Provisoria && t.Nivel >= TorreEconomia.NivelMaximo);
        return jaTem ? TorreEconomia.NivelMaximo - 1 : TorreEconomia.NivelObraPrima;
    }

    public static float TempoDoFeitico => Tem("ana_reparo") ? 1f - FeiticoMaisCurto : 1f;

    public static bool TorreResistiu() => Tem("ana_reforco") && Sorte(ChanceDeResistir) || ReliquiaDoJogador.FeiticoFalhou();

    /// <summary>O canhão com carga extra fere quem está em volta com esta parte do dano.</summary>
    public static float CargaDoCanhao => Tem("ana_carga") ? ParteDaCarga : 0f;

    /// <summary>O óleo que veio da mina sai nos próximos tiros.</summary>
    public static void NoTiroDeTorre(UnidadeController alvo)
    {
        ReliquiaDoJogador.NoTiroDeTorre(alvo);
        TorresManager torres = TorresManager.Instancia;
        if (torres == null || torres.TirosComOleo <= 0 || !alvo.EstaVivo) return;
        torres.TirosComOleo--;
        ElementosDaUnidade.De(alvo).Aplicar(Elemento.Oleo);
    }

    public static int CopiasNoTornado(int normal) => Tem("elf_tempestade") ? normal * 2 : normal;

    // ─── Inimigos ───

    public static float DanoPorTempo(UnidadeController u, TipoEfeitoStatusDot tipo) =>
        u.faccao != Faccao.Inimigo ? 1f : tipo == TipoEfeitoStatusDot.Queimadura ? Tem("gob_pavio") ? 1f + FogoMaisForte : 1f : Tem("gob_tudo_explode") ? 1f - VenenoMaisFraco : 1f;

    public static int DuracaoDoVeneno(UnidadeController u, int ticks) => u.faccao == Faccao.Inimigo ? Mathf.RoundToInt(ticks * (Tem("gob_gosma") ? 1f + VenenoMaisLongo : 1f) * ReliquiaDoJogador.TempoDoVeneno) : ticks;

    public static float TamanhoDaExplosao => Tem("gob_estouro") ? 1f + ExplosaoMaior : 1f;

    /// <summary>Depois de um golpe: o inimigo quase sem vida pode ir embora.</summary>
    public static void AoFerir(UnidadeController u)
    {
        if (u.EstaVivo && u.faccao == Faccao.Inimigo) ReliquiaDoJogador.AoFerir(u);
        if (!u.EstaVivo || u.faccao != Faccao.Inimigo || u.Chefe || u.Voa || !Tem("gob_suborno") || !Fraco(u) || u.TryGetComponent(out Desistente _) || !u.TryGetComponent(out MovimentoUnidade m) || m.TotalPontosNaRota == 0 || !Sorte(ChanceDeSuborno)) return;
        u.gameObject.AddComponent<Desistente>();
        Combinacoes.Avisar(u, "Desistiu!", Dourado);
    }

    public static void AoMorrer(UnidadeController u)
    {
        ReliquiaDoJogador.AoMorrer(u);
        if (u.faccao == Faccao.Inimigo)
        {
            BestiarioDanoEcoRuna.AoMorrer(u);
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
        ouro = ReliquiaDoJogador.OuroPorMorte(ouro);
        if (ouro > 0) ouro += ItensDeHeroi.OuroAMais;
        return Tem("gob_mao_leve") && Sorte(ChanceMaoLeve) ? ouro * 2 : ouro;
    }

    /// <summary>O Saqueador não ganha ouro da mina entre uma onda e outra.</summary>
    public static int OuroDaMina(int ouro)
    {
        if (Tem("gob_saqueador") && Object.FindFirstObjectByType<WaveManager>() is { OndaAtiva: false }) return 0;
        return Mathf.RoundToInt(ouro * (Tem("ana_picareta") ? 1f + OuroDaPicareta : 1f) * ReliquiaDoJogador.OuroDaMina) * (Tem("ana_veio") && Sorte(ChanceDeVeio) ? 2 : 1);
    }

    public static void AoEntregarOuro()
    {
        if (Tem("ana_oleo") && TorresManager.Instancia != null) TorresManager.Instancia.TirosComOleo += TirosComOleo;
    }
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
