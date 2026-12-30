using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Começo do jogo, na cena SelecaoSlots: título, jornadas salvas e escolha da raça.</summary>
public class MenuInicio : MenuBase
{
    /// <summary>Quem volta do lobby quer trocar de jornada: pula o título.</summary>
    public static bool AbrirNasJornadas;

    private static readonly string[] Andam = { "Orc", "Lobo", "HumanoGuerreiro", "Esqueleto", "Orc", "HumanoGuerreiro", "Lobo", "Esqueleto" };

    private class Solta { public float y; public System.Action<Pincel, float> desenho; }

    private readonly List<Vector2> _rota = new List<Vector2>();
    private readonly List<Vector2> _tochas = new List<Vector2>();
    private readonly List<Solta> _soltas = new List<Solta>();
    private Vector2 _agua;
    private System.Action _voltar;
    private int _slot = -1;
    private TipoRaca _escolhida;

    private static SaveSlotManager Saves => SaveSlotManager.Instance;

    private void Start()
    {
        LerCena();
        if (AbrirNasJornadas) Jornadas(); else Titulo();
        AbrirNasJornadas = false;
    }

    protected override void Voltar() => _voltar?.Invoke();

    // ─── Título ───

    private void Titulo()
    {
        _voltar = null;
        RectTransform p = NovaTela(TipoRaca.Goblin);
        Cena(p);
        Animar(p, null, (g, t) => g.Brasas(t, 34, Cor("#ffce6a")));
        Figura(p, "logo", 0, 0).rectTransform.anchoredPosition = new Vector2(80f, -70f);
        float y = 520f;
        void Opcao(string nome, string icone, UnityEngine.Events.UnityAction acao) { Botao(p, nome, 104, y, 388, acao, icone, aEsquerda: true); y += 98f; }
        int ultimo = Saves.UltimoSlotJogado();
        if (ultimo >= 0) Opcao("Continuar", "torre_besta_46", () => Transicao.Para(() => Saves.CarregarPerfilEIniciar(ultimo)));
        Opcao("Jogar", "GoblinGuerreiro_46", () => Transicao.Para(Jornadas));
        Opcao("Opções", "livro", Opcoes);
        Opcao("Sair", "tenda_goblin", Sair);
        Focar(null);
    }

    private void Opcoes()
    {
        string foco = EmFoco;
        RectTransform j = Janela("Opções", 860, 460);
        int volume = Mathf.RoundToInt(OpcoesDoJogo.Volume * 10f);
        void Mudar(int d) { OpcoesDoJogo.Volume = (volume + d) / 10f; Opcoes(); }
        Escrever(j, "Som", 0, 150, 36, _texto);
        Botao(j, "-", 190, 112, 84, () => Mudar(-1), ligado: volume > 0);
        Encher(Barra(j, 296, 138, 230, 26, Verde), 230f, volume / 10f);
        Botao(j, "+", 548, 112, 84, () => Mudar(1), ligado: volume < 10);
        Escrever(j, volume * 10 + "%", 748, 150, 36, Dourado, TextAnchor.MiddleRight);
        Escrever(j, "Tela cheia", 0, 262, 36, _texto);
        bool cheia = Screen.fullScreen;
        Botao(j, cheia ? "Ligada" : "Desligada", 190, 224, 260, () => { Screen.fullScreen = !cheia; Invoke(nameof(Opcoes), .1f); }); // a troca só vale no quadro seguinte
        Focar(foco);
    }

    private void Sair()
    {
        RectTransform j = Janela("Sair do jogo?", 760, 330);
        Botao(j, "Ficar", 64, 130, 250, Fechar);
        Botao(j, "Fechar o jogo", 334, 130, 270, () =>
        {
#if UNITY_EDITOR
            UnityEditor.EditorApplication.isPlaying = false;
#else
            Application.Quit();
#endif
        });
        Focar(null);
    }

    // ─── Jornadas salvas ───

    private void Jornadas()
    {
        string foco = EmFoco;
        _voltar = () => Transicao.Para(() => { _slot = -1; Titulo(); });
        RectTransform p = NovaTela(TipoRaca.Goblin);
        Cena(p);
        Retangulo(p, 0, 0, 1920, 1080, new Color(.043f, .024f, .063f, .66f));
        Escrever(p, "Escolha uma jornada", 960, 126, 64, _texto, TextAnchor.MiddleCenter);
        for (int i = 0; i < 4; i++) Carta(p, i, 96 + i * 442);
        VestirRaca(TipoRaca.Goblin);
        Botao(p, "Voltar", 96, 940, 200, Voltar);
        if (_slot >= 0 && !Saves.SlotVazio(_slot))
        {
            Botao(p, "Excluir", 1330, 940, 230, Excluir);
            Botao(p, "Jogar", 1582, 940, 242, () => Transicao.Para(() => Saves.CarregarPerfilEIniciar(_slot)), "torre_besta_46");
        }
        Focar(foco);
    }

