using System.Linq;
using UnityEngine;
using UnityEngine.UI;

/// <summary>Clicar no mineiro ou no lenhador mostra e melhora quanto ele traz.</summary>
public partial class HudPartida
{
    private const int AlturaMenuMineiro = 220;
    private static readonly Color CorDaMadeira = new Color32(222, 164, 104, 255);

    private RectTransform _menuMineiro;
    private Text _nomeMineiro, _traz, _precoMineiro, _mineiroNoMaximo;
    private GameObject _melhorarMineiro;
    private int _madeiraMostrada = -1;

    public MineiroAliadoController MineiroEscolhido { get; private set; }

    private void MontarMenuMineiro()
    {
        _menuMineiro = CaixaDeMenu("MenuMineiro", AlturaMenuMineiro, out _nomeMineiro);
        _melhorarMineiro = OpcaoComPreco(_menuMineiro, "Melhorar", "MelhorarMineiro", 100, () => { if (MineiroEscolhido != null && MineiroEscolhido.Melhorar()) Escolher(MineiroEscolhido); }, out _precoMineiro);
        _mineiroNoMaximo = Escrever(_menuMineiro, "Nível máximo", LarguraDoMenu / 2, 100, 30, _suave, TextAnchor.MiddleCenter);
        _traz = Escrever(_menuMineiro, "", LarguraDoMenu / 2, 172, 24, _suave, TextAnchor.MiddleCenter);
        Escolher((MineiroAliadoController)null);
    }

    /// <summary>Abre o menu deste trabalhador; null fecha.</summary>
    public void Escolher(MineiroAliadoController mineiro)
    {
        if (mineiro != null)
        {
            Escolher((TorreController)null);
            Escolher((PatrulhaUnidade)null);
        }
        MineiroEscolhido = mineiro;
        _menuMineiro.gameObject.SetActive(mineiro != null);
        if (mineiro == null) return;

        bool noMaximo = mineiro.Nivel >= ColetaRegras.NivelMaximo;
        (int min, int max) = ColetaRegras.Faixa(mineiro.Nivel);
        bool ouro = mineiro.Fazendo == MineiroAliadoController.Trabalho.Ouro;
        _nomeMineiro.text = $"{(ouro ? "Mineiro" : "Lenhador")} {mineiro.Nivel}";
        _traz.text = $"Traz de {min} a {max} de {(ouro ? "ouro" : "madeira")}";
        _melhorarMineiro.SetActive(!noMaximo);
        _mineiroNoMaximo.gameObject.SetActive(noMaximo);
        _precoMineiro.text = ColetaRegras.CustoDaMelhoria.ToString();
        PosicionarMenu(_menuMineiro, mineiro.GetComponent<SpriteRenderer>().bounds);
    }

    /// <summary>Verdadeiro se o clique deste quadro é do trabalhador.</summary>
    private bool AtualizarMenuMineiro(bool colocando)
    {
        bool escolhido = MineiroEscolhido != null && MineiroEscolhido.EstaVivo;
        if (_menuMineiro.gameObject.activeSelf && (!escolhido || colocando || Input.GetKeyDown(KeyCode.Escape))) Escolher((MineiroAliadoController)null);
        if (MineiroEscolhido != null) _precoMineiro.color = _ouroMostrado >= ColetaRegras.CustoDaMelhoria ? Dourado : SemOuro;
        if (colocando || _marcando != Marcando.Nada || !Input.GetMouseButtonDown(0) || Time.timeScale == 0f || Camera.main == null || SobreAHud()) return false;

        MineiroAliadoController tocado = MineiroEm(Camera.main.ScreenToWorldPoint(Input.mousePosition));
        if (tocado != null || MineiroEscolhido != null) Escolher(tocado);
        return tocado != null;
    }

    /// <summary>O trabalhador neste ponto do mapa. Quem está dentro da mina não aparece, então não se toca.</summary>
    public static MineiroAliadoController MineiroEm(Vector2 ponto) =>
        FindObjectsByType<MineiroAliadoController>(FindObjectsSortMode.None)
            .Where(m => m.EstaVivo && !m.DentroDaMina && Vector2.Distance(ponto, (Vector2)m.transform.position + Vector2.up * AlturaDoPeito) <= RaioDoToque)
            .OrderBy(m => Vector2.Distance(ponto, m.transform.position)).FirstOrDefault();
}
