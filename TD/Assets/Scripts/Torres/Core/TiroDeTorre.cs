using System.Collections.Generic;
using UnityEngine;

/// <summary>O que sai da boca da arma: persegue o alvo e acerta um (dardo, raio) ou a área toda.</summary>
public class TiroDeTorre : MonoBehaviour
{
    public const float AlturaDoPeito = 0.95f;
    private const float RaioDoFogo = 2.35f, RaioDoVeneno = 2.65f, RaioDoGelo = 1.9f, RaioDoTornado = 1.4f;
    public const int SaltosDoRaio = 2;
    public const float RaioDoSalto = 4.5f, TempoDoTornado = 3f, TempoDaPoca = 4f;

    private const float LongeDoAlvo = 3.5f; // mais que o raio de qualquer explosão

    private TipoTorre _tipo;
    private Transform _alvo;
    private Vector3 _saida, _fim;
    private int _dano;
    private float _forca, _u, _duracao;
    private DefinicaoDanoPorTempoSO _efeito;
    private SpriteRenderer _sprite;

    private float Arco => _tipo switch { TipoTorre.Fogo => 0.45f, TipoTorre.Veneno or TipoTorre.Oleo => 1.05f, _ => 0f };

    private static float Velocidade(TipoTorre tipo) => tipo switch { TipoTorre.Raio => 400f, TipoTorre.Besta => 19f, TipoTorre.Gelo => 16f, TipoTorre.Fogo => 12.5f, _ => 10f };

    public static TiroDeTorre Criar(Vector3 saida, Transform alvo, TipoTorre tipo, int dano, DefinicaoDanoPorTempoSO efeito, float forca)
    {
        var t = new GameObject("TiroDeTorre").AddComponent<TiroDeTorre>();
        t._sprite = t.gameObject.AddComponent<SpriteRenderer>();
        t._sprite.sortingOrder = OrdemPorProfundidade.AcimaDeTudo;
        (t._tipo, t._alvo, t._saida, t._fim, t._dano, t._efeito, t._forca) = (tipo, alvo, saida, alvo.position, dano, efeito, forca);
        t._duracao = Mathf.Max(tipo == TipoTorre.Raio ? 0.01f : 0.1f, Vector2.Distance(saida, alvo.position) / Velocidade(tipo));
        if (tipo == TipoTorre.Besta) FlechaNoMapa.Por(t.gameObject, dano);
        t.Mover();
        return t;
    }

