using System.Linq;
using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

/// <summary>Lobby das 4 raças: o salão com o chefe, o menu e o caminho para o mapa. As janelas estão em MenuLobbyJanelas.cs.</summary>
public partial class MenuLobby : MenuBase
{
    private RectTransform _menu;

    private static DadosSlotSave Dados => PerfilJogadorAtivo.Dados;

    private void Start()
    {
        if (!PerfilJogadorAtivo.TemPerfilAtivo) { SceneManager.LoadScene("SelecaoSlots"); return; } // cena aberta solta, sem jornada nenhuma
        EstatisticasManager.GarantirExistencia();
        EstatisticasManager.Instance.ResetarLogicaCached(); // senão contaria na jornada anterior

        RectTransform p = NovaTela(PerfilJogadorAtivo.Raca);
        SalaoVivo.Montar(p, PerfilJogadorAtivo.Raca, 0);
        Placa(p);
        _menu = Area(p, 0, 0, 600, 1080);
        MontarMenu();
        Botao(p, "Trocar jornada", 44, 956, 320, Voltar);

        Image mapa = Icone(p, Desenho("pergaminho"), 1442, 604, 400, 289);
        Botao(p, "Batalhar", 1422, 932, 440, Batalhar, h: 104, tamanho: 52);
        Button b = mapa.gameObject.AddComponent<Button>();
        (mapa.name, mapa.raycastTarget, b.navigation) = ("Pergaminho", true, new Navigation { mode = Navigation.Mode.None });
        b.onClick.AddListener(Batalhar);
        _balanca = mapa.rectTransform;
        Focar("Batalhar");
    }

    private RectTransform _balanca;

    protected override void Update()
    {
        base.Update();
        if (_balanca != null) _balanca.anchoredPosition = new Vector2(1442f, -604f + Mathf.Round(Mathf.Sin(Time.time * 2.4f) * 3f) * 2f);
    }

    private static void Batalhar() => Transicao.Para(() => SceneManager.LoadScene("Mapa_Natural"));

    protected override void Voltar() => Transicao.Para(() =>
    {
        MenuInicio.AbrirNasJornadas = true;
        PerfilJogadorAtivo.LimparPerfil();
        SceneManager.LoadScene("SelecaoSlots");
    });

    protected override void Fechar()
    {
        string janela = _aberta;
        _aberta = null;
        MontarMenu(); // os pontos podem ter mudado
        base.Fechar();
        Focar(janela);
    }

    private void Placa(RectTransform p)
    {
        Icone(p, Desenho("castelo_" + Raca), 24, 20, 470, 162);
        ProgressaoRacaSnapshot s = ProgressaoRacaAtivaLeitura.ObterSnapshotRacaAtiva();
        Escrever(p, RacasDoMenu.De(s.Raca).nome, 174, 74, 36, _texto);
        Escrever(p, "Nível " + s.Nivel, 452, 74, 36, Dourado, TextAnchor.MiddleRight);
        Encher(Barra(p, 176, 104, 276, 16, Roxo), 276f, s.ProgressoDentroDoNivel01);
        Escrever(p, $"{s.ExpAcumuladaNoNivelAtual}/{s.ExpTotalParaCompletarSegmentoDoNivel} exp", 452, 138, 26, _suave, TextAnchor.MiddleRight);
    }

    private void MontarMenu()
    {
        foreach (Transform filho in _menu) { filho.gameObject.SetActive(false); Destroy(filho.gameObject); }
        (string nome, string icone, System.Action abrir)[] itens =
        {
            ("Talentos", "torre_fogo_46", Talentos), ("Mercenários", "Pirata_46", Mercenarios), ("Relíquias", "reliq_olho_46", Reliquias),
            ("Inventário", "moeda", Inventario), ("Bestiário", "Minotauro_46", () => { _abaBestiario = 0; Bestiario(); }), ("Estatísticas", "livro", Estatisticas)
        };
        for (int i = 0; i < itens.Length; i++)
        {
            var item = itens[i];
            Botao(_menu, item.nome, 44, 226 + i * 96, 388, () => { _aberta = item.nome; item.abrir(); }, item.icone, aEsquerda: true);
        }
        TalentTreeDatabase arvore = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        TalentNodeEntry[] nos = arvore != null ? arvore.ObterNos(Dados.raca) : null;
        if (nos == null || nos.Length == 0) return;
        arvore.RecalcularPontosDisponiveis(Dados);
        if (Dados.talentos.pontosDisponiveis > 0) Ficha(_menu, Colorir(Dados.talentos.pontosDisponiveis.ToString(), Dourado), 446, 214, pelaDireita: true);
    }
}
