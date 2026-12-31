using System.Collections;
using System.Linq;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

/// <summary>Mapa de fases dos cinco mundos. As regras seguem nas bandeiras da cena (BandeiraFaseController) e na tenda; aqui é só o desenho e os cliques.</summary>
public class MenuMapa : MenuBase
{
    // Pé da bandeira de cada fase no desenho de cada mundo.
    private static readonly Vector2[][] Lugares =
    {
        new[] { P(112, 236), P(308, 138), P(922, 256), P(1418, 351), P(1664, 194), P(273, 815), P(750, 762), P(1114, 665), P(1582, 676), P(1248, 944) },
        new[] { P(500, 800), P(430, 510), P(700, 230), P(950, 420), P(1200, 220), P(1640, 200), P(1800, 480), P(1620, 760), P(1160, 740), P(1350, 930) },
        new[] { P(420, 810), P(300, 420), P(560, 250), P(800, 200), P(1010, 450), P(1330, 430), P(1650, 500), P(1420, 800), P(990, 690), P(1180, 930) },
        new[] { P(200, 780), P(270, 480), P(520, 250), P(880, 300), P(1160, 460), P(1480, 230), P(1770, 330), P(1640, 660), P(1270, 700), P(1060, 930) },
        new[] { P(430, 800), P(170, 560), P(420, 330), P(760, 330), P(1010, 220), P(1290, 290), P(1700, 330), P(1590, 620), P(1730, 870), P(1240, 860) }
    };
    private static readonly string[] Mundos = { "Natural", "Gelo", "Magma", "Deserto", "Floresta Sombria" };

    /// <summary>Começo do id das fases de cada mundo: "gelo_1".</summary>
    public static readonly string[] Ids = { "natural", "gelo", "magma", "deserto", "sombria" };
    private static int _pedido = -1; // aba clicada, para quando a cena reabrir
    private int _mundo;
    private Vector2[] Fases => Lugares[_mundo];


    private BandeiraFaseController[] _bandeiras;
    private TendaMarcadorMapa _tenda;

    private static Vector2 P(float x, float y) => new Vector2(x, y);

    // Antes do Start da tenda, que procura a próxima fase nas bandeiras.
    protected override void Awake()
    {
        base.Awake();
        _mundo = _pedido >= 0 ? _pedido : Enumerable.Range(1, 4).LastOrDefault(m => Aberto(m) && !BandeiraFaseController.TudoLiberado); // sem escolha, o mundo mais longe
        _pedido = -1;
        foreach (BandeiraFaseController b in FindObjectsByType<BandeiraFaseController>(FindObjectsSortMode.None)) b.MudarDeMundo(Ids, _mundo);
    }

    private static bool Aberto(int mundo) => mundo == 0 || BandeiraFaseController.TudoLiberado || PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados.progressaoFases.FaseVencida(Ids[mundo - 1] + "_10");

    private static void Ir(int mundo)
    {
        if (Transicao.Ativa) return;
        _pedido = mundo;
        Transicao.Para(() => SceneManager.LoadScene(SceneManager.GetActiveScene().name));
    }

    private IEnumerator Start()
    {
        if (Camera.main != null) Camera.main.eventMask = 0; // quem recebe clique é esta tela, não as bandeiras e a tenda atrás dela
        yield return null; // a tenda da fase nasce no Start da cena
        Montar();
    }

    protected override void Voltar() => Transicao.Para(() => SceneManager.LoadScene(SaveSlotManager.Instance.ObterCenaLobby(PerfilJogadorAtivo.Raca)));

    private void Montar()
    {
        _bandeiras = FindObjectsByType<BandeiraFaseController>(FindObjectsSortMode.None).OrderBy(b => int.Parse(b.FaseId.Split('_')[1])).ToArray();
        _tenda = FindFirstObjectByType<TendaMarcadorMapa>();
        int proxima = System.Array.FindIndex(_bandeiras, b => b.ObterEstado() == EstadoBandeira.Disponivel);

        RectTransform p = NovaTela(PerfilJogadorAtivo.Raca);
        Foto(p, _mundo == 0 ? "Menus/mundo" : "Menus/mundo_" + Ids[_mundo], 0, 0, 1980, 1080);
        Animar(p, null, (g, t) => Trilha(g, t, proxima));
        float x = 392;
        for (int i = 0; i < Mundos.Length; i++)
        {
            int mundo = i;
            x = Aba(p, Mundos[i], x, 26, i == _mundo, () => Ir(mundo), !Aberto(i));
        }
        foreach (Button aba in p.GetComponentsInChildren<Button>()) aba.enabled = aba.name != Mundos[_mundo]; // já está neste
        for (int i = 0; i < _bandeiras.Length; i++) Bandeira(p, i);
        if (_tenda != null && proxima >= 0)
        {
            Vector2 f = Fases[proxima];
            Botao(p, "Tenda", Mathf.Min(f.x + 62, 1700), f.y + 66, 210, Tenda, "tenda_" + Raca);
        }
        Botao(p, "Voltar ao lobby", 44, 972, 330, Voltar);
        Focar("Fase" + (proxima + 1));
    }