    /// <summary>Vai cair longe do alvo.</summary>
    public void Desviar()
    {
        float g = Random.value * 2f * Mathf.PI;
        (_alvo, _fim) = (null, _fim + new Vector3(Mathf.Cos(g), Mathf.Sin(g)) * LongeDoAlvo);
        TextoDanoFlutuante.Criar(_saida + Vector3.up * 2f, "Errou!", Color.white, 34, 0.9f);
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
        int passo = (int)(Time.time * 12f);
        _sprite.sprite = _tipo switch
        {
            TipoTorre.Besta => Dardo(PerfilJogadorAtivo.Raca, rumo),
            TipoTorre.Raio => null, // o raio liga os dois pontos de uma vez
            TipoTorre.Vento => FolhaDeSprites.Um(FolhaDeSprites.Tiros, $"vento_q{passo % 6:00}"),
            TipoTorre.Gelo or TipoTorre.Oleo => FolhaDeSprites.Um(FolhaDeSprites.Tiros, $"{_tipo.ToString().ToLowerInvariant()}_d{Direcao(rumo):00}_q{passo % 2:00}"),
            _ => FolhaDeSprites.Um(FolhaDeSprites.Efeitos, $"{_tipo.ToString().ToLowerInvariant()}_d{Direcao(rumo):00}_q{passo % (_tipo == TipoTorre.Fogo ? 4 : 2)}")
        };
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
        switch (_tipo)
        {
            case TipoTorre.Raio: Eletrocutar(); return;
            case TipoTorre.Gelo: Gelar(); return;
            case TipoTorre.Vento:
                FerirArea(RaioDoTornado, TipoDanoCombate.Fisico);
                AreaDeEfeito.Criar(TipoArea.Tornado, _fim, RaioDoTornado, TempoDoTornado);
                return;
            case TipoTorre.Oleo:
                EfeitoVisual.Tocar("splash", _fim, 14f, 12);
                FerirArea(RaioDoVeneno, TipoDanoCombate.Elemental);
                AreaDeEfeito.Criar(TipoArea.Oleo, _fim, RaioDoVeneno, TempoDaPoca);
                return;
        }
        if (_tipo == TipoTorre.Besta)
        {
            EfeitoVisual.Tocar("golpe", _fim, 18f, 9);
            if (_alvo != null && _alvo.TryGetComponent(out UnidadeController u))
            {
                if (PerfilJogadorAtivo.Raca == TipoRaca.Anao) Combinacoes.Estilhacar(u, true);
                if (Ferir(u, TipoDanoCombate.Fisico)) GetComponent<FlechaNoMapa>().Levar(u);
            }
            if (HabilidadeDoJogador.CargaDoCanhao > 0f)
            {
                if (EfeitoVisual.Tocar("fogo", _fim, 18f, 24) is EfeitoVisual fogoDoCanhao) fogoDoCanhao.Pintar(Color.white, .8f);
                foreach (UnidadeController v in Combinacoes.Vizinhos(_fim, RaioDoFogo, Faccao.Inimigo))
                    if (_alvo == null || v.transform != _alvo) Ferir(v, TipoDanoCombate.Fisico, Mathf.Max(1, Mathf.RoundToInt(_dano * HabilidadeDoJogador.CargaDoCanhao)));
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

    // Acerta o alvo e salta para quem estiver perto, cada vez mais fraco.
    private void Eletrocutar()
    {
        Vector3 de = _saida - Vector3.up * AlturaDoPeito;
        var ja = new List<UnidadeController>();
        UnidadeController u = _alvo != null ? _alvo.GetComponent<UnidadeController>() : null;
        if (u == null) Combinacoes.Ligar(de, _fim);
        for (int salto = 0; u != null && salto <= SaltosDoRaio; salto++)
        {
            Vector3 aqui = u.transform.position;
            Combinacoes.Ligar(de, aqui);
            EfeitoVisual.Tocar("estalo", aqui, 15f, 40);
            ja.Add(u);
            if (Ferir(u, TipoDanoCombate.Elemental, Mathf.Max(1, _dano * (SaltosDoRaio + 1 - salto) / (SaltosDoRaio + 1))) && u.EstaVivo) ElementosDaUnidade.De(u).Aplicar(Elemento.Choque);
            de = aqui;
            u = null;
            float perto = float.MaxValue;
            foreach (UnidadeController v in Combinacoes.Vizinhos(aqui, RaioDoSalto, Faccao.Inimigo))
                if (!ja.Contains(v) && Vector2.Distance(aqui, v.transform.position) < perto) (u, perto) = (v, Vector2.Distance(aqui, v.transform.position));
        }
    }

    private void Gelar()
    {
        EfeitoVisual.Tocar("jorra_gelo", _fim + Vector3.up * AlturaDoPeito * 0.5f, 16f, 12);
        foreach (UnidadeController u in FerirArea(RaioDoGelo, TipoDanoCombate.Elemental)) ElementosDaUnidade.De(u).Aplicar(Elemento.Frio);
    }

    /// <summary>Quem levou o golpe e continua vivo.</summary>
    private List<UnidadeController> FerirArea(float raio, TipoDanoCombate tipo) =>
        Combinacoes.Vizinhos(_fim, raio, Faccao.Inimigo).FindAll(u => Ferir(u, tipo) && u.EstaVivo);

    private bool Ferir(UnidadeController u, TipoDanoCombate tipo) => Ferir(u, tipo, _dano);

    private bool _partido;

    private bool Ferir(UnidadeController u, TipoDanoCombate tipo, int dano)
    {
        bool critico = ReliquiaDoJogador.Critico();
        if (critico) dano = Mathf.RoundToInt(dano * ReliquiaDoJogador.CriticoDaTorre);
        if (!ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, tipo, critico), dispararProcsRunaBestiario: true, tiro: true, de: _saida)) return false;
        ModificadoresPartidaTalentos.NoTiroDeTorre(u);
        HabilidadeDoJogador.NoTiroDeTorre(u);
        if (!_partido && ReliquiaDoJogador.OutroAlvoDaTorre(u) is UnidadeController outro)
        {
            _partido = true; // o pedaço não se parte de novo
            Ferir(outro, tipo, Mathf.Max(1, dano / 2));
            _partido = false;
        }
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
