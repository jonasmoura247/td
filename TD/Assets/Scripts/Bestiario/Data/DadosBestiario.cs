using System;
using System.Collections.Generic;

[Serializable]
public class BestiarioCriaturaProgresso
{
    public string criaturaId;
    public int mortes;
}

[Serializable]
public class BestiarioRunaEquipada
{
    public string runaId;
    public string criaturaId;
}

[Serializable]
public class ChefeVencido
{
    public string chefeId;
    public int vitorias;
    /// <summary>Vezes seguidas sem a relíquia dele cair.</summary>
    public int semReliquia;
}

[Serializable]
public class DadosBestiario
{
    public List<BestiarioCriaturaProgresso> progressoPorCriatura = new List<BestiarioCriaturaProgresso>();
    public List<ChefeVencido> chefes = new List<ChefeVencido>();
    /// <summary>Runas que caíram dos chefes e não estão em nenhuma criatura. A mesma pode aparecer mais de uma vez.</summary>
    public List<string> runasGuardadas = new List<string>();
    /// <summary>Legado: runas compradas com pontos. Ao carregar, viram runas guardadas.</summary>
    public List<string> runasLiberadas = new List<string>();
    public List<BestiarioRunaEquipada> runasEquipadas = new List<BestiarioRunaEquipada>();
}