    private void Bandeira(RectTransform p, int i)
    {
        EstadoBandeira estado = _bandeiras[i].ObterEstado();
        Vector2 f = Fases[i];
        Image alvo = Peca<Image>(p, "Fase" + (i + 1), f.x - 65, f.y - 98, 130, 200);
        alvo.color = Color.clear;
        Image pano = Icone(alvo.transform, Desenho("band_" + Raca), 0, 12, 130, 178);
        if (estado == EstadoBandeira.Bloqueada)
        {
            pano.color = new Color(.34f, .32f, .38f);
            alvo.raycastTarget = false;
            Icone(alvo.transform, Desenho("cadeado"), 50, 84, 30, 46);
        }
        else
        {
            Button b = alvo.gameObject.AddComponent<Button>();
            ColorBlock c = b.colors;
            (c.colorMultiplier, c.normalColor, c.highlightedColor, c.selectedColor) = (1.3f, Color.white / 1.3f, Color.white, Color.white);
            (b.targetGraphic, b.colors) = (pano, c);
            b.onClick.AddListener(() => { if (!Transicao.Ativa) Fase(i); });
        }
        string rotulo = (i + 1).ToString();
        bool vencida = estado == EstadoBandeira.Vencida;
        float w = vencida ? 118 : i < 9 ? 44 : 54;
        Retangulo(alvo.transform, 65 - w / 2 - 3, 178, w + 6, 45, _contorno);
        Retangulo(alvo.transform, 65 - w / 2, 181, w, 39, vencida ? Cor("#2f6a34") : _placa);
        Escrever(alvo.transform, vencida ? rotulo + " vencida" : rotulo, 65, 198, vencida ? 25 : 30, _texto, TextAnchor.MiddleCenter);
    }

    private void Trilha(Pincel g, float t, int proxima)
    {
        for (int i = 1; i < Fases.Length; i++)
        {
            Vector2 a = Fases[i - 1], b = Fases[i];
            int n = Mathf.FloorToInt((b - a).magnitude / 30f);
            float forca = proxima < 0 || i <= proxima ? .95f : .42f;
            for (int k = 2; k < n - 1; k++)
            {
                float u = k / (float)n, x = Mathf.Round(Mathf.Lerp(a.x, b.x, u)), y = Mathf.Round(Mathf.Lerp(a.y, b.y, u) + 88f - Mathf.Sin(u * Mathf.PI) * 24f);
                g.Ret(x - 7, y - 5, 14, 12, new Color(.14f, .08f, .06f, forca));
                g.Ret(x - 5, y - 5, 10, 8, new Color(1f, .95f, .75f, forca));
            }
        }
        if (proxima < 0) return;
        float z = t % 1.4f / 1.4f, rx = 40f + z * 44f, ry = 20f + z * 22f;
        for (int k = 0; k < 40; k++) // aro que chama para a próxima fase
        {
            float s = k / 40f * Mathf.PI * 2f;
            g.Ret(Mathf.Round((Fases[proxima].x + Mathf.Cos(s) * rx) / 2f) * 2f - 5f, Mathf.Round((Fases[proxima].y + 82f + Mathf.Sin(s) * ry) / 2f) * 2f - 3f, 10f, 6f, new Color(1f, .85f, .41f, 1f - z));
        }
    }

    // ─── Janelas ───

    private void Fase(int i)
    {
        RectTransform j = Janela($"Fase {i + 1}: {Mundos[_mundo]}", 1240, 800);
        float x = Ficha(j, WaveManager.TotalOndas + " ondas", 3, 84, 36);
        Ficha(j, "Chefes nas ondas 3, 6 e 8", x, 84, 36);
        (string[] monstros, string[] chefes) = ComposicaoDaOnda.DaFase($"{Ids[_mundo]}_{i + 1}");
        chefes = chefes.Distinct().ToArray();
        Escrever(j, "Quem pode atacar", 0, 186, 30, _suave);
        string[] tropas = new[] { "GoblinGuerreiro", "HumanoGuerreiro", "ElfoMago", "AnaoGuerreiro" }.Where((_, r) => r != _raca).ToArray();
        x = 0;
        foreach (string s in tropas.Concat(monstros)) { Casa(j, x, 214, 80, Desenho(s + "_46"), 46, CorDoFundo(s)); x += 80; }
        Escrever(j, "Chefes", 0, 348, 30, _suave);
        for (int k = 0; k < chefes.Length; k++) Casa(j, k * 136, 374, 128, Desenho(chefes[k] + "_46"), 82, Cor("#7a4038"));
        Paragrafo(j, "Outra raça ataca junto com os monstros. A sua nunca vem contra você.", 440, 392, 600, _texto);
        Botao(j, "Voltar", 0, 588, 280, Fechar, h: 100);
        Botao(j, "Começar a batalha", 528, 588, 600, () => Transicao.Para(_bandeiras[i].TentarEntrar), h: 100, tamanho: 46);
        Focar("Começar a batalha");
    }

