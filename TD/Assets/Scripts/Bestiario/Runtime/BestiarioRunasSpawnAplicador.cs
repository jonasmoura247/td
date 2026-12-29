using System.Collections.Generic;
using UnityEngine;

public static class BestiarioRunasSpawnAplicador
{
    public static void Aplicar(GameObject instancia, UnidadeController uc, BestiarioDatabase database)
    {
        database = BestiarioCatalogoUtil.CarregarOuNull(database);
        if (instancia == null || uc == null || database == null)
            return;
        if (!PerfilJogadorAtivo.TemPerfilAtivo || PerfilJogadorAtivo.Dados == null)
            return;

        var ident = instancia.GetComponent<IdentificadorBestiarioInimigo>();
        if (ident == null || string.IsNullOrEmpty(ident.CriaturaId))
            return;

        PerfilJogadorAtivo.Dados.NormalizarBestiario();
        List<string> postas = BestiarioRegras.RunasNaCriatura(PerfilJogadorAtivo.Dados.bestiario, ident.CriaturaId);
        if (postas.Count == 0)
            return;

        if (!instancia.TryGetComponent(out RunaEstadoInimigo st))
            st = instancia.AddComponent<RunaEstadoInimigo>();
        st.Veneno = database.venenoDaRuna;
        st.Runas.Clear();
        foreach (string id in postas)
            if (database.ObterRuna(id) is BestiarioRunaDef runa) st.Runas.Add(runa);
    }
}
