using System;
using System.Linq;
using UnityEngine;
using Object = UnityEngine.Object;

/// <summary>O que cada relíquia que o jogador levou muda na partida. Olho, bússola e carvão têm código próprio.</summary>
public static class ReliquiaDoJogador
{
    // Tenda
    public const int OuroDaMoeda = 40, OuroPorSegundoAntes = 3;
    public const float ChanceDoDado = .10f, DescontoDoMartelo = .10f, PassoDaBota = .15f, AlcanceDaLanterna = .08f, CuraDoCantil = .05f, PressaDaAmpulheta = .15f;
    // Natural
    public const float ChanceDoRato = .15f, ChanceDoOvo = .10f, ChanceDaPresa = .10f, VenenoDoFerrao = .30f, ChanceDaLingua = .05f, ChanceDaPele = .10f, ChanceDaClava = .06f;
    public const float MenosComPenas = .10f, ChanceDoGorro = .08f, DanoDaTrompa = .15f, ChanceDaPegada = .04f, CuraDaSemente = .01f;
    public const int MaximoDeRatos = 5;
    // Gelo
    public const float PressaDoUivo = .10f, ChanceDoSaco = .10f, DanoDaPena = .20f, FrioDaEscama = .15f, MenosComVeu = .10f, ChanceDoMarfim = .15f, ChanceDoCoracao = .05f, ChanceDoAnzol = .06f;
    public const float ForcaDoFrasco = .05f, MaximoDoFrasco = .50f, ParteDoPeitoral = .10f, CasteloDoOsso = .15f;
    public const int TropasDoUivo = 3;

    // Magma
    public const float ChanceDoEspelho = .08f, CuraDoCalice = .06f, DanoDaFaixa = .30f, ChanceDaColeira = .08f, CuraDaAdaga = .15f, ChanceDoNucleo = .12f, ChanceDaFerradura = .08f;
    public const float DanoDaChama = .20f, MenosComCasco = .12f, ChanceDoOlhoDeFogo = .08f;
    public const int AlvosDaColeira = 2, MortesDoVulcao = 25, DanoDoVulcao = 120;
    // Deserto
    public const float ChanceDoCranio = .12f, DanoDoEscaravelho = .20f, DanoDaGarra = .20f, VidaDaGarra = .25f, MenosDoEscorpiao = .15f, CuraDaSagrada = .5f, ChanceDoOlhoDePedra = .04f;
    public const float DanoDoChifre = .04f, VidaDoBoneco = .15f, VidaDoBonecoNoChefe = .03f, BonusDaLampada = .15f, OuroDaLampada = .25f, OuroDaPepita = .15f, MenosDoDente = .20f, TempoDoDente = 8f;
    public const int MaximoDoChifre = 5, MumiasDaMascara = 2;
    // Sombria
    public const float ChanceDoNovelo = .08f, DanoDaVarinha = .20f, MenosDaMao = .10f, TempoDaMao = 3f, ChanceDoChapeu = .12f, ChanceDoPente = .08f, ChanceDoApito = .06f, CriticoDaTorre = 1.5f, ChanceDaAbobora = .10f;
    public const float ChanceDoCaldeirao = .03f, ParteDaAsa = .20f, PressaDaLua = .20f, TempoDaLua = 3f, ChanceDaCaixinha = .04f, ChanceDoLivro = .10f;
    public const int DanoDaAbobora = 40;

    private const float TempoDePedra = 2f, TempoDeSapo = 3f, TempoDoSono = 2f, TempoSemAtaque = 1.5f, TempoNaTeia = 1f, TamanhoDoSapo = .6f, RaioDaAdaga = 6f, RaioDaColeira = 3f, RaioDoNucleo = 5f, RaioDaAbobora = 3f, RaioDoVulcao = 4f;
    private const float TempoDoAliado = 20f, TempoDaClava = 1f, RaioDaClava = 3f, RaioDoLado = 3f, RaioDoUivo = 5f, EmpurraoDaPresa = 1.8f, EmpurraoDoGorro = 4f, PuxaoDoAnzol = 2.5f;
    private static readonly Color Dourado = new Color32(255, 214, 110, 255), Claro = new Color32(236, 236, 220, 255), Verde = new Color32(160, 230, 90, 255),
        Roxo = new Color32(206, 130, 255, 255), Laranja = new Color32(255, 154, 52, 255), Cinza = new Color32(214, 220, 230, 255);

