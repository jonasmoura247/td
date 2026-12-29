using System.Collections.Generic;
using UnityEngine;

/// <summary>
/// O que acontece quando dois tipos de dano se encontram no mesmo inimigo:
/// veneno + fogo explode; fogo + físico racha a armadura; veneno + físico passa o veneno; magia espalha veneno e fogo.
/// </summary>
public static class Combinacoes
{
    public const int DanoDaExplosao = 60;
    public const float RaioDaExplosao = 3.7f, RaioDoContagio = 3f, RaioDaMagia = 4.5f, TempoRachada = 4f;

    private const float AlturaDoAviso = 3.9f, PausaEntreAvisos = 1f;
    private static readonly Dictionary<string, float> UltimoAviso = new();
    private static readonly Collider2D[] Achados = new Collider2D[64];

    /// <summary>Chamado depois de cada golpe que passou da armadura.</summary>
    public static void AoLevarGolpe(UnidadeController u, TipoDanoCombate tipo)
    {
        if (tipo != TipoDanoCombate.Fisico && tipo != TipoDanoCombate.Magico) return;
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

    /// <summary>Gasta o veneno e o fogo de todos em volta em uma explosão só.</summary>
    public static void Explodir(UnidadeController centro, float forca)
    {
        Vector3 onde = centro.transform.position;
        List<UnidadeController> alvos = Vizinhos(onde, RaioDaExplosao, centro.faccao);
        if (!alvos.Contains(centro)) alvos.Add(centro);
        foreach (UnidadeController a in alvos)
            if (a.TryGetComponent(out ControladorEfeitosStatusUnidade e)) e.Limpar();

        EfeitoVisual.Apagar("gas", onde, RaioDaExplosao);
        EfeitoVisual.Tocar("combo", onde, 17f, 32);
        TiroDeTorre.MarcarChao(onde, new Color(0.75f, 1f, 0.2f), 1.6f, 1f);
        TremorDaCamera.Tremer();
        Avisar(centro, "Veneno + fogo!", new Color32(255, 226, 74, 255));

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
