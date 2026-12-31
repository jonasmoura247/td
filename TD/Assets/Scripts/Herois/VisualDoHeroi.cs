using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>
/// Junta o corpo do mercenário com as peças que ele leva em uma folha só: queda, clarão e dança funcionam como em qualquer unidade.
/// As camadas ficam em Resources/Herois/[nome]/ e têm todas o mesmo recorte: o do corpo.
/// </summary>
public static class VisualDoHeroi
{
    private static readonly LugarDoItem[] DeBaixoParaCima = { LugarDoItem.Calca, LugarDoItem.Bota, LugarDoItem.Armadura, LugarDoItem.Elmo, LugarDoItem.Escudo, LugarDoItem.Arma };
    private static readonly Dictionary<string, DadosAnimacaoCriatura> Prontos = new Dictionary<string, DadosAnimacaoCriatura>();

    /// <param name="set">O item de cada <see cref="LugarDoItem"/>, na ordem; null onde não há nada.</param>
    public static DadosAnimacaoCriatura Montar(string heroi, IReadOnlyList<string> set)
    {
        string pasta = $"Herois/{heroi}/", chave = heroi + "|" + string.Join("|", set);
        if (Prontos.TryGetValue(chave, out DadosAnimacaoCriatura pronto) && pronto != null && pronto.quadros[0] != null) return pronto;
        var corpo = Resources.Load<DadosAnimacaoCriatura>(pasta + "corpo");
        if (corpo == null) return null;

        Texture2D folha = corpo.quadros[0].texture;
        Color32[] cor = folha.GetPixels32();
        foreach (LugarDoItem lugar in DeBaixoParaCima)
        {
            if (set[(int)lugar] == null) continue;
            var camada = Resources.Load<Texture2D>(pasta + set[(int)lugar]);
            Color32[] por = camada.GetPixels32();
            for (int i = 0; i < cor.Length; i++) if (por[i].a > 0) cor[i] = por[i];
            Resources.UnloadAsset(camada); // cada folha ocupa dezenas de MB
        }
        var tudo = new Texture2D(folha.width, folha.height, TextureFormat.RGBA32, true) { filterMode = FilterMode.Point, mipMapBias = folha.mipMapBias, name = chave };
        tudo.SetPixels32(cor);
        tudo.Apply(true, true);

        Sprite Trocar(Sprite s) => Sprite.Create(tudo, s.rect, s.pivot / s.rect.size, s.pixelsPerUnit, 0, SpriteMeshType.FullRect);
        DadosAnimacaoCriatura novo = Object.Instantiate(corpo);
        (novo.name, novo.quadros, novo.danca) = (chave, corpo.quadros.Select(Trocar).ToArray(), corpo.danca.Select(Trocar).ToArray());
        return Prontos[chave] = novo;
    }
}
