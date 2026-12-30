using UnityEngine;

/// <summary>Só visual: toca a queda da criatura, desbota e some.</summary>
public class CorpoCaindo : MonoBehaviour
{
    private const float TempoNoChao = 0.8f;
    private const float TempoDesbotando = 0.7f;

    private DadosAnimacaoCriatura _dados;
    private SpriteRenderer _sprite;
    private int _direcao;
    private float _tempo = -ImpactoDoGolpe.TravaForte; // segura claro no golpe final antes de cair
    private Material _normal;

    public static CorpoCaindo Criar(DadosAnimacaoCriatura dados, int direcao, SpriteRenderer origem)
    {
        var go = new GameObject("Corpo");
        go.transform.SetPositionAndRotation(origem.transform.position, origem.transform.rotation);
        go.transform.localScale = origem.transform.lossyScale;

        var sprite = go.AddComponent<SpriteRenderer>();
        sprite.sharedMaterial = ClaraoDeDano.Claro(0);
        sprite.color = origem.color;
        sprite.sortingLayerID = origem.sortingLayerID;
        sprite.sortingOrder = origem.sortingOrder;
        sprite.sprite = dados.Quadro(AcaoCriatura.Morrer, direcao, 0f);

        var corpo = go.AddComponent<CorpoCaindo>();
        corpo._dados = dados;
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
        _sprite.sprite = _dados.Quadro(AcaoCriatura.Morrer, _direcao, _tempo);

        float sobra = _dados.Obter(AcaoCriatura.Morrer).Duracao + TempoNoChao + TempoDesbotando - _tempo;
        Color cor = _sprite.color;
        cor.a = Mathf.Clamp01(sobra / TempoDesbotando);
        _sprite.color = cor;
        if (sobra <= 0f) Destroy(gameObject);
    }
}
