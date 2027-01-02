using UnityEngine;

public enum Elemento { Frio, Choque, Oleo, Sangramento, Molhado }

/// <summary>Frio, choque, óleo, sangramento e água no corpo da unidade, e o que um faz com o outro.</summary>
[RequireComponent(typeof(UnidadeController))]
public class ElementosDaUnidade : MonoBehaviour
{
    public const int FriosParaCongelar = 3, DanoDoCorte = 4, CorteAndando = 3, DanoAoCauterizar = 60;
    public const float Duracao = 5f, TempoCongelada = 2.5f, DanoComChoque = 1.25f, RitmoComFrio = 0.6f, RitmoComOleo = 0.7f;

    public static readonly Color32 Gelo = new(164, 232, 255, 255), Raio = new(255, 226, 74, 255), Sangue = new(255, 108, 92, 255), Fogo = new(255, 154, 52, 255);

    private static readonly (string marca, float fps, Color cor)[] Visual =
    {
        ("frio", 9f, new Color(.55f, .78f, 1f)), ("choque", 12f, new Color(.78f, .9f, 1f)), ("oleo", 9f, new Color(.55f, .5f, .62f)),
        ("sangra", 12f, new Color(1f, .74f, .74f)), ("molhado", 10f, new Color(.7f, .83f, 1f))
    };

    private readonly float[] _ate = new float[Visual.Length];
    private readonly EfeitoVisual[] _marcas = new EfeitoVisual[Visual.Length];
    private UnidadeController _unidade;
    private int _frios;
    private float _congeladaAte, _proximoCorte;

    public bool Congelada => Time.time < _congeladaAte;
    public bool Tem(Elemento e) => Time.time < _ate[(int)e];

    public static bool Tem(UnidadeController u, Elemento e) => u.TryGetComponent(out ElementosDaUnidade x) && x.Tem(e);
    public static ElementosDaUnidade De(UnidadeController u) => u.TryGetComponent(out ElementosDaUnidade x) ? x : u.gameObject.AddComponent<ElementosDaUnidade>();

    private void Awake() => _unidade = GetComponent<UnidadeController>();

    private void OnDisable()
    {
        for (int i = 0; i < _ate.Length; i++) Tirar((Elemento)i);
    }

    public void Aplicar(Elemento e)
    {
        if (!_unidade.EstaVivo) return;
        ControladorEfeitosStatusUnidade dots = ControladorEfeitosStatusUnidade.De(_unidade);
        bool queima = dots.Tem(TipoEfeitoStatusDot.Queimadura);
        switch (e)
        {
            case Elemento.Frio:
                if (Congelada || ItensDeHeroi.ImuneAoGelo(_unidade)) return;
                _frios = Tem(Elemento.Frio) ? _frios + 1 : 1;
                if ((Tem(Elemento.Molhado) || _frios >= FriosParaCongelar) && Congelar()) return;
                break;
            case Elemento.Molhado:
                if (Congelada) return;
                dots.Limpar(TipoEfeitoStatusDot.Queimadura);
                if (Tem(Elemento.Frio) && Congelar()) return;
                if (Tem(Elemento.Choque)) { Combinacoes.Corrente(_unidade); return; }
                break;
            case Elemento.Choque:
                if (Tem(Elemento.Oleo)) Acender();
                if (Tem(Elemento.Molhado)) { Combinacoes.Corrente(_unidade); return; }
                break;
            case Elemento.Oleo when queima || Tem(Elemento.Choque):
                Acender();
                return;
            case Elemento.Sangramento when queima:
                dots.Limpar(TipoEfeitoStatusDot.Queimadura);
                Cauterizar();
                return;
        }
        Grudar(e);
    }

    /// <summary>Só a marca, sem combinar com nada.</summary>
    public void Grudar(Elemento e)
    {
        if (!_unidade.EstaVivo) return;
        int i = (int)e;
        if (e == Elemento.Sangramento && !Tem(e)) _proximoCorte = Time.time + 1f;
        _ate[i] = Time.time + Duracao + (e == Elemento.Frio ? ItensDeHeroi.MaisGelo(_unidade) : 0);
        if (_marcas[i] == null) _marcas[i] = EfeitoVisual.Tocar(Visual[i].marca, transform.position, Visual[i].fps, 2, float.MaxValue, 0f, transform);
        Mostrar();
    }

