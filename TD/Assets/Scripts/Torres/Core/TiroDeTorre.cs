using System.Collections.Generic;
using UnityEngine;

/// <summary>Dardo, bola de fogo ou veneno: sai da boca da arma, persegue o alvo e acerta um (dardo) ou a área toda.</summary>
public class TiroDeTorre : MonoBehaviour
{
    public const float AlturaDoPeito = 0.95f;
    private const float RaioDoFogo = 2.35f, RaioDoVeneno = 2.65f;

    private TipoTorre _tipo;
    private Transform _alvo;
    private Vector3 _saida, _fim;
    private int _dano;
    private float _forca, _u, _duracao;
    private DefinicaoDanoPorTempoSO _efeito;
    private SpriteRenderer _sprite;

    private float Arco => _tipo == TipoTorre.Besta ? 0f : _tipo == TipoTorre.Fogo ? 0.45f : 1.05f;

    public static TiroDeTorre Criar(Vector3 saida, Transform alvo, TipoTorre tipo, int dano, DefinicaoDanoPorTempoSO efeito, float forca)
    {
        var t = new GameObject("TiroDeTorre").AddComponent<TiroDeTorre>();
        t._sprite = t.gameObject.AddComponent<SpriteRenderer>();
        t._sprite.sortingOrder = OrdemPorProfundidade.AcimaDeTudo;
        (t._tipo, t._alvo, t._saida, t._fim, t._dano, t._efeito, t._forca) = (tipo, alvo, saida, alvo.position, dano, efeito, forca);
        float velocidade = tipo == TipoTorre.Besta ? 19f : tipo == TipoTorre.Fogo ? 12.5f : 10f;
        t._duracao = Mathf.Max(0.1f, Vector2.Distance(saida, alvo.position) / velocidade);
        if (tipo == TipoTorre.Besta) FlechaNoMapa.Por(t.gameObject, dano);
        t.Mover();
        return t;
    }

    private void Update()
    {
        _u += Time.deltaTime / _duracao;
        if (_u < 1f) { Mover(); return; }
        if (_alvo != null) _fim = _alvo.position;
        Acertar();
        Destroy(gameObject);
    }

    private void Mover()
    {
        if (_alvo != null) _fim = _alvo.position; // se ele morrer no caminho, cai onde ele estava
        Vector3 d = _fim + Vector3.up * AlturaDoPeito - _saida;
        transform.position = _saida + d * _u + Vector3.up * (Arco * 4f * _u * (1f - _u));

        var rumo = new Vector2(d.x, d.y + Arco * 4f * (1f - 2f * _u));
        _sprite.sprite = _tipo == TipoTorre.Besta ? Dardo(PerfilJogadorAtivo.Raca, rumo)
            : FolhaDeSprites.Um(FolhaDeSprites.Efeitos, $"{_tipo.ToString().ToLowerInvariant()}_d{Direcao(rumo):00}_q{(int)(Time.time * 12f) % (_tipo == TipoTorre.Fogo ? 4 : 2)}");
    }

    private static int Direcao(Vector2 rumo)
    {
        float x = rumo.x, y = -rumo.y, passo = 2f * Mathf.PI / VisualTorre.Direcoes;
        return Mathf.RoundToInt(Mathf.Repeat(Mathf.Atan2(x - 2f * y, x + 2f * y), 2f * Mathf.PI) / passo) % VisualTorre.Direcoes;
    }

    /// <summary>O dardo da raça (a bala, no anão) apontado para onde voa.</summary>
    public static Sprite Dardo(TipoRaca raca, Vector2 rumo) =>
        FolhaDeSprites.Um(FolhaDeSprites.Efeitos, raca == TipoRaca.Anao ? "bala_d00_q0" : $"dardo_{raca.ToString().ToLowerInvariant()}_d{Direcao(rumo):00}_q0");

    private void Acertar()
    {
        if (_tipo == TipoTorre.Besta)
        {
            EfeitoVisual.Tocar("golpe", _fim, 18f, 9);
            if (_alvo != null && _alvo.TryGetComponent(out UnidadeController u))
            {
                if (PerfilJogadorAtivo.Raca == TipoRaca.Anao) Combinacoes.Estilhacar(u, true);
                if (Ferir(u, TipoDanoCombate.Fisico)) GetComponent<FlechaNoMapa>().Levar(u);
            }
            return;
        }

        bool fogo = _tipo == TipoTorre.Fogo;
        List<UnidadeController> alvos = Combinacoes.Vizinhos(_fim, fogo ? RaioDoFogo : RaioDoVeneno, Faccao.Inimigo);
        AreaDeEfeito.Criar(fogo ? TipoArea.Fogo : TipoArea.Veneno, _fim, 1.6f, fogo ? 1.9f : 1f, fere: false);
        // Se vai virar combinação, a explosão grande toma o lugar da comum.
        if (!fogo) EfeitoVisual.Tocar("gas", _fim, 15f, 8);
        else if (!alvos.Exists(a => a.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(TipoEfeitoStatusDot.Veneno)))
        {
            EfeitoVisual.Tocar("fogo", _fim, 16f, 16);
            EfeitoVisual.Tocar("chama", _fim, 10f, 6, 1.6f, 0.35f);
            MarcarChao(_fim, new Color(1f, 0.7f, 0.2f), 1f, 0.7f);
        }
        foreach (UnidadeController u in alvos)
        {
            if (!Ferir(u, fogo ? TipoDanoCombate.Fogo : TipoDanoCombate.Veneno)) continue;
            if (_efeito != null && u.EstaVivo) ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(_efeito, _forca);
        }
    }

    private bool Ferir(UnidadeController u, TipoDanoCombate tipo)
    {
        if (!ServicoAplicacaoDano.Aplicar(u, u.transform.position, _dano, PedidoDanoFlutuante.Criar(_dano, tipo), dispararProcsRunaBestiario: true, tiro: true)) return false;
        ModificadoresPartidaTalentos.NoTiroDeTorre(u);
        return true;
    }

    /// <summary>O clarão da explosão no chão e a marca de queimado que fica uns segundos.</summary>
    public static void MarcarChao(Vector3 onde, Color luz, float tamanhoDaLuz, float tamanhoDaMarca)
    {
        luz.a = 0.28f;
        foreach (string faixa in new[] { "luzfora", "luzdentro" })
            if (EfeitoVisual.Tocar(faixa, onde, 1f, -1, 0.2f) is EfeitoVisual l) l.Pintar(luz, tamanhoDaLuz);
        if (EfeitoVisual.Tocar("marcafica", onde, 1f, -1, 3.4f, 0.12f) is EfeitoVisual m) m.Pintar(Color.white, tamanhoDaMarca);
        if (EfeitoVisual.Tocar("marcasome", onde, 5f, -1, 0f, 3.4f) is EfeitoVisual s) s.Pintar(Color.white, tamanhoDaMarca);
    }
}