    /// <summary>O inimigo que o jogador marcou com a Trompa.</summary>
    public static UnidadeController Marcado { get; private set; }
    private static EfeitoVisual _marca;
    private static float _ateCurar;

    public static bool Tem(string nome) => PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados?.reliquiasPorSlot is { } postas && Array.IndexOf(postas, "reliquia_" + nome) >= 0;
    private static bool Saiu(string nome, float chance) => Tem(nome) && HabilidadeDoJogador.Sorte(chance);

    // ─── Ouro e compra ───

    public static int OuroInicial => Tem("moeda") ? OuroDaMoeda : 0;
    public static bool TropaDeGraca() => Saiu("dado", ChanceDoDado);
    public static bool EmDupla() => Saiu("ovo", ChanceDoOvo);
    public static float PrecoDaObra => Tem("martelo") ? 1f - DescontoDoMartelo : 1f;
    /// <summary>Ouro por chamar a onda com este tempo ainda sobrando.</summary>
    public static int OuroPorAdiantar(float segundos) => Tem("sino") ? Mathf.CeilToInt(Mathf.Max(0f, segundos) * OuroPorSegundoAntes) : 0;
    public static int OuroPorMorte(int ouro)
    {
        if (Com(BonusDaOnda.Ouro)) ouro = Mathf.CeilToInt(ouro * (1f + OuroDaLampada));
        return ouro > 0 && Saiu("saco", ChanceDoSaco) ? ouro * 2 : ouro;
    }
    public static float OuroDaMina => Tem("pepita") ? 1f + OuroDaPepita : 1f;

    // ─── Números que mudam ───

    public static float AlcanceDaTorre => Tem("lanterna") ? 1f + AlcanceDaLanterna : 1f;
    public static float EsperaDoPoder(float espera) => Tem("ampulheta") ? espera / (1f + PressaDaAmpulheta) : espera;
    public static float VidaDoCastelo => Tem("osso") ? 1f + CasteloDoOsso : 1f;
    public static float TempoDoVeneno => Tem("ferrao") ? 1f + VenenoDoFerrao : 1f;
    public static float PassoNoFrio(UnidadeController u) => u.faccao == Faccao.Inimigo && Tem("escama") ? 1f - FrioDaEscama : 1f;
    public static float AlcanceDe(UnidadeController u) => u.faccao == Faccao.Inimigo && Tem("veu") && u.AtacaDeLonge ? 1f - MenosComVeu : 1f;
    public static float ForcaDoEstilhaco(UnidadeController u) => u.faccao == Faccao.Inimigo && Tem("sopro") ? 2f : 1f;
    public static bool FeiticoFalhou() => Saiu("marfim", ChanceDoMarfim);

    /// <summary>Com o Escudo de penas: quanto a tropa que está ao lado de outra leva.</summary>
    public static float DanoNa(UnidadeController tropa) =>
        (Tem("penas") && Combinacoes.Vizinhos(tropa.transform.position, RaioDoLado, Faccao.Jogador).Any(v => v != tropa) ? 1f - MenosComPenas : 1f) * (Tem("casco") && HabilidadeDoJogador.Parado(tropa) ? 1f - MenosComCasco : 1f);

    /// <summary>Todo dano no inimigo, de onde vier.</summary>
    public static float DanoNoInimigo(UnidadeController u, TipoDanoCombate tipo) => 1f + (u.Voa && Tem("pena") ? DanoDaPena : 0f) + (u == Marcado && Tem("trompa") ? DanoDaTrompa : 0f)
        + (tipo == TipoDanoCombate.Fogo && Tem("chama") ? DanoDaChama : 0f) + (u.GetVidaAtual() < u.vidaMaxima * VidaDaGarra && Tem("garra") ? DanoDaGarra : 0f);

