using System.Collections.Generic;
using UnityEngine;

/// <summary>
/// O que acontece quando dois tipos de dano se encontram no mesmo inimigo:
/// veneno + fogo explode; fogo + físico racha a armadura; veneno + físico passa o veneno; magia espalha veneno e fogo.
/// As de frio, choque, óleo, sangue e água estão em <see cref="ElementosDaUnidade"/>; as de tornado e flecha, em <see cref="AreaDeEfeito"/>.
/// </summary>
public static class Combinacoes
{
    public const int DanoDaExplosao = 60;
    public const float RaioDaExplosao = 3.7f, RaioDoContagio = 3f, RaioDaMagia = 4.5f, TempoRachada = 4f;
    public const int GolpeForte = 20, DanoDoEstilhaco = 80, DanoDaCorrente = 20;
    public const float RaioDoEstilhaco = 4.2f, RaioDaCorrente = 5f, TempoAtordoada = 1.2f;

    /// <summary>Chance de o golpe físico atordoar quem está com choque.</summary>
    public static float ChanceDeAtordoar = 0.25f;

    private const float AlturaDoAviso = 3.9f, PausaEntreAvisos = 1f;
    private static readonly Dictionary<string, float> UltimoAviso = new();
    private static readonly Collider2D[] Achados = new Collider2D[64];

    /// <summary>Chamado depois de cada golpe que passou da armadura.</summary>
    public static void AoLevarGolpe(UnidadeController u, TipoDanoCombate tipo, int dano = 0)
    {
        if (tipo != TipoDanoCombate.Fisico && tipo != TipoDanoCombate.Magico) return;
        if (tipo == TipoDanoCombate.Fisico && dano >= GolpeForte) Estilhacar(u, false);
        if (u.EstaVivo && ElementosDaUnidade.Tem(u, Elemento.Choque)) ComChoque(u, tipo, dano);
        if (!u.EstaVivo || !u.TryGetComponent(out ControladorEfeitosStatusUnidade efeitos)) return;

        if (tipo == TipoDanoCombate.Magico)
        {
            int espalhou = efeitos.Espalhar(TipoEfeitoStatusDot.Veneno, RaioDaMagia) + efeitos.Espalhar(TipoEfeitoStatusDot.Queimadura, RaioDaMagia);
            if (espalhou > 0) Avisar(u, "Magia espalhou!", new Color32(196, 156, 255, 255));
            return;
        }
        if (efeitos.Tem(TipoEfeitoStatusDot.Veneno) && efeitos.Espalhar(TipoEfeitoStatusDot.Veneno, RaioDoContagio) > 0)
            Avisar(u, "Veneno passou!", new Color32(180, 236, 68, 255));
        if (efeitos.Tem(TipoEfeitoStatusDot.Queimadura) && u.TryGetComponent(out ResistenciaDano armadura) && armadura.Rachar(TempoRachada))
            Avisar(u, "Armadura rachada!", new Color32(255, 154, 52, 255));
    }