    public void Tirar(Elemento e)
    {
        int i = (int)e;
        _ate[i] = 0f;
        if (_marcas[i] == null) return;
        Destroy(_marcas[i].gameObject);
        _marcas[i] = null;
        Mostrar();
    }

    /// <summary>O fogo chegou no corpo. Verdadeiro se ele se gastou aqui e a unidade não fica queimando.</summary>
    public bool AoPegarFogo()
    {
        if (Congelada || Tem(Elemento.Molhado))
        {
            bool gelo = Congelada;
            Descongelar();
            Tirar(Elemento.Molhado);
            if (gelo) Grudar(Elemento.Molhado);
            EfeitoVisual.Tocar("vapor", transform.position, 11f, 40);
            Combinacoes.Avisar(_unidade, gelo ? "Derreteu!" : "Apagou!", Gelo);
            return true;
        }
        if (Tem(Elemento.Sangramento))
        {
            Cauterizar();
            return true;
        }
        Tirar(Elemento.Frio);
        if (Tem(Elemento.Oleo)) Acender();
        return false;
    }

    public void Descongelar()
    {
        if (!Congelada) return;
        _congeladaAte = 0f;
        EstadoDaUnidade.De(_unidade).Soltar();
        Mostrar();
    }

    /// <summary>Falso se ainda descansa do último atordoamento.</summary>
    public bool Congelar()
    {
        float tempo = TempoCongelada + ItensDeHeroi.MaisGelo(_unidade);
        if (!EstadoDaUnidade.De(_unidade).Atordoar(tempo, "gelado")) return false; // ainda descansa do último
        _congeladaAte = Time.time + tempo;
        Tirar(Elemento.Frio);
        Tirar(Elemento.Molhado);
        Mostrar();
        Combinacoes.Avisar(_unidade, "Congelou!", Gelo);
        return true;
    }

    private void Acender()
    {
        Tirar(Elemento.Oleo);
        AreaDeEfeito.Criar(TipoArea.Fogo, transform.position, 2.6f, 3f);
        Combinacoes.Avisar(_unidade, "Incêndio!", Fogo);
    }

    private void Cauterizar()
    {
        Tirar(Elemento.Sangramento);
        EfeitoVisual.Tocar("fogo", transform.position, 18f, 30);
        Combinacoes.Avisar(_unidade, "Queimou a ferida!", Sangue);
        Combinacoes.Ferir(_unidade, DanoAoCauterizar, Sangue, true);
    }

    private void Update()
    {
        if (Tem(Elemento.Sangramento) && Time.time >= _proximoCorte)
        {
            _proximoCorte = Time.time + 1f;
            bool anda = TryGetComponent(out Rigidbody2D rb) && rb.linearVelocity.sqrMagnitude > 0.05f;
            Combinacoes.Ferir(_unidade, DanoDoCorte * (anda ? CorteAndando : 1), Sangue);
        }
        for (int i = 0; i < _ate.Length; i++)
            if (_marcas[i] != null && !Tem((Elemento)i)) Tirar((Elemento)i);
        if (_congeladaAte > 0f && !Congelada)
        {
            _congeladaAte = 0f;
            Mostrar();
        }
    }

    private void Mostrar()
    {
        Color cor = Congelada ? Visual[0].cor : Color.white;
        for (int i = 0; i < _ate.Length; i++)
            if (Tem((Elemento)i)) cor *= Visual[i].cor;
        ControladorEfeitosStatusUnidade.De(_unidade).Tingir(cor);
        float ritmo = (Tem(Elemento.Frio) ? RitmoComFrio * ReliquiaDoJogador.PassoNoFrio(_unidade) : 1f) * (Tem(Elemento.Oleo) ? RitmoComOleo : 1f);
        if (ItensDeHeroi.ImuneAoGelo(_unidade)) ritmo = 1f; // o óleo suja, mas não segura
        if (ritmo < 1f || TryGetComponent<EstadoDaUnidade>(out _)) EstadoDaUnidade.De(_unidade).RitmoDosElementos = ritmo;
    }
}