    /// <summary>O que o golpe de uma tropa ganha conforme quem bate e quem leva.</summary>
    public static float DanoDoGolpe(UnidadeController autor, UnidadeController alvo)
    {
        float mais = 0f;
        if (Tem("faixa") && autor.GetVidaAtual() < autor.vidaMaxima * HabilidadeDoJogador.PoucaVida) mais += DanoDaFaixa;
        if (Tem("escaravelho") && !HabilidadeDoJogador.DeFrente(alvo, autor)) mais += DanoDoEscaravelho;
        if (Tem("chifre")) mais += DanoDoChifre * Mathf.Min(MaximoDoChifre, EstadoDaUnidade.De(autor).GolpesSeguidosEm(alvo));
        return mais;
    }

    public static bool Critico() => Saiu("apito", ChanceDoApito);
    public static float DanoDaTropa => Com(BonusDaOnda.Dano) ? 1f + BonusDaLampada : 1f;
    public static float DanoDoInimigo(UnidadeController u) => Tem("escorpiao") && Com(u, TipoEfeitoStatusDot.Veneno) ? 1f - MenosDoEscorpiao : 1f;
    public static float CuraDoInimigo => Tem("sagrada") ? CuraDaSagrada : 1f;
    public static int DanoDoPoder(int dano) => Tem("varinha") ? Mathf.RoundToInt(dano * (1f + DanoDaVarinha)) : dano;
    /// <summary>O inimigo que ataca de longe errou este tiro?</summary>
    public static bool ErrouOTiro(UnidadeController u) => u.faccao == Faccao.Inimigo && u.AtacaDeLonge && Saiu("chapeu", ChanceDoChapeu);
    private static bool Com(UnidadeController u, TipoEfeitoStatusDot mal) => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(mal);

    public static float Ritmo(UnidadeController u) => (Com(BonusDaOnda.Pressa) ? 1f + BonusDaLampada : 1f) * (Tem("uivo") && Combinacoes.Vizinhos(u.transform.position, RaioDoUivo, Faccao.Jogador).Count(v => v is not MineiroAliadoController) >= TropasDoUivo ? 1f + PressaDoUivo : 1f);

    public static float ParteDevolvida => Tem("peitoral") ? ParteDoPeitoral : 0f;

    // ─── Acontecimentos ───

    public static void AoNascer(UnidadeController u)
    {
        if (Tem("bota")) EstadoDaUnidade.De(u).Passo *= 1f + PassoDaBota;
    }

    public static bool Escapou(UnidadeController u) => Saiu("pele", ChanceDaPele);

    /// <summary>A tropa que ia cair fica com 1 de vida?</summary>
    public static bool NaoCaiu(UnidadeController u)
    {
        if (u.faccao != Faccao.Jogador || !Saiu("cranio", ChanceDoCranio)) return false;
        Combinacoes.Avisar(u, "Não caiu!", Claro);
        return true;
    }

    private static bool _dividindo;

    /// <summary>Com a Asa de pedra, quem está ao lado leva parte do dano. Devolve o que fica com ela.</summary>
    public static int Dividir(UnidadeController u, int dano)
    {
        if (_dividindo || u.faccao != Faccao.Jogador || !Tem("asa")) return dano;
        int parte = Mathf.RoundToInt(dano * ParteDaAsa);
        UnidadeController[] juntas = Combinacoes.Vizinhos(u.transform.position, RaioDoLado, Faccao.Jogador).Where(v => v != u && v is not MineiroAliadoController).Take(parte).ToArray();
        if (juntas.Length == 0) return dano;
        _dividindo = true; // a parte de cada uma não se divide de novo
        try { for (int i = 0; i < juntas.Length; i++) juntas[i].ReceberDanoSemProcs(parte / juntas.Length + (i < parte % juntas.Length ? 1 : 0)); }
        finally { _dividindo = false; }
        return dano - parte;
    }

