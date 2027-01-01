using UnityEngine;

/// <summary>Só visual: toca a queda da criatura (ou deixa a carga no chão), desbota e some.</summary>
public class CorpoCaindo : MonoBehaviour
{
    private const float TempoNoChao = 0.8f;
    private const float TempoDesbotando = 0.7f;

    private DadosAnimacaoCriatura _dados;
    private SpriteRenderer _sprite;
    private AcaoCriatura _acao;
    private int _direcao;
    private float _tempo = -ImpactoDoGolpe.TravaForte; // segura claro no golpe final antes de cair
    private Material _normal;

    public static CorpoCaindo Criar(DadosAnimacaoCriatura dados, int direcao, SpriteRenderer origem, AcaoCriatura acao = AcaoCriatura.Morrer, bool jaCaido = false)
    {
        var go = new GameObject("Corpo");
        go.transform.SetPositionAndRotation(origem.transform.position, origem.transform.rotation);
        go.transform.localScale = origem.transform.lossyScale;

        var sprite = go.AddComponent<SpriteRenderer>();
        sprite.sharedMaterial = acao == AcaoCriatura.Morrer ? ClaraoDeDano.Claro(0) : origem.sharedMaterial;
        sprite.color = origem.color;
        sprite.sortingLayerID = origem.sortingLayerID;
        sprite.sortingOrder = origem.sortingOrder;
        float comeco = jaCaido ? dados.Obter(acao).Duracao : 0f;
        sprite.sprite = dados.Quadro(acao, direcao, comeco);

        var corpo = go.AddComponent<CorpoCaindo>();
        corpo._dados = dados;
        corpo._tempo += comeco;
        corpo._acao = acao;
        corpo._direcao = direcao;
        corpo._sprite = sprite;
        corpo._normal = origem.sharedMaterial;
        return corpo;
    }

    private void Update()
    {
        _tempo += Time.deltaTime;
        if (_tempo < 0f) return;
        _sprite.sharedMaterial = _normal;
        _sprite.sprite = _dados.Quadro(_acao, _direcao, _tempo);

        float sobra = _dados.Obter(_acao).Duracao + TempoNoChao + TempoDesbotando - _tempo;
        Color cor = _sprite.color;
        cor.a = Mathf.Clamp01(sobra / TempoDesbotando);
        _sprite.color = cor;
        if (sobra <= 0f) Destroy(gameObject);
    }
}
