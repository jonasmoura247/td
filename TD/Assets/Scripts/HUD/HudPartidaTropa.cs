using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Clicar numa tropa abre as ordens: posto, rota e quem atacar primeiro.</summary>
public partial class HudPartida
{
    private const int AlturaMenuTropa = 340;
    private const float RaioDoToque = 1.4f, AlturaDoPeito = 1f, TremidaDaMao = 0.02f;

    private static readonly (TipoPrioridadeAlvo alvo, string nome)[] AlvosDaTropa =
    {
        (TipoPrioridadeAlvo.MaisProximo, "Mais perto"), (TipoPrioridadeAlvo.MaisForte, "Mais forte"), (TipoPrioridadeAlvo.MenorVida, "Mais fraco"),
        (TipoPrioridadeAlvo.Voadores, "Voadores"), (TipoPrioridadeAlvo.DeLonge, "De longe"), (TipoPrioridadeAlvo.Chefes, "Chefes")
    };

    private enum Marcando { Nada, Posto, Rota }

    private RectTransform _menuTropa, _faixaMarcar;
    private Text _nomeTropa, _alvoTropa, _avisoTropa, _textoMarcar;
    private GameObject _pronto;
    private LineRenderer _linhaDaOrdem;
    private Marcando _marcando;
    private readonly List<Vector2> _marcados = new List<Vector2>();
    private Vector2? _apertouEm;
    private float _recusouAte;

    public PatrulhaUnidade TropaEscolhida { get; private set; }

    private void MontarMenuTropa()
    {
        _menuTropa = CaixaDeMenu("MenuTropa", AlturaMenuTropa, out _nomeTropa);
        OpcaoDoMenu(_menuTropa, "Posto", "PostoTropa", 100, () => Marcar(Marcando.Posto));
        OpcaoDoMenu(_menuTropa, "Rota", "RotaTropa", 180, () => Marcar(Marcando.Rota));
        _alvoTropa = OpcaoDoMenu(_menuTropa, "Alvo", "AlvoTropa", 260, TrocarAlvoDaTropa);
        _avisoTropa = Escrever(_menuTropa, "", LarguraDoMenu / 2, 312, 22, SemOuro, TextAnchor.MiddleCenter);

        _faixaMarcar = Faixa("FaixaMarcar", out _textoMarcar);
        _pronto = BotaoDaFaixa(_faixaMarcar, "Pronto", 210, ConcluirRota);
        BotaoDaFaixa(_faixaMarcar, "Cancelar", 550, () => Marcar(Marcando.Nada));

        _linhaDaOrdem = new GameObject("OrdemDaTropa").AddComponent<LineRenderer>();
        (_linhaDaOrdem.widthMultiplier, _linhaDaOrdem.numCornerVertices, _linhaDaOrdem.numCapVertices, _linhaDaOrdem.sortingOrder) = (0.22f, 4, 4, OrdemPorProfundidade.AcimaDeTudo);
        _linhaDaOrdem.startColor = _linhaDaOrdem.endColor = Dourado;
        _linhaDaOrdem.material = new Material(Shader.Find("Sprites/Default"));
        Escolher((PatrulhaUnidade)null);
    }

    /// <summary>A faixa no alto que diz o que tocar no mapa.</summary>
    private RectTransform Faixa(string nome, out Text texto)
    {
        RectTransform f = Canto(nome, 0.5f, 1f);
        (f.sizeDelta, f.anchoredPosition) = (new Vector2(760f, 160f), new Vector2(0f, -170f));
        Retangulo(f, 0, 0, 760, 160, _contorno).raycastTarget = true;
        Retangulo(f, 4, 4, 752, 152, _fundoBarra);
        texto = Escrever(f, "", 380, 36, 28, _texto, TextAnchor.MiddleCenter);
        return f;
    }