    private static void ComChoque(UnidadeController u, TipoDanoCombate tipo, int dano)
    {
        if (tipo == TipoDanoCombate.Magico)
        {
            ElementosDaUnidade.De(u).Tirar(Elemento.Choque);
            EfeitoVisual.Tocar("estalo", u.transform.position, 15f, 40);
            Avisar(u, "Magia dupla!", new Color32(196, 156, 255, 255));
            ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.Criar(dano, tipo), false, golpe: false);
        }
        else if (Random.value < ChanceDeAtordoar && EstadoDaUnidade.De(u).Atordoar(TempoAtordoada))
        {
            EfeitoVisual.Tocar("estalo", u.transform.position, 13f, 40);
            Avisar(u, "Atordoou!", ElementosDaUnidade.Raio);
        }
    }

    /// <summary>Quebra quem está congelado e fere em volta. O canhão ainda racha a armadura dos vizinhos.</summary>
    public static void Estilhacar(UnidadeController u, bool canhao)
    {
        if (!u.TryGetComponent(out ElementosDaUnidade e) || !e.Congelada) return;
        e.Descongelar();
        int dano = Mathf.RoundToInt(DanoDoEstilhaco * ReliquiaDoJogador.ForcaDoEstilhaco(u));
        Vector3 onde = u.transform.position;
        EfeitoVisual.Tocar("estilhaco", onde, 15f, 40);
        TremorDaCamera.Tremer();
        Avisar(u, canhao ? "Armadura furada!" : "Estilhaçou!", ElementosDaUnidade.Gelo);
        foreach (UnidadeController v in Vizinhos(onde, RaioDoEstilhaco, u.faccao))
        {
            if (v == u) continue;
            if (canhao && v.TryGetComponent(out ResistenciaDano armadura)) armadura.Rachar(TempoRachada);
            Ferir(v, dano / 2, ElementosDaUnidade.Gelo);
        }
        Ferir(u, dano, ElementosDaUnidade.Gelo, true);
    }

    /// <summary>O raio pula de molhado em molhado: seca, fere e deixa todos com choque.</summary>
    public static void Corrente(UnidadeController inicio)
    {
        var fila = new List<UnidadeController> { inicio };
        for (int i = 0; i < fila.Count; i++)
            foreach (UnidadeController v in Vizinhos(fila[i].transform.position, RaioDaCorrente, inicio.faccao))
            {
                if (fila.Contains(v) || !ElementosDaUnidade.Tem(v, Elemento.Molhado)) continue;
                fila.Add(v);
                Ligar(fila[i].transform.position, v.transform.position);
            }
        Avisar(inicio, fila.Count > 1 ? "Raio em corrente!" : "Eletrocutou!", ElementosDaUnidade.Raio);
        foreach (UnidadeController u in fila)
        {
            ElementosDaUnidade e = ElementosDaUnidade.De(u);
            e.Tirar(Elemento.Molhado);
            Ferir(u, DanoDaCorrente, ElementosDaUnidade.Raio);
            e.Grudar(Elemento.Choque);
        }
    }

    /// <summary>O desenho do raio esticado entre dois pontos.</summary>
    public static void Ligar(Vector3 de, Vector3 ate, Color? cor = null)
    {
        const float Comprimento = 3f; // do desenho, em unidades
        Vector2 d = ate - de;
        int partes = Mathf.Max(1, Mathf.RoundToInt(d.magnitude / Comprimento)); // emendado, para não esticar os pixels
        for (int i = 0; i < partes; i++)
        {
            if (EfeitoVisual.Tocar("raio", de + (Vector3)d * i / partes + Vector3.up * TiroDeTorre.AlturaDoPeito, 14f, 150, 0.35f) is not EfeitoVisual r) return;
            r.Pintar(cor ?? Color.white);
            r.transform.rotation = Quaternion.Euler(0f, 0f, Mathf.Atan2(d.y, d.x) * Mathf.Rad2Deg);
            r.transform.localScale = new Vector3(d.magnitude / partes / Comprimento, 1f, 1f);
        }
    }

    /// <summary>Dano de combinação: a armadura não segura e não puxa outra combinação.</summary>
    public static void Ferir(UnidadeController u, int dano, Color cor, bool forte = false) =>
        ServicoAplicacaoDano.Aplicar(u, u.transform.position, dano, PedidoDanoFlutuante.CriarComCorOverride(dano, TipoDanoCombate.Elemental, cor, forte), dispararProcsRunaBestiario: false, golpe: false);

    /// <summary>Gasta o veneno e o fogo de todos em volta em uma explosão só.</summary>
    public static void Explodir(UnidadeController centro, float forca, string aviso = "Veneno + fogo!")
    {
        Vector3 onde = centro.transform.position;
        float tamanho = HabilidadeDoJogador.TamanhoDaExplosao;
        List<UnidadeController> alvos = Vizinhos(onde, RaioDaExplosao * tamanho, centro.faccao);
        if (!alvos.Contains(centro)) alvos.Add(centro);
        foreach (UnidadeController a in alvos)
            if (a.TryGetComponent(out ControladorEfeitosStatusUnidade e)) e.Limpar();

        EfeitoVisual.Apagar("gas", onde, RaioDaExplosao);
        if (EfeitoVisual.Tocar("combo", onde, 17f, 32) is EfeitoVisual v) v.Pintar(Color.white, tamanho);
        TiroDeTorre.MarcarChao(onde, new Color(0.75f, 1f, 0.2f), 1.6f, 1f);
        TremorDaCamera.Tremer();
        Avisar(centro, aviso, new Color32(255, 226, 74, 255));

        int dano = Mathf.RoundToInt(DanoDaExplosao * forca) + EfeitoCarvaoEnxofreSalitre.DanoExtra();
        foreach (UnidadeController a in alvos)
            ServicoAplicacaoDano.Aplicar(a, a.transform.position, dano, PedidoDanoFlutuante.Criar(dano, TipoDanoCombate.ExplosaoAlquimica, critico: true), dispararProcsRunaBestiario: false);
    }

    /// <summary>Quem está vivo, do mesmo lado, dentro do círculo deitado no chão (na tela ele é uma elipse).</summary>
    public static List<UnidadeController> Vizinhos(Vector2 onde, float raio, Faccao lado)
    {
        var lista = new List<UnidadeController>();
        int n = Physics2D.OverlapCircle(onde, raio + 1f, ContactFilter2D.noFilter, Achados);
        for (int i = 0; i < n; i++)
        {
            var u = Achados[i].GetComponentInParent<UnidadeController>();
            if (u == null || !u.EstaVivo || u.faccao != lado || lista.Contains(u)) continue;
            Vector2 d = (Vector2)u.transform.position - onde;
            if (new Vector2(d.x, d.y * 2f).magnitude <= raio) lista.Add(u);
        }
        return lista;
    }

    /// <summary>Palavra que sobe em cima da unidade.</summary>
    public static void Avisar(UnidadeController u, string texto, Color cor)
    {
        // Em grupo a mesma combinação sai várias vezes: um aviso por segundo basta.
        if (UltimoAviso.TryGetValue(texto, out float antes) && Time.time >= antes && Time.time < antes + PausaEntreAvisos) return;
        UltimoAviso[texto] = Time.time;
        TextoDanoFlutuante.Criar(u.transform.position + Vector3.up * AlturaDoAviso, texto, cor, 40, 1.4f);
    }
}