    /// <summary>O golpe ou tiro de uma tropa pegou, tenha ou não matado.</summary>
    public static void AoBater(UnidadeController autor, UnidadeController alvo)
    {
        if (Tem("chifre")) EstadoDaUnidade.De(autor).BateuEm(alvo);
        if (Tem("calice") && !autor.AtacaDeLonge) autor.CurarVida(Mathf.CeilToInt(autor.GetDanoAtaque() * CuraDoCalice));
        if (Saiu("coleira", ChanceDaColeira))
            foreach (UnidadeController v in Combinacoes.Vizinhos(alvo.transform.position, RaioDaColeira, Faccao.Inimigo).Where(v => v != alvo && autor.Alcanca(v)).Take(AlvosDaColeira)) Repetir(autor, v, "Três de uma vez!");
        if (alvo.EstaVivo && Saiu("espelho", ChanceDoEspelho)) Repetir(autor, alvo, "De novo!");
        if (!alvo.EstaVivo && autor.EstaVivo && Tem("lua")) EstadoDaUnidade.De(autor).Enfurecer(1f, TempoDaLua, 1f + PressaDaLua);
    }

    private static void Repetir(UnidadeController autor, UnidadeController alvo, string aviso)
    {
        int dano = autor.GetDanoAtaque();
        EfeitoVisual.Tocar("golpe", alvo.transform.position + Vector3.up * TiroDeTorre.AlturaDoPeito, 18f, 40);
        Combinacoes.Avisar(alvo, aviso, Dourado);
        ServicoAplicacaoDano.Aplicar(alvo, alvo.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.Fisico), false, golpe: false);
    }

    /// <summary>Um inimigo acertou uma tropa nossa, e talvez a tenha matado.</summary>
    public static void AoApanhar(UnidadeController tropa, UnidadeController autor)
    {
        if (!autor.EstaVivo) return;
        if (Tem("mao") && EstadoDaUnidade.De(autor).Enfraquecer(1f - MenosDaMao, TempoDaMao)) Combinacoes.Avisar(autor, "Mais fraco!", Verde);
        if (tropa.EstaVivo || tropa.Reforco || !Tem("boneco")) return;
        Combinacoes.Avisar(autor, "Maldição!", Roxo);
        Combinacoes.Ferir(autor, Mathf.Max(1, Mathf.RoundToInt(autor.vidaMaxima * (autor.Chefe ? VidaDoBonecoNoChefe : VidaDoBoneco))), Roxo);
    }

    /// <summary>O golpe ou tiro de uma tropa pegou e o inimigo segue de pé.</summary>
    public static void AoPegar(UnidadeController autor, UnidadeController alvo)
    {
        Vector2 longe = alvo.transform.position - autor.transform.position;
        if (!alvo.Chefe)
        {
            if (Saiu("gorro", ChanceDoGorro)) { EstadoDaUnidade.De(alvo).Empurrar(longe, EmpurraoDoGorro); Combinacoes.Avisar(alvo, "Voltou!", Claro); }
            else if (!autor.AtacaDeLonge && Saiu("presa", ChanceDaPresa)) EstadoDaUnidade.De(alvo).Empurrar(longe, EmpurraoDaPresa);
        }
        if (Saiu("clava", ChanceDaClava))
        {
            EfeitoVisual.Tocar("onda", alvo.transform.position, 14f, -1)?.Pintar(Dourado, .8f);
            foreach (UnidadeController v in Combinacoes.Vizinhos(alvo.transform.position, RaioDaClava, Faccao.Inimigo)) EstadoDaUnidade.De(v).Atordoar(TempoDaClava);
        }
        if (Saiu("coracao", ChanceDoCoracao)) ElementosDaUnidade.De(alvo).Congelar();
        if (Saiu("olho_fogo", ChanceDoOlhoDeFogo)) EstadoDaUnidade.De(alvo).Cegar();
        if (Saiu("pente", ChanceDoPente)) EstadoDaUnidade.De(alvo).Interromper(TempoSemAtaque);
        if (!alvo.Chefe)
        {
            if (Saiu("olho_pedra", ChanceDoOlhoDePedra)) MobController.Petrificar(alvo, TempoDePedra, Cinza, "Virou pedra!");
            if (Saiu("caixinha", ChanceDaCaixinha) && EstadoDaUnidade.De(alvo).Atordoar(TempoDoSono, "sono")) Combinacoes.Avisar(alvo, "Dormiu!", Roxo);
            if (Saiu("caldeirao", ChanceDoCaldeirao)) VirarSapo(alvo);
        }
        // Por último: o fogo pode matar junto com o que já está no corpo.
        if (Saiu("ferradura", ChanceDaFerradura)) ControladorEfeitosStatusUnidade.De(alvo).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TipoEfeitoStatusDot.Queimadura));
    }

    private static void VirarSapo(UnidadeController u)
    {
        if (!EstadoDaUnidade.De(u).Atordoar(TempoDeSapo, "sapo")) return; // sem marca: o corpo todo já mostra
        if (u.TryGetComponent(out AnimadorCriatura a)) a.Disfarcar(Resources.Load<GameObject>("Poderes/Sapo").GetComponent<AnimadorCriatura>().Dados, TamanhoDoSapo, TempoDeSapo);
        EfeitoVisual.Tocar("poeira", u.transform.position, 12f, 2)?.Pintar(Verde, 1.3f);
        Combinacoes.Avisar(u, "Virou sapo!", Verde);
    }

    /// <summary>Qualquer golpe pegou no inimigo.</summary>
    public static void AoFerir(UnidadeController u)
    {
        if (u.Chefe || u.GetVidaAtual() > u.vidaMaxima * HabilidadeDoJogador.PoucaVida || !Saiu("lingua", ChanceDaLingua)) return;
        Combinacoes.Avisar(u, "Engoliu!", Verde);
        u.ReceberDanoSemProcs(u.GetVidaAtual());
    }

    public static void NoTiroDeTorre(UnidadeController alvo)
    {
        if (alvo.EstaVivo && !alvo.Chefe && Saiu("anzol", ChanceDoAnzol)) EstadoDaUnidade.De(alvo).Empurrar(Vector2.right, PuxaoDoAnzol);
        if (alvo.EstaVivo && Saiu("novelo", ChanceDoNovelo)) EstadoDaUnidade.De(alvo).Enraizar(TempoNaTeia, "teia");
    }

    /// <summary>O tiro que pegou aqui se parte? O pedaço vai para este outro inimigo; null = não partiu.</summary>
    public static UnidadeController OutroAlvoDaTorre(UnidadeController alvo)
    {
        if (!Saiu("nucleo", ChanceDoNucleo)) return null;
        UnidadeController outro = Combinacoes.Vizinhos(alvo.transform.position, RaioDoNucleo, Faccao.Inimigo).Where(v => v != alvo).OrderBy(v => Vector2.Distance(v.transform.position, alvo.transform.position)).FirstOrDefault();
        if (outro == null) return null;
        EfeitoVisual.Tocar("jorra_pedra", outro.transform.position, 15f, 32);
        Combinacoes.Avisar(outro, "Partiu!", Laranja);
        return outro;
    }

    public static void AoMorrer(UnidadeController u)
    {
        if (u.faccao == Faccao.Jogador)
        {
            if (u.Reforco || u is MineiroAliadoController) return;
            if (Tem("adaga"))
                foreach (UnidadeController v in Combinacoes.Vizinhos(u.transform.position, RaioDaAdaga, Faccao.Jogador).Where(v => v != u && v.GetVidaAtual() < v.vidaMaxima))
                {
                    v.CurarVida(Mathf.CeilToInt(v.vidaMaxima * CuraDaAdaga));
                    if (EfeitoVisual.Tocar("cura", v.transform.position, 1f, 140, 1.1f, 0f, v.transform) is EfeitoVisual cruz) cruz.Desvio = Vector3.up * 2.2f;
                }
            if (Saiu("livro", ChanceDoLivro)) ErguerEsqueleto(u);
            if (!Tem("frasco")) return;
            foreach (UnidadeController v in Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None))
                if (v != u && v.EstaVivo && v.faccao == Faccao.Jogador && v is not MineiroAliadoController) EstadoDaUnidade.De(v).Rancor = Mathf.Min(1f + MaximoDoFrasco, EstadoDaUnidade.De(v).Rancor + ForcaDoFrasco);
            return;
        }
        if (Tem("cauda") && Com(u, TipoEfeitoStatusDot.Queimadura)) AreaDeEfeito.Criar(TipoArea.Fogo, u.transform.position, 1.6f, 2.5f);
        if (Saiu("abobora", ChanceDaAbobora)) Estourar(u);
        if (Tem("vulcao")) Erupcao();
        if (u.Chefe && Tem("mascara"))
            for (int i = 0; i < MumiasDaMascara; i++) Chamar(Resources.Load<GameObject>("Poderes/MumiaAliada"), u, "Múmias!", u.ForcaDaOnda, Vector3.right * (i * 2 - 1));
        // Quem ataca de longe bateria no nosso castelo e quem voa não tem posto: esses não trocam de lado.
        if (!u.Chefe && !u.Voa && !u.AtacaDeLonge && u.Prefab != null && Saiu("pegada", ChanceDaPegada)) Chamar(u.Prefab, u, "Mudou de lado!", u.ForcaDaOnda);
        else if (Saiu("coroa", ChanceDoRato) && Object.FindObjectsByType<MobRato>(FindObjectsSortMode.None).Count(r => r.faccao == Faccao.Jogador) < MaximoDeRatos)
            Chamar(Resources.Load<GameObject>("Poderes/RatoAliado"), u, "Um rato!", u.ForcaDaOnda);
    }

    private static void Estourar(UnidadeController u)
    {
        EfeitoVisual.Tocar("fogo", u.transform.position, 16f, 24)?.Pintar(Color.white, 1.2f);
        Combinacoes.Avisar(u, "Abóbora!", Laranja);
        foreach (UnidadeController v in Combinacoes.Vizinhos(u.transform.position, RaioDaAbobora, Faccao.Inimigo))
            if (v != u) Combinacoes.Ferir(v, DanoDaAbobora, Laranja);
    }

    private static int _mortes;

    /// <summary>A cada tantas mortes, uma pedra de lava cai onde há mais inimigos. Sem ninguém no mapa, espera a próxima.</summary>
    private static void Erupcao()
    {
        if (++_mortes < MortesDoVulcao) return;
        UnidadeController alvo = Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None).Where(v => v.EstaVivo && v.faccao == Faccao.Inimigo)
            .OrderByDescending(v => Combinacoes.Vizinhos(v.transform.position, RaioDoVulcao, Faccao.Inimigo).Count).FirstOrDefault();
        if (alvo == null) return;
        _mortes = 0;
        Combinacoes.Avisar(alvo, "Pedra do vulcão!", Laranja);
        PoderDoJogador.PedraDeLava(alvo.transform.position, DanoDoVulcao);
    }

    /// <summary>Um esqueleto luta por nós onde esta unidade caiu.</summary>
    public static void ErguerEsqueleto(UnidadeController u) => Chamar(Resources.Load<GameObject>("Poderes/EsqueletoAliado"), u, "Voltou dos mortos!", ForcaDosInimigos());

    private static float ForcaDosInimigos() => Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None).Where(v => v.EstaVivo && v.faccao == Faccao.Inimigo).Select(v => v.ForcaDaOnda).DefaultIfEmpty(1f).Max();

    /// <summary>Uma criatura que luta por nós por um tempo, onde a outra caiu.</summary>
    private static void Chamar(GameObject prefab, UnidadeController deQuem, string aviso, float forca, Vector3 aoLado = default)
    {
        UnidadeController novo = ServicoColocacaoUnidade.Nascer(UnidadesManager.Instancia, prefab, prefab.name, deQuem.transform.position + aoLado);
        (novo.Reforco, novo.ForcaDaOnda) = (true, forca);
        novo.transform.localScale = prefab.transform.localScale;
        if (novo.TryGetComponent(out SistemaIAUnidade ia)) ia.layerAlvos = ia.layerUnidades = 0; // vazio: a IA escolhe pelo lado
        novo.GetComponent<SpriteRenderer>().sharedMaterial = Resources.Load<Material>("Poderes/Espirito"); // para não confundir com inimigo
        Combinacoes.Avisar(novo, aviso, Verde);
        Object.Destroy(novo.gameObject, TempoDoAliado);
    }

    // ─── Ondas ───

    private enum BonusDaOnda { Dano, Pressa, Ouro }
    private static BonusDaOnda? _bonus;
    private static bool Com(BonusDaOnda b) => _bonus == b && Tem("lampada");

    /// <summary>Uma onda começou: a Lâmpada sorteia o que ela dá. <paramref name="sorte"/> vai de 0 a 1.</summary>
    public static void ComecarOnda(float sorte)
    {
        _bonus = null;
        if (!Tem("lampada")) return;
        _bonus = (BonusDaOnda)Mathf.Min(2, (int)(sorte * 3f));
        if (Object.FindFirstObjectByType<CasteloController>() is { } castelo)
            TextoDanoFlutuante.Criar(castelo.transform.position + Vector3.up * 5f, _bonus switch { BonusDaOnda.Dano => "Lâmpada: mais dano!", BonusDaOnda.Pressa => "Lâmpada: mais pressa!", _ => "Lâmpada: mais ouro!" }, Dourado, 44, 2.5f);
    }

    /// <summary>Um inimigo entrou na estrada.</summary>
    public static void AoEntrar(UnidadeController u)
    {
        if (Tem("dente")) EstadoDaUnidade.De(u).Desacelerar(1f - MenosDoDente, TempoDoDente, "");
    }

    /// <summary>De segundo em segundo, enquanto nenhuma onda está valendo.</summary>
    public static void EntreOndas(float passou)
    {
        if ((_ateCurar += passou) < 1f) return;
        _ateCurar = 0f;
        if (Tem("cantil"))
            foreach (UnidadeController u in Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None))
                if (u.faccao == Faccao.Jogador) u.CurarVida(Mathf.CeilToInt(u.vidaMaxima * CuraDoCantil));
        if (Tem("semente") && Object.FindFirstObjectByType<CasteloController>() is { } castelo) castelo.Curar(Mathf.CeilToInt(castelo.vidaMaxima * CuraDaSemente));
    }

    // ─── Trompa ───

    /// <summary>Marca o inimigo mais perto deste ponto. Um por vez; falso se não havia nenhum.</summary>
    public static bool Marcar(Vector2 ponto, float raio)
    {
        if (!Tem("trompa")) return false;
        UnidadeController alvo = Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None)
            .Where(u => u.EstaVivo && u.faccao == Faccao.Inimigo).Select(u => (u, longe: Vector2.Distance(ponto, (Vector2)u.transform.position + Vector2.up * TiroDeTorre.AlturaDoPeito)))
            .Where(p => p.longe <= raio).OrderBy(p => p.longe).FirstOrDefault().u;
        if (alvo == null) return false;
        if (_marca != null) Object.Destroy(_marca.gameObject);
        Marcado = alvo;
        _marca = EfeitoVisual.Tocar("marca", alvo.transform.position, 1f, 40, float.MaxValue, 0f, alvo.transform);
        if (_marca != null) _marca.Desvio = Vector3.up * 3.2f;
        Combinacoes.Avisar(alvo, "Alvo marcado!", Dourado);
        return true;
    }
}
