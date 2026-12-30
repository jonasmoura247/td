using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Abre a mina e planta as árvores de corte em lugar livre, o mais perto possível do castelo. Mesmo mapa, mesmos lugares.</summary>
public class SpawnOuro : MonoBehaviour
{
    public const int Arvores = 5;
    private const int SemConstrucao = 4;
    private const float Passo = 1.5f, LongeDoCastelo = 10f, EntreArvores = 4.5f, Folga = 2f, AltoDoMato = 7f, PertoDoCastelo = 30f;

    // Largura e altura no chão; a mina ocupa mais para trás do que para a frente da porta.
    private static readonly Vector2 PeDaMina = new Vector2(8.4f, 4.6f), MeioDaMina = new Vector2(0f, 0.4f), PeDaArvore = new Vector2(3f, 1.8f);

    private static readonly Vector2 DesenhoDoCastelo = new Vector2(9f, 17f); // meia largura e altura

    private readonly List<Vector2> _ocupados = new List<Vector2>();
    private Transform[] _enfeites;
    private Vector2? _mina;
    private Rect _reservado;
    private Vector2 _tamanho = new Vector2(60f, 33.75f), _castelo; // o mapa que já vem na cena

    /// <summary>Tamanho do mapa da fase e o pedaço que fica livre para construir na frente do castelo.</summary>
    public void UsarMapa(Vector2 tamanho, Rect reservado) => (_tamanho, _reservado) = (tamanho, reservado);

    private void Start()
    {
        GameObject castelo = GameObject.FindWithTag("Castelo");
        if (castelo != null) _castelo = castelo.transform.position;
        _enfeites = FindObjectsByType<CenarioAnimado>(FindObjectsSortMode.None).SelectMany(c => c.transform.Cast<Transform>()).ToArray();
        Physics2D.SyncTransforms();

        string folha = "Recursos/" + (string.IsNullOrEmpty(FaseIdentificacao.FaseAtualId) ? "natural" : FaseIdentificacao.FaseAtualId.Split('_')[0]);
        TipoRaca raca = PerfilJogadorAtivo.TemPerfilAtivo ? PerfilJogadorAtivo.Dados.raca : TipoRaca.Goblin;
        List<Vector2> perto = Candidatos();

        if (Achar(perto, PeDaMina, MeioDaMina, 0f) is Vector2 mina)
        {
            Criar<MinaDeOuro>("Mina", mina, FolhaDeSprites.Um(folha, "mina_" + raca.ToString().ToLowerInvariant()), PeDaMina, MeioDaMina);
            _mina = mina;
            _ocupados.AddRange(new[] { mina + Vector2.left * 3f, mina, mina + Vector2.right * 3f });
        }
        for (int i = 0; i < Arvores && Achar(perto, PeDaArvore, Vector2.zero, EntreArvores) is Vector2 lugar; i++)
        {
            Criar<ArvoreDeCorte>("Arvore", lugar, null, PeDaArvore, Vector2.zero).Vestir(folha);
            _ocupados.Add(lugar);
        }
    }

    private List<Vector2> Candidatos()
    {
        var lista = new List<Vector2>();
        for (float x = -_tamanho.x / 2f + 6f; x <= _tamanho.x / 2f - 6f; x += Passo)
            for (float y = -_tamanho.y / 2f + 5f; y <= _tamanho.y / 2f - 8f; y += Passo)
                if (Vector2.Distance(new Vector2(x, y), _castelo) >= LongeDoCastelo) lista.Add(new Vector2(x, y));
        return lista.OrderBy(p => Vector2.Distance(p, _castelo)).ToList();
    }

    // Num mapa cheio de mato, aceita encostar nos enfeites; na estrada e na água, nunca.
    private Vector2? Achar(List<Vector2> perto, Vector2 pe, Vector2 meio, float entre)
    {
        foreach (bool limpo in new[] { true, false })
            foreach (Vector2 p in perto)
                if ((!limpo || Vector2.Distance(p, _castelo) <= PertoDoCastelo) && Livre(p, pe, meio, entre, limpo)) return p;
        return null;
    }

    private bool Livre(Vector2 p, Vector2 pe, Vector2 meio, float entre, bool limpo)
    {
        Vector2 margem = pe / 2f + Vector2.one * Folga;
        if (new Rect(_reservado.min - margem, _reservado.size + margem * 2f).Contains(p + meio)) return false;
        if (Escondido(p, pe.x / 2f, _castelo)) return false;
        if (_ocupados.Any(o => Vector2.Distance(o, p) < Mathf.Max(entre, pe.x / 2f))) return false;
        if (limpo && _enfeites.Any(e => Mathf.Abs(e.position.x - p.x - meio.x) < pe.x / 2f && Mathf.Abs(e.position.y - p.y - meio.y) < pe.y / 2f)) return false;
        if (_mina is Vector2 m && Tampa(p, m, PeDaMina.x) || limpo && _enfeites.Any(e => Tampa(e.position, p, pe.x))) return false;
        return ServicoColocacaoTorre.TerrenoLivre(p + meio, pe);
    }

    // Árvore ou enfeite logo na frente esconde quem está atrás.
    private static bool Tampa(Vector2 frente, Vector2 atras, float largura) =>
        Mathf.Abs(frente.x - atras.x) < largura / 2f && frente.y < atras.y && frente.y > atras.y - AltoDoMato;

    /// <summary>Atrás do desenho do castelo, onde ninguém vê.</summary>
    public static bool Escondido(Vector2 p, float meiaLargura, Vector2 castelo) =>
        p.y > castelo.y && p.y < castelo.y + DesenhoDoCastelo.y && Mathf.Abs(p.x - castelo.x) < DesenhoDoCastelo.x + meiaLargura;

    private static T Criar<T>(string nome, Vector2 onde, Sprite sprite, Vector2 pe, Vector2 meio) where T : MonoBehaviour
    {
        var go = new GameObject(nome) { layer = SemConstrucao };
        go.transform.position = onde;
        var desenho = go.AddComponent<SpriteRenderer>();
        (desenho.sprite, desenho.sortingOrder) = (sprite, OrdemPorProfundidade.Calcular(onde.y));
        var chao = go.AddComponent<CapsuleCollider2D>(); // torre e tropa não ficam em cima
        (chao.direction, chao.size, chao.offset, chao.isTrigger) = (CapsuleDirection2D.Horizontal, pe, meio, true);
        return go.AddComponent<T>();
    }
}