    private void Carta(RectTransform p, int i, float x)
    {
        DadosSlotSave d = Saves.GetSlot(i);
        bool vazia = Saves.SlotVazio(i);
        VestirRaca(vazia ? TipoRaca.Goblin : d.raca);
        Button b = Botao(p, "", x, _slot == i ? 226 : 236, 404, () =>
        {
            _slot = i;
            if (vazia) Transicao.Para(() => EscolherRaca(TipoRaca.Goblin)); else Jornadas();
        }, h: 640);
        b.name = "Jornada" + (i + 1);
        b.GetComponent<Image>().sprite = Desenho("pausa_painel_" + Raca);
        if (vazia)
        {
            Casa(b.transform, 138, 200, 128, null, 0, _contorno);
            Escrever(b.transform, "+", 202, 258, 88, _suave, TextAnchor.MiddleCenter);
            Escrever(b.transform, "Novo jogo", 202, 390, 44, _texto, TextAnchor.MiddleCenter);
            return;
        }
        Retangulo(b.transform, 30, 30, 344, 338, _contorno);
        Foto(b.transform, $"Menus/{Raca}_salao", 34, 34, 336, 330, new Rect(.3525f, .242f, .295f, .516f));
        Brasao(b.transform, Raca, 30, 296, 112);
        Escrever(b.transform, RacasDoMenu.De(d.raca).nome, 150, 404, 44, _texto);
        Escrever(b.transform, "Nível " + d.ObterNivelRaca(d.raca), 202, 474, 36, Dourado, TextAnchor.MiddleCenter);
        int fases = d.progressaoFases.fasesVencidas.Count;
        Escrever(b.transform, fases == 1 ? "1 fase vencida" : fases + " fases vencidas", 202, 522, 30, _suave, TextAnchor.MiddleCenter);
        Escrever(b.transform, DadosSlotSave.FormatarTempoJogo(d.estatisticas.globais.tempoTotalPartidas) + " de batalha", 202, 560, 30, _suave, TextAnchor.MiddleCenter);
    }

    private void Excluir()
    {
        RectTransform j = Janela("Excluir esta jornada?", 860, 390);
        Paragrafo(j, "O progresso dela será perdido e não dá para desfazer.", 0, 84, 748, _texto);
        Botao(j, "Cancelar", 84, 190, 280, Fechar);
        Botao(j, "Excluir de vez", 384, 190, 280, () =>
        {
            if (PerfilJogadorAtivo.IndiceSlot == _slot) PerfilJogadorAtivo.LimparPerfil();
            Saves.ApagarSlot(_slot);
            _slot = -1;
            Jornadas();
        });
        Focar(null);
    }

    // ─── Raça ───

    private void EscolherRaca(TipoRaca raca)
    {
        string foco = EmFoco;
        _escolhida = raca;
        _voltar = () => Transicao.Para(() => { _slot = -1; Jornadas(); });
        RectTransform p = NovaTela(raca);
        RacasDoMenu.Ficha d = RacasDoMenu.De(raca);
        SalaoVivo.Montar(p, raca, raca == TipoRaca.Elfo ? -200 : -156);
        for (int i = 1; i < 9; i++) Retangulo(p, 0, 640 + i * 49, 1920, 49, new Color(.03f, .02f, .05f, i * .08f));
        Tropas(p, d.tropas.Select(t => t.criatura).ToArray());

        Escrever(p, "Escolha sua raça", 60, 84, 64, _texto);
        for (int i = 0; i < 4; i++)
        {
            var r = (TipoRaca)i;
            VestirRaca(r);
            Button b = Botao(p, "", r == raca ? 78 : 52, 176 + i * 192, 344, () => { if (r != _escolhida) EscolherRaca(r); }, h: 166);
            b.name = "Raca" + r;
            Image fundo = b.GetComponent<Image>();
            fundo.sprite = Desenho("pausa_painel_" + Raca);
            fundo.color = r == raca ? Color.white : new Color(.72f, .72f, .72f);
            Brasao(b.transform, Raca, 18, 18, 112);
            Escrever(b.transform, RacasDoMenu.De(r).nome, 144, 82, 44, r == raca ? _texto : _suave);
        }
        VestirRaca(raca);

        RectTransform j = Area(Painel(p, 1212, 40, 660, 830).transform, 56, 56, 548, 718);
        Escrever(j, d.nome, 0, 28, 64, _texto);
        Paragrafo(j, d.descricao, 0, 72, 548, _texto);
        Escrever(j, "Armadura: " + d.armadura, 0, 292, 30, _suave);
        (string resiste, string fraca) = RacasDoMenu.Defesa(raca);
        float x = Ficha(j, "Resiste a " + Colorir(resiste, Bom), 3, 318);
        Ficha(j, "Fraco contra " + Colorir(fraca, Ruim), x, 318);
        Escrever(j, "Tropas", 0, 406, 30, _suave);
        for (int i = 0; i < d.tropas.Length; i++)
        {
            string simbolo = RacasDoMenu.Simbolo(d.tropas[i].criatura);
            Casa(j, i * 138 + 20, 430, 92, Desenho(simbolo + "_46"), 46, CorDoFundo(simbolo));
            Escrever(j, d.tropas[i].nome, i * 138 + 66, 542, 27, _texto, TextAnchor.MiddleCenter);
        }
        Paragrafo(j, "Homens e mulheres lutam juntos: na batalha, quem vem é sorteado a cada compra.", 0, 598, 548, _suave);

        Botao(p, "Voltar", 52, 952, 200, Voltar);
        Botao(p, "Começar com os " + d.nome.ToLowerInvariant(), 1212, 900, 660, () => Transicao.Para(() => Saves.CriarPerfilEIniciar(_slot, raca)), h: 104, tamanho: 46);
        Focar(foco ?? "Raca" + raca);
    }

