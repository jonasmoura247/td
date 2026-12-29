using System.Collections;
using System.Linq;
using UnityEngine;

/// <summary>
/// Base de todos os mobs inimigos do mundo (não-Goblins).
/// Garante facção Inimigo, multiplicador de dano configurável e
/// ponto de extensão para comportamentos únicos por criatura.
/// </summary>
public class MobController : UnidadeController
{
    private const float NovaTentativa = 0.25f;

    [Header("Configurações do Mob")]
    [SerializeField] protected float multiplicadorDano = 1f;

    protected int bonusDanoFixo = 0;
    private float _proximaHabilidade;

    /// <summary>Chance (0 a 1) de a habilidade acontecer em cada oportunidade.</summary>
    [System.NonSerialized] public float chance = 1f;

    protected bool Sorte() => Random.value < chance;

    /// <summary>Segundos entre dois usos da habilidade.</summary>
    protected virtual float Recarga => 0f;

    /// <summary>Usa a habilidade. Falso se não havia em quem usar: tenta de novo logo.</summary>
    protected virtual bool UsarHabilidade() => false;

    protected Faccao OutroLado => faccao == Faccao.Inimigo ? Faccao.Jogador : Faccao.Inimigo;

    protected override void Awake()
    {
        faccao = Faccao.Inimigo;
        base.Awake();
    }

    protected virtual void Update()
    {
        if (Recarga > 0f && estaVivo) TentarHabilidade();
    }

    protected bool TentarHabilidade()
    {
        if (Time.time < _proximaHabilidade) return false;
        bool usou = UsarHabilidade();
        _proximaHabilidade = Time.time + (usou ? Recarga : NovaTentativa);
        return usou;
    }

    public virtual int GetDanoFinal()
    {
        return Mathf.RoundToInt(danoBase * multiplicadorDano) + bonusDanoFixo;
    }

    public override int GetDanoAtaque() => AplicarModificadoresTalentosDano(GetDanoFinal());

    /// <summary>Quantos da mesma espécie estão por perto, sem contar este.</summary>
    protected int Bando(float raio) => Combinacoes.Vizinhos(transform.position, raio, faccao).Count(u => u != this && u.GetType() == GetType());

    protected TorreController TorreParaEnfeiticar(float raio) =>
        FindObjectsByType<TorreController>(FindObjectsSortMode.None)
            .Where(t => t.PodeEnfeiticar && Vector2.Distance(t.transform.position, transform.position) <= raio)
            .OrderBy(t => Vector2.Distance(t.transform.position, transform.position)).FirstOrDefault();

    /// <summary>Joga um efeito até o alvo e avisa quando chega.</summary>
    protected IEnumerator Jogar(string efeito, Transform alvo, float altura, float segundos, System.Action chegou)
    {
        EfeitoVisual voando = EfeitoVisual.Tocar(efeito, transform.position + Vector3.up, 10f, 140, segundos + 0.1f);
        Vector3 saida = transform.position + Vector3.up * 1.4f;
        for (float t = 0f; t < segundos; t += Time.deltaTime)
        {
            if (alvo == null) break;
            if (voando != null) voando.transform.position = Vector3.Lerp(saida, alvo.position + Vector3.up * altura, t / segundos);
            yield return null;
        }
        if (voando != null) Destroy(voando.gameObject);
        if (alvo != null) chegou();
    }
}
