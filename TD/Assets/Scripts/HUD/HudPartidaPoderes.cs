using System.Collections.Generic;
using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Os 4 poderes da raça, na beira esquerda. Abrem pelo nível e descansam depois de usados.</summary>
public partial class HudPartida
{
    private const int LadoDoPoder = 104, EntrePoderes = 114, XDoPoder = 66, YDoPoder = 470;
    private static readonly KeyCode[] TeclasDosPoderes = { KeyCode.Q, KeyCode.W, KeyCode.E, KeyCode.R };
    private static readonly Color PoderApagado = new Color(.3f, .28f, .32f);

    private class BotaoDePoder
    {
        public TalentNodeEntry no;
        public PoderDoJogador.Regra regra;
        public bool aberto;
        public float prontoEm;
        public Image descanso, destaque;
        public Text conta;
    }

    private readonly List<BotaoDePoder> _poderes = new();
    private readonly List<Vector2> _mira = new();
    private BotaoDePoder _mirando;
    private RectTransform _faixaPoder;
    private Text _textoPoder;
    private IndicadorAlcanceTorre2D _circuloPoder;
    private Vector2? _miraApertou;
    private string _recusa;
    private float _recusaAte;

    private void MontarPoderes(TipoRaca raca)
    {
        TalentTreeDatabase banco = ModificadoresPartidaTalentos.CarregarDatabaseOuNull(null);
        int nivel = PerfilJogadorAtivo.TemPerfilAtivo && PerfilJogadorAtivo.Dados != null ? PerfilJogadorAtivo.Dados.ObterNivelRaca(raca) : 1;
        RectTransform p = Canto("Poderes", 0f, 0.5f);
        foreach (TalentNodeEntry no in banco != null ? banco.ObterPoderes(raca) : new TalentNodeEntry[0])
        {
            if (PoderDoJogador.De(no.id) is not { } regra) continue;
            int i = _poderes.Count, y = YDoPoder + i * EntrePoderes - 100;
            var b = new BotaoDePoder { no = no, regra = regra, aberto = nivel >= no.nivelMinimoRaca };
            Image icone = Quadro(p, no.icone, y);
            b.descanso = Quadro(p, no.icone, y);
            b.descanso.color = b.aberto ? new Color(.12f, .1f, .14f, .82f) : PoderApagado;
            (b.descanso.type, b.descanso.fillMethod, b.descanso.fillOrigin, b.descanso.fillAmount) = (Image.Type.Filled, Image.FillMethod.Vertical, (int)Image.OriginVertical.Top, b.aberto ? 0f : 1f);
            b.destaque = Figura(p, "selecionado", XDoPoder, y, true);
            (b.destaque.rectTransform.sizeDelta, b.destaque.rectTransform.anchoredPosition) = (Vector2.one * 130f, new Vector2(XDoPoder - 65, 65 - y));
            b.destaque.gameObject.SetActive(false);
            Clicavel(p, "Poder" + (i + 1), XDoPoder, y, LadoDoPoder, icone, () => UsarPoder(i));
            b.conta = Escrever(p, b.aberto ? "" : "Nv " + no.nivelMinimoRaca, XDoPoder, y, b.aberto ? 48 : 30, _texto, TextAnchor.MiddleCenter);
            if (b.aberto)
            {
                Retangulo(p, XDoPoder - 50, y - 50, 22, 24, _contorno);
                Retangulo(p, XDoPoder - 48, y - 48, 18, 20, _placa);
                Escrever(p, TeclasDosPoderes[i].ToString(), XDoPoder - 39, y - 38, 20, _texto, TextAnchor.MiddleCenter, false);
            }
            _poderes.Add(b);
        }

        _faixaPoder = Faixa("FaixaPoder", out _textoPoder);
        BotaoDaFaixa(_faixaPoder, "Cancelar", 380, () => Mirar(null)).name = "CancelarPoder";
        _circuloPoder = new GameObject("MiraDoPoder").AddComponent<IndicadorAlcanceTorre2D>();
        Mirar(null);
    }

    private static Image Quadro(Transform p, Sprite s, int y)
    {
        Image i = Peca<Image>(p, "Poder", XDoPoder - LadoDoPoder / 2, y - LadoDoPoder / 2, LadoDoPoder, LadoDoPoder);
        (i.sprite, i.raycastTarget) = (s, false);
        return i;
    }

