using UnityEngine;

/// <summary>Vai junto com a flecha: pega fogo, veneno ou se espalha conforme a área que ela atravessa.</summary>
public class FlechaNoMapa : MonoBehaviour
{
    public const int Copias = 8;
    private const float Alcance = 7f, Velocidade = 16f, Acerto = 0.8f;

    private int _dano;
    private bool _fogo, _veneno, _copiou;
    private Vector2 _reta; // só a cópia voa reto; a flecha normal é levada pelo próprio tiro
    private float _andou;

    public static FlechaNoMapa Por(GameObject tiro, int dano)
    {
        var f = tiro.AddComponent<FlechaNoMapa>();
        f._dano = dano;
        return f;
    }

    private void Update()
    {
        if (_reta != Vector2.zero && Voar()) return;
        foreach (AreaDeEfeito a in AreaDeEfeito.Ativas)
        {
            if (!a.Cobre(transform.position)) continue;
            if (a.TemFogo) Pegar(ref _fogo, "queima");
            if (a.TemVeneno) Pegar(ref _veneno, "tox");
            if (!a.EhTornado || _copiou) continue;
            _copiou = true;
            Espalhar(a.transform.position + Vector3.up * TiroDeTorre.AlturaDoPeito);
        }
    }

    private void Pegar(ref bool tem, string marca)
    {
        if (tem) return;
        tem = true;
        if (EfeitoVisual.Tocar(marca, transform.position, 12f, 40, 5f, 0f, transform) is EfeitoVisual e) e.Desvio = Vector3.down * 0.6f; // o desenho nasce do pé
    }

    private void Espalhar(Vector3 centro)
    {
        int copias = HabilidadeDoJogador.CopiasNoTornado(Copias);
        for (int i = 0; i < copias; i++)
        {
            float volta = (i + 0.5f) * 2f * Mathf.PI / copias;
            var reta = new Vector2(Mathf.Cos(volta), Mathf.Sin(volta) / 2f);
            var go = new GameObject("CopiaDeFlecha");
            go.transform.position = centro;
            var s = go.AddComponent<SpriteRenderer>();
            (s.sprite, s.sortingOrder) = (TiroDeTorre.Dardo(PerfilJogadorAtivo.Raca, reta), OrdemPorProfundidade.AcimaDeTudo);
            FlechaNoMapa f = Por(go, Mathf.Max(1, _dano / 2));
            (f._reta, f._copiou) = (reta, true);
            if (_fogo) f.Pegar(ref f._fogo, "queima");
            if (_veneno) f.Pegar(ref f._veneno, "tox");
        }
    }

    /// <summary>Verdadeiro se a cópia acabou.</summary>
    private bool Voar()
    {
        Vector2 passo = _reta * (Velocidade * Time.deltaTime);
        transform.position += (Vector3)passo;
        _andou += passo.magnitude;
        var perto = Combinacoes.Vizinhos((Vector2)transform.position + Vector2.down * TiroDeTorre.AlturaDoPeito, Acerto, Faccao.Inimigo);
        if (perto.Count == 0 && _andou < Alcance) return false;
        if (perto.Count > 0)
        {
            EfeitoVisual.Tocar("golpe", perto[0].transform.position, 18f, 9);
            ServicoAplicacaoDano.Aplicar(perto[0], perto[0].transform.position, _dano, PedidoDanoFlutuante.Criar(_dano, TipoDanoCombate.Fisico), dispararProcsRunaBestiario: true, tiro: true);
            Levar(perto[0]);
        }
        Destroy(gameObject);
        return true;
    }

    /// <summary>A flecha acertou: passa o fogo e o veneno que pegou no caminho.</summary>
    public void Levar(UnidadeController u)
    {
        if (u == null || !u.EstaVivo) return;
        ControladorEfeitosStatusUnidade c = ControladorEfeitosStatusUnidade.De(u);
        if (_fogo) c.AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TipoEfeitoStatusDot.Queimadura));
        if (_veneno) c.AplicarOuRenovar(DefinicaoDanoPorTempoSO.Padrao(TipoEfeitoStatusDot.Veneno));
    }
}