    private void Tenda()
    {
        string foco = EmFoco;
        EventoGerado salvo = _tenda.Evento, e = PerfilJogadorAtivo.Dados.estadoEventos.BuscarPorChave(salvo.chaveEvento) ?? salvo;
        TipoTenda tipo = SistemaTendasManager.ObterTipoTenda(e);
        RectTransform j = Janela("Tenda", 1240, 900);
        float y = 90;
        if (tipo == TipoTenda.EventoEspecial)
        {
            Paragrafo(j, e.foiVisitada ? "Você já passou por aqui." : "Um viajante descansa nesta tenda.", 0, y, 1100, _texto, 36);
            if (!e.foiVisitada) Botao(j, "Visitar", 0, y + 80, 300, () => { SistemaTendasManager.Instance.MarcarEventoEspecialVisitadoPerfilAtivo(e); Tenda(); });
        }
        if (tipo == TipoTenda.Mercador || tipo == TipoTenda.Mista)
        {
            Escrever(j, e.reliquiaResgatada ? "Relíquia: você já comprou a sua" : "Relíquia: compre uma", 0, (int)y + 14, 36, _suave);
            Ficha(j, "Seu ouro: " + Colorir(PerfilJogadorAtivo.Dados.ouro.ToString(), Dourado), 1124, y - 10, pelaDireita: true);
            y += 50;
            if (e.opcoesReliquias.Count == 0) { Escrever(j, "Nenhuma por aqui: você já tem todas.", 0, (int)y + 24, 31, _texto); y += 60; }
            foreach (string id in e.opcoesReliquias)
            {
                ReliquiaDef def = reliquias.ObterPorId(id);
                bool minha = PerfilJogadorAtivo.Dados.reliquiasPossuidas.Contains(id);
                Linha(j, ref y, SimboloDaReliquia(id) is string s ? Desenho(s + "_46") : def.icone, FundoReliquia, def.nomeExibicao, minha ? "Já é sua" : e.reliquiaResgatada ? null : $"Comprar por {def.Preco}", minha, "Comprar_" + id, () => SistemaTendasManager.Instance.ComprarReliquiaPerfilAtivo(e, id, def.Preco), PerfilJogadorAtivo.Dados.ouro >= def.Preco);
            }
            y += 14;
        }
        if (tipo == TipoTenda.Herois || tipo == TipoTenda.Mista)
        {
            Escrever(j, e.heroiResgatado ? "Mercenário: contrato fechado" : "Mercenário: contrate um", 0, (int)y + 14, 36, _suave);
            y += 50;
            if (e.opcoesHerois.Count == 0) Escrever(j, "Nenhum mercenário por aqui.", 0, (int)y + 24, 31, _texto);
            foreach (string id in e.opcoesHerois)
            {
                HeroiDef h = herois.ObterPorId(id);
                ContratoHeroi c = HeroisManager.Instance != null ? HeroisManager.Instance.GetContrato(id) : null;
                string detalhe = c != null ? $"{h.nomeExibicao}: mais {c.fasesRestantes} {(c.fasesRestantes == 1 ? "fase" : "fases")} com você" : h.nomeExibicao;
                Linha(j, ref y, Desenho(SimboloDe(h.nomeExibicao) + "_46"), Cor("#5a4668"), detalhe, e.heroiResgatado ? null : c != null ? "Renovar por 2 fases" : "Contratar por 3 fases", false, "Contratar_" + id, () => SistemaTendasManager.Instance.ReivindicarHeroiPerfilAtivo(e, id));
            }
        }
        Botao(j, "Sair da tenda", 0, 700, 300, Fechar);
        Focar(foco);
    }

    private void Linha(RectTransform j, ref float y, Sprite icone, Color fundo, string nome, string botao, bool soTexto, string id, System.Action acao, bool ligado = true)
    {
        RectTransform c = Caixa(j, 4, y, 1120, 96);
        Casa(c, 8, 8, 80, icone, 46, fundo);
        Escrever(c, nome, 112, 46, 34, _texto);
        if (soTexto) Escrever(c, botao, 1090, 46, 30, Bom, TextAnchor.MiddleRight);
        else if (botao != null) Botao(c, botao, 730, 10, 376, () => { acao(); Tenda(); }, ligado: ligado).name = id;
        y += 112;
    }

    protected override void Fechar()
    {
        base.Fechar();
        // Tenda resolvida some do mapa.
        if (_tenda != null && SistemaTendasManager.EventoFoiResolvido(PerfilJogadorAtivo.Dados.estadoEventos.BuscarPorChave(_tenda.Evento.chaveEvento)))
        {
            Destroy(_tenda.gameObject);
            Transform b = _tela.Find("Tenda");
            if (b != null) Destroy(b.gameObject);
        }
    }
}