    /// <summary>Mesmo efeito do clique ou da tecla (0 a 3).</summary>
    public void UsarPoder(int i)
    {
        if (i >= _poderes.Count || Time.timeScale == 0f) return;
        BotaoDePoder b = _poderes[i];
        if (!b.aberto || Time.time < b.prontoEm) return;
        if (_mirando == b) { Mirar(null); return; }
        if (b.regra.pede.Length > 0) { Mirar(b); return; }
        Mirar(null);
        if (b.regra.recusa(_mira) is { } motivo) { if (NotificacaoToastUI.Instance != null) NotificacaoToastUI.Instance.Mostrar(motivo); }
        else Soltar(b);
    }

    private void Soltar(BotaoDePoder b)
    {
        b.regra.usar(_mira.ToList());
        b.prontoEm = Time.time + ReliquiaDoJogador.EsperaDoPoder(b.regra.espera);
        Mirar(null);
    }

    private void Mirar(BotaoDePoder b)
    {
        (_mirando, _miraApertou, _recusaAte) = (b, null, 0f);
        _mira.Clear();
        _faixaPoder.gameObject.SetActive(b != null);
        _circuloPoder.gameObject.SetActive(b != null);
        foreach (BotaoDePoder q in _poderes) q.destaque.gameObject.SetActive(q == b);
        if (b == null) return;
        if (ServicoColocacaoUnidade.Instancia != null) ServicoColocacaoUnidade.Instancia.CancelarColocacao();
        if (ServicoColocacaoTorre.Instancia != null) ServicoColocacaoTorre.Instancia.CancelarColocacao();
        Escolher((TorreController)null);
        Escolher((PatrulhaUnidade)null);
        Escolher((MineiroAliadoController)null);
        _circuloPoder.DefinirRaio(b.regra.raio);
    }

    /// <summary>Um toque no mapa com o poder na mão. Falso se ali não pode.</summary>
    public bool MarcarPoder(Vector2 onde)
    {
        if (_mirando == null) return false;
        _mira.Add(onde);
        if (_mirando.regra.recusa(_mira) is { } motivo)
        {
            _mira.RemoveAt(_mira.Count - 1);
            (_recusa, _recusaAte) = (motivo, Time.time + 1.5f);
            return false;
        }
        _recusaAte = 0f;
        if (_mira.Count == _mirando.regra.pede.Length) Soltar(_mirando);
        return true;
    }

    /// <summary>Verdadeiro enquanto o clique no mapa é do poder.</summary>
    private bool AtualizarPoderes(bool colocando)
    {
        for (int i = 0; i < _poderes.Count; i++)
        {
            BotaoDePoder b = _poderes[i];
            if (Input.GetKeyDown(TeclasDosPoderes[i])) UsarPoder(i);
            if (!b.aberto) continue;
            float falta = Mathf.Max(0f, b.prontoEm - Time.time);
            b.descanso.fillAmount = falta / ReliquiaDoJogador.EsperaDoPoder(b.regra.espera);
            Trocar(b.conta, falta > 0f ? Mathf.CeilToInt(falta).ToString() : "");
        }
        if (_mirando == null) return false;
        if (colocando || Input.GetKeyDown(KeyCode.Escape)) { Mirar(null); return !colocando; }
        bool nao = Time.time < _recusaAte;
        _textoPoder.color = nao ? SemOuro : _texto;
        Trocar(_textoPoder, nao ? _recusa : _mirando.regra.pede[_mira.Count]);
        if (Time.timeScale == 0f || Camera.main == null) return true;
        _circuloPoder.transform.position = (Vector2)Camera.main.ScreenToWorldPoint(Input.mousePosition);
        if (Input.GetMouseButtonDown(0)) _miraApertou = SobreAHud() ? (Vector2?)null : Input.mousePosition;
        if (Input.GetMouseButtonUp(0) && _miraApertou is Vector2 de && ((Vector2)Input.mousePosition - de).magnitude < Screen.height * TremidaDaMao) MarcarPoder(Camera.main.ScreenToWorldPoint(Input.mousePosition));
        return true;
    }
}