    private GameObject BotaoDaFaixa(RectTransform faixa, string nome, int x, UnityEngine.Events.UnityAction acao)
    {
        var grupo = new GameObject("Opcao" + nome, typeof(RectTransform)).GetComponent<RectTransform>();
        Esticar(grupo, faixa);
        var area = Clicavel(grupo, nome + "Ordem", x, 104, 300, Figura(grupo, "botao", x, 104, true), acao).GetComponent<RectTransform>();
        (area.sizeDelta, area.anchoredPosition) = (new Vector2(300f, 72f), new Vector2(x - 150f, -68f));
        Escrever(grupo, nome, x, 104, 30, _texto, TextAnchor.MiddleCenter);
        return grupo.gameObject;
    }

    /// <summary>Abre as ordens desta tropa; null fecha.</summary>
    public void Escolher(PatrulhaUnidade tropa)
    {
        if (tropa != null)
        {
            Escolher((TorreController)null);
            Escolher((MineiroAliadoController)null);
        }
        TropaEscolhida = tropa;
        Marcar(Marcando.Nada);
        if (tropa == null) return;

        string nome = tropa.GetComponent<UnidadeController>().NomePrefab, simbolo = SimboloDe(nome);
        _nomeTropa.text = RacasDoMenu.De((TipoRaca)_raca).tropas.FirstOrDefault(t => RacasDoMenu.Simbolo(t.criatura) == simbolo).nome ?? simbolo ?? nome;
        MostrarAlvoDaTropa();
        _alcance.transform.position = tropa.transform.position;
        _alcance.DefinirRaio(tropa.GetComponent<SistemaIAUnidade>().alcanceDeteccao);
    }

    private void Marcar(Marcando oQue)
    {
        _marcando = oQue;
        _marcados.Clear();
        _apertouEm = null;
        _recusouAte = 0f;
        MostrarTropa();
    }

    /// <summary>Um toque no mapa enquanto se marca o posto ou a rota. Falso se a tropa não pode ficar ali.</summary>
    public bool MarcarPonto(Vector2 ponto)
    {
        if (TropaEscolhida == null || _marcando == Marcando.Nada) return false;
        if (!PatrulhaUnidade.PodeFicar(ponto))
        {
            _recusouAte = Time.time + 1.5f;
            return false;
        }
        _recusouAte = 0f;
        _marcados.Add(ponto);
        if (_marcando == Marcando.Posto || _marcados.Count == PatrulhaUnidade.MaxPontos) ConcluirOrdem();
        return true;
    }

    private void ConcluirRota()
    {
        if (_marcados.Count >= 2) ConcluirOrdem();
    }

    private void ConcluirOrdem()
    {
        TropaEscolhida.Ordenar(_marcados.ToArray());
        Marcar(Marcando.Nada);
    }

    private void TrocarAlvoDaTropa()
    {
        if (TropaEscolhida == null) return;
        var ia = TropaEscolhida.GetComponent<SistemaIAUnidade>();
        ia.prioridade = AlvosDaTropa[(System.Array.FindIndex(AlvosDaTropa, a => a.alvo == ia.prioridade) + 1) % AlvosDaTropa.Length].alvo;
        MostrarAlvoDaTropa();
    }

    private void MostrarAlvoDaTropa()
    {
        var ia = TropaEscolhida.GetComponent<SistemaIAUnidade>();
        _alvoTropa.text = AlvosDaTropa.FirstOrDefault(a => a.alvo == ia.prioridade).nome ?? AlvosDaTropa[0].nome;
        _avisoTropa.text = ia.prioridade == TipoPrioridadeAlvo.Voadores && !ia.ehRanged ? "De perto não alcança quem voa" : "";
    }

