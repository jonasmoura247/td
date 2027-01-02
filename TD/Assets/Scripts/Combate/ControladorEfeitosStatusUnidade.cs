using System.Collections;
using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Veneno e fogo grudados na unidade: o dano por segundo, a cor e a marca no corpo.</summary>
[RequireComponent(typeof(UnidadeController))]
public class ControladorEfeitosStatusUnidade : MonoBehaviour
{
    private class Efeito
    {
        public DefinicaoDanoPorTempoSO def;
        public int ticks;
        public float forca;
        public Coroutine rotina;
        public EfeitoVisual marca;
    }

    private UnidadeController _unidade;
    private SpriteRenderer[] _renderers;
    private Color[] _coresBase;
    private Color _tinta = Color.white;

    private readonly Dictionary<TipoEfeitoStatusDot, Efeito> _ativos = new();

    private void Awake() => _unidade = GetComponent<UnidadeController>();
    private void OnDisable() => Limpar();

    public bool Tem(TipoEfeitoStatusDot tipo) => _ativos.ContainsKey(tipo);

    /// <summary>Gruda o efeito ou repõe a duração. Se o outro já estiver no corpo, os dois viram explosão.</summary>
    /// <param name="forca">Multiplica o dano por segundo (torre melhorada).</param>
    /// <param name="ticks">0 = a duração cheia.</param>
    public void AplicarOuRenovar(DefinicaoDanoPorTempoSO definicao, float forca = 1f, int ticks = 0)
    {
        if (definicao == null || _unidade == null || !_unidade.EstaVivo)
            return;

        TipoEfeitoStatusDot tipo = definicao.tipoEfeito;
        if (TryGetComponent(out ResistenciaDano r) && (tipo == TipoEfeitoStatusDot.Veneno ? r.EhImuneVeneno : r.EhImuneFogo) || ItensDeHeroi.Imune(_unidade, tipo)) return;
        if (tipo == TipoEfeitoStatusDot.Queimadura && TryGetComponent(out ElementosDaUnidade elementos) && elementos.AoPegarFogo() || !_unidade.EstaVivo) return;

        TipoEfeitoStatusDot outro = tipo == TipoEfeitoStatusDot.Veneno ? TipoEfeitoStatusDot.Queimadura : TipoEfeitoStatusDot.Veneno;
        if (_ativos.TryGetValue(outro, out Efeito presente))
        {
            Combinacoes.Explodir(_unidade, Mathf.Max(forca, presente.forca));
            return;
        }

        // Renovar só repõe a duração: recomeçar a contagem faria uma torre rápida nunca queimar.
        if (!_ativos.TryGetValue(tipo, out Efeito e))
        {
            _ativos[tipo] = e = new Efeito();
            bool veneno = tipo == TipoEfeitoStatusDot.Veneno;
            e.marca = EfeitoVisual.Tocar(veneno ? "tox" : "queima", transform.position, veneno ? 8f : 10f, 2, float.MaxValue, 0f, transform);
        }
        (e.def, e.forca, e.ticks) = (definicao, Mathf.Max(forca, e.forca), Mathf.Max(e.ticks, ticks > 0 ? ticks : tipo == TipoEfeitoStatusDot.Veneno ? HabilidadeDoJogador.DuracaoDoVeneno(_unidade, definicao.quantidadeTicks) : definicao.quantidadeTicks + Mathf.RoundToInt(ItensDeHeroi.MaisFogo(_unidade) / definicao.intervaloSegundos)));
        Pintar();
        e.rotina ??= StartCoroutine(TirarVida(tipo, e));
    }

    /// <summary>Passa o que resta do efeito para quem está perto e ainda não tem. Devolve quantos pegaram.</summary>
    public int Espalhar(TipoEfeitoStatusDot tipo, float raio)
    {
        if (!_ativos.TryGetValue(tipo, out Efeito e)) return 0;
        (DefinicaoDanoPorTempoSO def, float forca, int ticks) = (e.def, e.forca, e.ticks); // passar adiante pode explodir e limpar este
        int pegaram = 0;
        if (ticks <= 0) return 0;
        foreach (UnidadeController u in Combinacoes.Vizinhos(transform.position, raio, _unidade.faccao))
        {
            if (u == _unidade || !u.EstaVivo) continue;
            ControladorEfeitosStatusUnidade dele = De(u);
            if (dele.Tem(tipo)) continue;
            dele.AplicarOuRenovar(def, forca, ticks);
            pegaram++;
        }
        return pegaram;
    }

    public static ControladorEfeitosStatusUnidade De(UnidadeController u) =>
        u.TryGetComponent(out ControladorEfeitosStatusUnidade c) ? c : u.gameObject.AddComponent<ControladorEfeitosStatusUnidade>();

    public void Limpar()
    {
        foreach (TipoEfeitoStatusDot tipo in _ativos.Keys.ToArray()) Tirar(tipo);
    }

    public void Limpar(TipoEfeitoStatusDot tipo)
    {
        if (Tem(tipo)) Tirar(tipo);
    }

    /// <summary>Cor dos elementos (frio, óleo...) por cima da cor do veneno e do fogo.</summary>
    public void Tingir(Color cor)
    {
        _tinta = cor;
        Pintar();
    }

    private void Tirar(TipoEfeitoStatusDot tipo)
    {
        Efeito e = _ativos[tipo];
        _ativos.Remove(tipo);
        if (e.rotina != null) StopCoroutine(e.rotina);
        if (e.marca != null) Destroy(e.marca.gameObject);
        Pintar();
    }

    private IEnumerator TirarVida(TipoEfeitoStatusDot tipo, Efeito e)
    {
        while (e.ticks > 0)
        {
            yield return new WaitForSeconds(e.def.intervaloSegundos / (tipo == TipoEfeitoStatusDot.Veneno && ElementosDaUnidade.Tem(_unidade, Elemento.Sangramento) ? 2f : 1f)); // pela ferida o veneno corre em dobro
            e.ticks--;
            if (!_unidade.EstaVivo) yield break;
            int dano = Mathf.Max(1, Mathf.RoundToInt(e.def.danoPorTick * e.forca * HabilidadeDoJogador.DanoPorTempo(_unidade, tipo)));
            ServicoAplicacaoDano.Aplicar(_unidade, transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDoDano(tipo)), dispararProcsRunaBestiario: false, golpe: false);
        }
        e.rotina = null;
        if (_ativos.TryGetValue(tipo, out Efeito atual) && atual == e) Tirar(tipo);
    }

    public static TipoDanoCombate TipoDoDano(TipoEfeitoStatusDot dot) =>
        dot == TipoEfeitoStatusDot.Queimadura ? TipoDanoCombate.Fogo : TipoDanoCombate.Veneno;

    private void Pintar()
    {
        if (_renderers == null)
        {
            _renderers = GetComponentsInChildren<SpriteRenderer>(true).Where(s => !s.name.Contains("Aura")).ToArray();
            _coresBase = System.Array.ConvertAll(_renderers, s => s.color);
        }
        Color fator = _ativos.Values.Where(e => e.def != null).Aggregate(_tinta, (c, e) => c * e.def.corTint);
        for (int i = 0; i < _renderers.Length; i++)
            if (_renderers[i] != null) _renderers[i].color = _coresBase[i] * fator;
    }
}
