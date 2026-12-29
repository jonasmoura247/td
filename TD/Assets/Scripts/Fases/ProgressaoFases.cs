using System;
using System.Collections.Generic;

[Serializable]
public class ProgressaoFases
{
    public List<string> fasesVencidas = new List<string>();

    public bool FaseVencida(string faseId)
    {
        if (string.IsNullOrEmpty(faseId)) return false;
        return fasesVencidas != null && fasesVencidas.Contains(faseId);
    }

    /// <summary>
    /// Retorna true se a fase está desbloqueada, ou seja, o pré-requisito foi vencido
    /// (ou não existe pré-requisito).
    /// </summary>
    public bool FaseDesbloqueada(string fasePreRequisito)
    {
        if (string.IsNullOrEmpty(fasePreRequisito)) return true;
        return FaseVencida(fasePreRequisito);
    }

    public void RegistrarVitoria(string faseId)
    {
        if (string.IsNullOrEmpty(faseId)) return;
        if (fasesVencidas == null) fasesVencidas = new List<string>();
        if (!fasesVencidas.Contains(faseId))
            fasesVencidas.Add(faseId);
    }

    /// <summary>Ouro do perfil por vencer a fase ("gelo_3"); vale também ao repetir. As mais avançadas pagam mais.</summary>
    public static int OuroDaVitoria(string faseId) =>
        int.TryParse((faseId ?? "").Split('_')[^1], out int n) ? 100 + 20 * n : 100;

    public void Normalizar()
    {
        if (fasesVencidas == null)
            fasesVencidas = new List<string>();
    }
}