    private void MostrarTropa()
    {
        bool tem = TropaEscolhida != null;
        _menuTropa.gameObject.SetActive(tem && _marcando == Marcando.Nada);
        _faixaMarcar.gameObject.SetActive(tem && _marcando != Marcando.Nada);
        _alcance.gameObject.SetActive(tem || TorreEscolhida != null);
        _linhaDaOrdem.gameObject.SetActive(tem);
        if (!tem) return;

        _alcance.transform.position = TropaEscolhida.transform.position;
        _pronto.SetActive(_marcados.Count >= 2);
        _textoMarcar.color = Time.time < _recusouAte ? SemOuro : _texto;
        Trocar(_textoMarcar, Time.time < _recusouAte ? "A tropa não consegue ficar aí" : _marcando == Marcando.Posto ? "Toque onde a tropa deve ficar" : $"Toque nos pontos da rota: {_marcados.Count} de {PatrulhaUnidade.MaxPontos}");
        Desenhar(_marcando == Marcando.Nada ? TropaEscolhida.Pontos : _marcados);
    }

    // Losango em cada ponto, ligados pela rota.
    private void Desenhar(IReadOnlyList<Vector2> pontos)
    {
        var linha = new List<Vector3>();
        foreach (Vector2 p in pontos)
        {
            linha.Add(p);
            foreach (Vector2 canto in new[] { Vector2.up * 0.35f, Vector2.right * 0.6f, Vector2.down * 0.35f, Vector2.left * 0.6f, Vector2.up * 0.35f }) linha.Add(p + canto);
            linha.Add(p);
        }
        _linhaDaOrdem.positionCount = linha.Count;
        _linhaDaOrdem.SetPositions(linha.ToArray());
    }

    /// <summary>Verdadeiro se o clique deste quadro é da tropa, não da torre.</summary>
    private bool AtualizarMenuTropa(bool colocando)
    {
        bool escolhida = TropaEscolhida != null && TropaEscolhida.GetComponent<UnidadeController>().EstaVivo;
        if (!escolhida && (_menuTropa.gameObject.activeSelf || _faixaMarcar.gameObject.activeSelf)) Escolher((PatrulhaUnidade)null); // caiu com o menu aberto
        if (escolhida && colocando) Escolher((PatrulhaUnidade)null);
        else if (escolhida && Input.GetKeyDown(KeyCode.Escape))
        {
            if (_marcando != Marcando.Nada) Marcar(Marcando.Nada);
            else Escolher((PatrulhaUnidade)null);
        }
        if (TropaEscolhida != null) MostrarTropa();
        if (colocando || Time.timeScale == 0f || Camera.main == null) return false;

        if (_marcando != Marcando.Nada)
        {
            // Vale ao soltar: arrastar o mapa não marca ponto.
            if (Input.GetMouseButtonDown(0)) _apertouEm = SobreAHud() ? (Vector2?)null : Input.mousePosition;
            if (Input.GetMouseButtonUp(0) && _apertouEm is Vector2 de && ((Vector2)Input.mousePosition - de).magnitude < Screen.height * TremidaDaMao) MarcarPonto(Camera.main.ScreenToWorldPoint(Input.mousePosition));
            return true;
        }
        if (!Input.GetMouseButtonDown(0) || SobreAHud()) return false;
        PatrulhaUnidade tocada = TropaEm(Camera.main.ScreenToWorldPoint(Input.mousePosition));
        if (tocada != null || TropaEscolhida != null) Escolher(tocada);
        return tocada != null || ReliquiaDoJogador.Marcar(Camera.main.ScreenToWorldPoint(Input.mousePosition), RaioDoToque);
    }

    /// <summary>A tropa do jogador neste ponto do mapa; se houver várias, a mais perto do toque.</summary>
    public static PatrulhaUnidade TropaEm(Vector2 ponto) =>
        FindObjectsByType<PatrulhaUnidade>(FindObjectsSortMode.None)
            .Select(t => (tropa: t, longe: Vector2.Distance(ponto, (Vector2)t.transform.position + Vector2.up * AlturaDoPeito)))
            .Where(t => t.longe <= RaioDoToque && t.tropa.TryGetComponent(out UnidadeController u) && u.EstaVivo && u.faccao == Faccao.Jogador)
            .OrderBy(t => t.longe).FirstOrDefault().tropa;
}
