using System.Collections.Generic;
using System.Linq;
using UnityEngine;

public enum TipoArea { Tornado, TornadoDeFogo, TornadoDeVeneno, Fogo, Veneno, Oleo, Gosma }

/// <summary>Tornado, incêndio, nuvem ou poça no mapa. Fere os inimigos em cima, e muda a flecha que passa por dentro.</summary>
public class AreaDeEfeito : MonoBehaviour
{
    private const float Intervalo = 0.5f, VelocidadeDoTornado = 1.6f, AlturaDoTornado = 4f, Visao = 9f;
    private const int DanoDoTornado = 4;

    private static readonly List<AreaDeEfeito> Lista = new();
    public static IReadOnlyList<AreaDeEfeito> Ativas => Lista;

    private float _raio, _ate, _proximo;
    private bool _fere;
    private EfeitoVisual _visual;
    private readonly HashSet<UnidadeController> _visitados = new();

    public TipoArea Tipo { get; private set; }
    public bool EhTornado => Tipo <= TipoArea.TornadoDeVeneno;
    public bool TemFogo => Tipo is TipoArea.Fogo or TipoArea.TornadoDeFogo;
    public bool TemVeneno => Tipo is TipoArea.Veneno or TipoArea.TornadoDeVeneno or TipoArea.Gosma;

    /// <param name="fere">Falso = só o rastro de um tiro que já feriu: serve para as combinações.</param>
    public static AreaDeEfeito Criar(TipoArea tipo, Vector2 onde, float raio, float segundos, bool fere = true)
    {
        var a = new GameObject("Area_" + tipo).AddComponent<AreaDeEfeito>();
        a.transform.position = onde;
        (a.Tipo, a._raio, a._ate, a._fere) = (tipo, raio, Time.time + segundos, fere);
        if (a.EhTornado) a.Vestir();
        else if (tipo is TipoArea.Oleo or TipoArea.Gosma) a._visual = EfeitoVisual.Tocar(tipo == TipoArea.Oleo ? "poca" : "gosma", onde, 6f, -1, segundos, 0f, a.transform);
        else if (tipo == TipoArea.Fogo && fere)
            for (int i = 0; i < 9; i++)
            {
                float volta = i * 2.4f, longe = raio * 0.8f * Mathf.Sqrt(i / 8f);
                EfeitoVisual.Tocar("chama", (Vector3)onde + new Vector3(Mathf.Cos(volta), Mathf.Sin(volta) / 2f) * longe, 10f, 3, segundos, i * 0.05f);
            }
        return a;
    }

    private void OnEnable() => Lista.Add(this);
    private void OnDisable() => Lista.Remove(this);

    private void Vestir()
    {
        if (_visual != null) Destroy(_visual.gameObject);
        _visual = EfeitoVisual.Tocar(Tipo.ToString().Replace("De", "").ToLowerInvariant(), transform.position, 14f, 3, float.MaxValue, 0f, transform);
    }

    /// <summary>O tiro, na altura em que voa, está passando por dentro?</summary>
    public bool Cobre(Vector2 tiro)
    {
        Vector2 d = tiro - (Vector2)transform.position;
        if (EhTornado) return Mathf.Abs(d.x) <= _raio && d.y > -0.5f && d.y < AlturaDoTornado;
        return new Vector2(d.x, (d.y - TiroDeTorre.AlturaDoPeito) * 2f).magnitude <= _raio;
    }

    private void Update()
    {
        if (Time.time >= _ate)
        {
            Destroy(gameObject);
            return;
        }
        if (EhTornado) Andar();
        if (!_fere || Time.time < _proximo) return;
        _proximo = Time.time + Intervalo;

        List<UnidadeController> alvos = Combinacoes.Vizinhos(transform.position, _raio, Faccao.Inimigo);
        if (Tipo == TipoArea.Tornado) Misturar(alvos);
        if (Tipo == TipoArea.Oleo)
        {
            Sujar(alvos);
            return;
        }
        foreach (UnidadeController u in alvos)
        {
            if (EhTornado) ServicoAplicacaoDano.Aplicar(u, u.transform.position, DanoDoTornado, PedidoDanoFlutuante.Criar(DanoDoTornado, TipoDanoCombate.Fisico), false, golpe: false);
            if (Tipo == TipoArea.Gosma) EstadoDaUnidade.De(u).Desacelerar(PoderDoJogador.RitmoNaGosma, Intervalo + .1f, "");
            if (u.EstaVivo && (TemFogo || TemVeneno))
                ControladorEfeitosStatusUnidade.De(u).AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TemFogo ? TipoEfeitoStatusDot.Queimadura : TipoEfeitoStatusDot.Veneno));
        }
    }

    /// <summary>Vai de inimigo em inimigo; passou por todos, recomeça.</summary>
    private void Andar()
    {
        List<UnidadeController> alvos = Combinacoes.Vizinhos(transform.position, Visao, Faccao.Inimigo);
        UnidadeController perto = alvos.Where(u => !_visitados.Contains(u)).OrderBy(u => (u.transform.position - transform.position).sqrMagnitude).FirstOrDefault();
        if (perto == null) _visitados.Clear();
        else if (Vector2.Distance(transform.position, perto.transform.position) < 0.2f) _visitados.Add(perto);
        else transform.position = Vector2.MoveTowards(transform.position, perto.transform.position, VelocidadeDoTornado * Time.deltaTime);
    }

    private bool Encosta(System.Func<AreaDeEfeito, bool> qual) => Lista.Any(a => qual(a) && Vector2.Distance(a.transform.position, transform.position) <= a._raio + _raio);
    private static bool Leva(List<UnidadeController> alvos, TipoEfeitoStatusDot t) => alvos.Any(u => u.TryGetComponent(out ControladorEfeitosStatusUnidade e) && e.Tem(t));

    /// <summary>Quem pisa na poça fica com óleo. Fogo ou choque em cima dela acende tudo de uma vez.</summary>
    private void Sujar(List<UnidadeController> alvos)
    {
        if (Encosta(a => a.TemFogo) || Leva(alvos, TipoEfeitoStatusDot.Queimadura) || alvos.Any(u => ElementosDaUnidade.Tem(u, Elemento.Choque)))
        {
            Criar(TipoArea.Fogo, transform.position, _raio, 3f);
            TextoDanoFlutuante.Criar(transform.position + Vector3.up * AlturaDoTornado, "Incêndio!", ElementosDaUnidade.Fogo, 40, 1.4f);
            Destroy(gameObject);
            enabled = false;
            return;
        }
        foreach (UnidadeController u in alvos) ElementosDaUnidade.De(u).Aplicar(Elemento.Oleo);
    }

    /// <summary>O tornado suga o fogo ou o veneno que encostar nele: do chão ou do corpo de um inimigo.</summary>
    private void Misturar(List<UnidadeController> alvos)
    {
        if (Encosta(a => a.TemFogo) || Leva(alvos, TipoEfeitoStatusDot.Queimadura)) Tipo = TipoArea.TornadoDeFogo;
        else if (Encosta(a => a.TemVeneno) || Leva(alvos, TipoEfeitoStatusDot.Veneno)) Tipo = TipoArea.TornadoDeVeneno;
        else return;
        Vestir();
        TextoDanoFlutuante.Criar(transform.position + Vector3.up * AlturaDoTornado, TemFogo ? "Tornado de fogo!" : "Tornado de veneno!", TemFogo ? ElementosDaUnidade.Fogo : new Color32(180, 236, 68, 255), 40, 1.4f);
    }
}