    private const float Volta = 3.1f; // o tempo de um golpe em Pincel.Criatura

    /// <summary>O homem numa volta, a mulher na outra.</summary>
    public static string QuemAparece(string tropa, float t) => (int)(t / Volta) % 2 == 0 ? tropa : tropa + "Feminina";

    /// <summary>As tropas entram uma a uma por baixo, ficam se mexendo e trocam de homem para mulher a cada golpe, com um pulinho.</summary>
    private static void Tropas(Transform p, string[] nomes) => Animar(p, "cria", (g, t) =>
    {
        for (int i = 0; i < nomes.Length; i++)
        {
            float x = nomes.Length == 4 ? 530 + i * 196 : 590 + i * 240, q = Mathf.Clamp01((t - .12f * i) / .28f), y = 1010f + (1f - q) * (1f - q) * 260f;
            g.Sombra(x, 1012, 64);
            float meu = t + i * .8f, troca = Mathf.Min(meu % Volta, Volta - meu % Volta) / .14f;
            if (troca < 1f && t > 1f) y -= Mathf.Round((1f - troca * troca) * 22f);
            g.Criatura(QuemAparece(nomes[i], meu), x, y, 2f, meu, true);
        }
    });

    // ─── Cena da batalha de noite, atrás do título. Peças em Resources/Menus/cena.txt ───

    private void LerCena()
    {
        foreach (string[] c in Folha.Linhas("cena"))
        {
            string peca = c[1];
            var v = new Vector2(Folha.N(c[2]), Folha.N(c[3]));
            if (c[0] == "rota") _rota.Add(v);
            else if (c[0] == "agua") _agua = v;
            else if (c[0] == "peca") _soltas.Add(new Solta { y = Folha.N(c[4]), desenho = (g, t) => g.Peca(peca, v.x, v.y) });
            else
            {
                _tochas.Add(v);
                _soltas.Add(new Solta { y = Folha.N(c[4]), desenho = (g, t) => g.Peca("fogo_" + (int)((t + v.x) / .1f) % 8, v.x, v.y) });
            }
        }
        _soltas.Sort((a, b) => b.y.CompareTo(a.y));
    }

    private void Cena(Transform p)
    {
        Foto(p, "Menus/titulo_fundo", 0, 0, 1920, 1080);
        var fila = new List<Solta>();
        Animar(p, "titulo", (g, t) =>
        {
            t += 9f;
            g.Peca("agua_" + (int)(t / .11f) % 8, _agua.x, _agua.y);
            fila.Clear();
            for (int i = 0; i < Andam.Length; i++) if (Andar((t * 2.1f + i * 6.4f) % 52f, out Vector2 onde, out Vector2 rumo)) fila.Add(new Solta { y = onde.y, desenho = Andarilho(Andam[i], onde, rumo, t + i) });
            fila.Sort((a, b) => b.y.CompareTo(a.y));
            int k = 0;
            foreach (Solta s in _soltas) { while (k < fila.Count && fila[k].y > s.y) fila[k++].desenho(g, t); s.desenho(g, t); }
            while (k < fila.Count) fila[k++].desenho(g, t);
        });
    }

    private bool Andar(float d, out Vector2 onde, out Vector2 rumo)
    {
        (onde, rumo) = (default, default);
        for (int i = 1; i < _rota.Count; i++)
        {
            rumo = _rota[i] - _rota[i - 1];
            if (d <= rumo.magnitude) { onde = _rota[i - 1] + rumo.normalized * d; return true; }
            d -= rumo.magnitude;
        }
        return false;
    }

    private System.Action<Pincel, float> Andarilho(string nome, Vector2 onde, Vector2 rumo, float passo) => (g, t) =>
    {
        int angulo = (Mathf.RoundToInt(Mathf.Atan2(-rumo.x, -rumo.y) / (Mathf.PI / 4f)) + 8) % 8;
        float x = 960f + onde.x * 32f, y = 540f - onde.y * 32f;
        Color luz = new Color(.52f, .48f, .72f);
        foreach (Vector2 f in _tochas) { float perto = (f - new Vector2(x, y)).magnitude; luz += new Color(.2f, .125f, .047f) * Mathf.Clamp01((150f - perto) / 70f) * 2f; }
        luz.a = 1f;
        g.Sombra(x, y, 26);
        g.Peca($"{nome}_d{(15 - angulo) % 8}_{6 + (int)(passo / .08f) % 8}", x, y, 1f, luz);
    };
}
