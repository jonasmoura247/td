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

    private const float TempoDoAliado = 20f, TempoDaClava = 1f, RaioDaClava = 3f, RaioDoLado = 3f, RaioDoUivo = 5f, EmpurraoDaPresa = 1.8f, EmpurraoDoGorro = 4f, PuxaoDoAnzol = 2.5f;
    private static readonly Color Dourado = new Color32(255, 214, 110, 255), Claro = new Color32(236, 236, 220, 255), Verde = new Color32(160, 230, 90, 255);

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
    public static int OuroPorMorte(int ouro) => ouro > 0 && Saiu("saco", ChanceDoSaco) ? ouro * 2 : ouro;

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
    public static float DanoNa(UnidadeController tropa) => Tem("penas") && Combinacoes.Vizinhos(tropa.transform.position, RaioDoLado, Faccao.Jogador).Any(v => v != tropa) ? 1f - MenosComPenas : 1f;

    /// <summary>Todo dano no inimigo, de onde vier.</summary>
    public static float DanoNoInimigo(UnidadeController u) => 1f + (u.Voa && Tem("pena") ? DanoDaPena : 0f) + (u == Marcado && Tem("trompa") ? DanoDaTrompa : 0f);

    public static float Ritmo(UnidadeController u) => Tem("uivo") && Combinacoes.Vizinhos(u.transform.position, RaioDoUivo, Faccao.Jogador).Count(v => v is not MineiroAliadoController) >= TropasDoUivo ? 1f + PressaDoUivo : 1f;

    public static float ParteDevolvida => Tem("peitoral") ? ParteDoPeitoral : 0f;

    // ─── Acontecimentos ───

    public static void AoNascer(UnidadeController u)
    {
        if (Tem("bota")) EstadoDaUnidade.De(u).Passo *= 1f + PassoDaBota;
    }

    public static bool Escapou(UnidadeController u) => Saiu("pele", ChanceDaPele);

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
    }

    public static void AoMorrer(UnidadeController u)
    {
        if (u.faccao == Faccao.Jogador)
        {
            if (u.Reforco || u is MineiroAliadoController || !Tem("frasco")) return;
            foreach (UnidadeController v in Object.FindObjectsByType<UnidadeController>(FindObjectsSortMode.None))
                if (v != u && v.EstaVivo && v.faccao == Faccao.Jogador && v is not MineiroAliadoController) EstadoDaUnidade.De(v).Rancor = Mathf.Min(1f + MaximoDoFrasco, EstadoDaUnidade.De(v).Rancor + ForcaDoFrasco);
            return;
        }
        // Quem ataca de longe bateria no nosso castelo e quem voa não tem posto: esses não trocam de lado.
        if (!u.Chefe && !u.Voa && !u.AtacaDeLonge && u.Prefab != null && Saiu("pegada", ChanceDaPegada)) Chamar(u.Prefab, u, "Mudou de lado!");
        else if (Saiu("coroa", ChanceDoRato) && Object.FindObjectsByType<MobRato>(FindObjectsSortMode.None).Count(r => r.faccao == Faccao.Jogador) < MaximoDeRatos)
            Chamar(Resources.Load<GameObject>("Poderes/RatoAliado"), u, "Um rato!");
    }

    /// <summary>Uma criatura que luta por nós por um tempo, onde a outra caiu.</summary>
    private static void Chamar(GameObject prefab, UnidadeController deQuem, string aviso)
    {
        UnidadeController novo = ServicoColocacaoUnidade.Nascer(UnidadesManager.Instancia, prefab, prefab.name, deQuem.transform.position);
        (novo.Reforco, novo.ForcaDaOnda) = (true, deQuem.ForcaDaOnda);
        novo.transform.localScale = prefab.transform.localScale;
        if (novo.TryGetComponent(out SistemaIAUnidade ia)) ia.layerAlvos = ia.layerUnidades = 0; // vazio: a IA escolhe pelo lado
        novo.GetComponent<SpriteRenderer>().sharedMaterial = Resources.Load<Material>("Poderes/Espirito"); // para não confundir com inimigo
        Combinacoes.Avisar(novo, aviso, Verde);
        Object.Destroy(novo.gameObject, TempoDoAliado);
    }

    // ─── Entre as ondas ───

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
