using System;
using System.Collections.Generic;
using UnityEngine;


/// <summary>
/// Dados de um slot de save. Cada slot representa um perfil/jogo completo.
/// Raça do jogador, gênero do chefe, progresso, etc.
/// </summary>
[Serializable]
public class DadosSlotSave
{
    /// <summary>Indice do slot (0 a 3).</summary>
    public int indiceSlot;

    /// <summary>UUID único deste save. Vincula inventário e outros dados ao perfil.</summary>
    public string uuid;

    /// <summary>Raça escolhida pelo jogador para este perfil.</summary>
    public TipoRaca raca;

    /// <summary>Gênero do chefe deste perfil.</summary>
    public GeneroChefe generoChefe;

    /// <summary>Se o slot está ocupado (tem um jogo criado).</summary>
    public bool ocupado;

    /// <summary>Data/hora da criação do perfil (formato ISO).</summary>
    public string dataCriacao;

    /// <summary>Data/hora do último save/jogo.</summary>
    public string dataUltimoJogo;

    /// <summary>Nome opcional do perfil (ex: "Meu Goblin").</summary>
    public string nomePerfil;

    /// <summary>Tempo total de jogo em segundos (para exibição).</summary>
    public float tempoJogoSegundos;

    /// <summary>Legado: lista linear de equipadas. Migrado para reliquiasPorSlot ao carregar.</summary>
    public List<string> reliquiasEquipadas = new List<string>();

    /// <summary>Relíquias que o jogador possui neste save (inventário). Não compartilhado entre slots.</summary>
    public List<string> reliquiasPossuidas = new List<string>();

    /// <summary>Cinco slots de equipamento (índice 0–4). String vazia = slot vazio.</summary>
    public string[] reliquiasPorSlot = new string[5] { "", "", "", "", "" };

    /// <summary>IDs dos heróis contratados (máx 3). Cada slot tem seu próprio conjunto.</summary>
    public List<string> heroisContratados = new List<string>();

    /// <summary>
    /// IDs de relíquias cujo texto de descrição foi desbloqueado (ao vencer uma partida com ela equipada).
    /// Relíquias ausentes desta lista exibem "???" na UI.
    /// </summary>
    public List<string> reliquiasDescricaoDesbloqueada = new List<string>();

    public int expPermanenteGoblin;
    public int expPermanenteElfo;
    public int expPermanenteAnao;
    public int expPermanenteHumano;

    public DadosTalentos talentos = new DadosTalentos();

    /// <summary>Ouro persistido no perfil (ex.: custos meta no lobby). Sincronizado com <see cref="OuroManager"/> quando aplicável.</summary>
    public int ouro;

    public DadosBestiario bestiario = new DadosBestiario();

    public ProgressaoFases progressaoFases = new ProgressaoFases();

    public DadosEstatisticas estatisticas = new DadosEstatisticas();

    /// <summary>Estado dos eventos RNG da run atual (tendas, relíquias, heróis). Impede re-rolls via restart.</summary>
    public EstadoEventosRun estadoEventos = new EstadoEventosRun();

    /// <summary>Contratos de heróis ativos (máx 3). Cada contrato tem duração em fases.</summary>
    public List<ContratoHeroi> contratosHerois = new List<ContratoHeroi>();

    /// <summary>Itens dos heróis: os que estão na mochila e os que algum herói leva.</summary>
    public List<ItemGuardado> itensDeHeroi = new List<ItemGuardado>();

    public DadosSlotSave()
    {
        indiceSlot = 0;
        raca = TipoRaca.Goblin;
        generoChefe = GeneroChefe.Masculino;
        ocupado = false;
        dataCriacao = "";
        dataUltimoJogo = "";
        nomePerfil = "";
        tempoJogoSegundos = 0f;
        talentos = new DadosTalentos();
        bestiario = new DadosBestiario();
        progressaoFases = new ProgressaoFases();
        estadoEventos = new EstadoEventosRun();
        contratosHerois = new List<ContratoHeroi>();
    }

    public DadosSlotSave(int slot, TipoRaca racaEscolhida, GeneroChefe genero)
    {
        indiceSlot = slot;
        uuid = Guid.NewGuid().ToString();
        raca = racaEscolhida;
        generoChefe = genero;
        ocupado = true;
        dataCriacao = DateTime.Now.ToString("O");
        dataUltimoJogo = dataCriacao;
        nomePerfil = ObterNomePadrao(racaEscolhida);
        tempoJogoSegundos = 0f;
        reliquiasPossuidas = new List<string>();
        reliquiasPorSlot = new string[5] { "", "", "", "", "" };
        if (racaEscolhida == TipoRaca.Goblin)
            reliquiasPossuidas.Add(ReliquiaIds.OlhoQueNadaVe);
        GarantirReliquiaTesteCarvaoSeAtivo();
        talentos = new DadosTalentos();
        bestiario = new DadosBestiario();
        progressaoFases = new ProgressaoFases();
        estadoEventos = new EstadoEventosRun();
        contratosHerois = new List<ContratoHeroi>();
    }

    public void NormalizarProgressaoFases()
    {
        if (progressaoFases == null)
            progressaoFases = new ProgressaoFases();
        progressaoFases.Normalizar();
    }

    public void NormalizarEstadoEventos()
    {
        if (estadoEventos == null)
            estadoEventos = new EstadoEventosRun();
        estadoEventos.Normalizar();
        itensDeHeroi ??= new List<ItemGuardado>();
        itensDeHeroi.RemoveAll(i => !Array.Exists(ItensDeHeroi.Todos, t => t.id == i.id));
        if (contratosHerois == null)
            contratosHerois = new List<ContratoHeroi>();
    }

    public void NormalizarEstatisticas()
    {
        if (estatisticas == null)
            estatisticas = new DadosEstatisticas();
        estatisticas.Normalizar();
    }

    public void NormalizarBestiario()
    {
        if (bestiario == null)
            bestiario = new DadosBestiario();
        if (bestiario.progressoPorCriatura == null)
            bestiario.progressoPorCriatura = new List<BestiarioCriaturaProgresso>();
        if (bestiario.runasLiberadas == null)
            bestiario.runasLiberadas = new List<string>();
        if (bestiario.runasEquipadas == null)
            bestiario.runasEquipadas = new List<BestiarioRunaEquipada>();
        bestiario.runasGuardadas ??= new List<string>();
        bestiario.chefes ??= new List<ChefeVencido>();
        NormalizarOuroMeta();

        foreach (string runa in bestiario.runasLiberadas)
            if (!bestiario.runasEquipadas.Exists(e => e != null && e.runaId == runa))
                bestiario.runasGuardadas.Add(runa);
        bestiario.runasLiberadas.Clear();
    }

    public void NormalizarOuroMeta()
    {
        ouro = Mathf.Max(0, ouro);
    }

    public void NormalizarTalentos()
    {
        if (talentos == null)
            talentos = new DadosTalentos();
        if (talentos.nosDesbloqueados == null)
            talentos.nosDesbloqueados = new List<string>();
        if (talentos.escolhasGrupo == null)
            talentos.escolhasGrupo = new List<TalentoGrupoEscolhaSave>();
    }

    /// <summary>Garante que o save tem um UUID. Usado na migração de saves antigos.</summary>
    public void GarantirUuid()
    {
        if (string.IsNullOrEmpty(uuid))
            uuid = Guid.NewGuid().ToString();
    }

    /// <summary>Normaliza listas, migra legado e garante relíquia inicial do Goblin.</summary>
    public void NormalizarReliquias()
    {
        if (reliquiasPossuidas == null)
            reliquiasPossuidas = new List<string>();
        if (reliquiasPorSlot == null || reliquiasPorSlot.Length != 5)
            reliquiasPorSlot = new string[5] { "", "", "", "", "" };

        if (reliquiasEquipadas != null && reliquiasEquipadas.Count > 0)
        {
            for (int i = 0; i < reliquiasEquipadas.Count && i < 5; i++)
            {
                if (!string.IsNullOrEmpty(reliquiasEquipadas[i]))
                    reliquiasPorSlot[i] = reliquiasEquipadas[i];
            }
            reliquiasEquipadas.Clear();
        }

        if (reliquiasDescricaoDesbloqueada == null)
            reliquiasDescricaoDesbloqueada = new List<string>();

        if (ocupado && raca == TipoRaca.Goblin && !reliquiasPossuidas.Contains(ReliquiaIds.OlhoQueNadaVe))
            reliquiasPossuidas.Add(ReliquiaIds.OlhoQueNadaVe);

        GarantirReliquiaTesteCarvaoSeAtivo();
        GarantirReliquiaTesteBussolaSeAtivo();
    }

    /// <summary>Modo teste: ver <see cref="FlagsTesteReliquias.TodasRacasComecamComCarvaoEnxofreSalitre"/>.</summary>
    private void GarantirReliquiaTesteCarvaoSeAtivo()
    {
        if (!FlagsTesteReliquias.TodasRacasComecamComCarvaoEnxofreSalitre || !ocupado)
            return;

        if (!reliquiasPossuidas.Contains(ReliquiaIds.CarvaoEnxofreSalitre))
            reliquiasPossuidas.Add(ReliquiaIds.CarvaoEnxofreSalitre);

        if (reliquiasPorSlot != null && reliquiasPorSlot.Length > 0 && string.IsNullOrEmpty(reliquiasPorSlot[0]))
            reliquiasPorSlot[0] = ReliquiaIds.CarvaoEnxofreSalitre;
    }

    /// <summary>Modo teste: ver <see cref="FlagsTesteReliquias.TodasRacasComecamComBussolaVerme"/>.</summary>
    private void GarantirReliquiaTesteBussolaSeAtivo()
    {
        if (!FlagsTesteReliquias.TodasRacasComecamComBussolaVerme || !ocupado)
            return;

        if (!reliquiasPossuidas.Contains(ReliquiaIds.BussolaVerme))
            reliquiasPossuidas.Add(ReliquiaIds.BussolaVerme);

        if (reliquiasPorSlot != null && reliquiasPorSlot.Length > 1 && string.IsNullOrEmpty(reliquiasPorSlot[1]))
            reliquiasPorSlot[1] = ReliquiaIds.BussolaVerme;
    }

    public int ObterExpPermanenteRaca(TipoRaca racaAlvo)
    {
        return racaAlvo switch
        {
            TipoRaca.Goblin => expPermanenteGoblin,
            TipoRaca.Elfo => expPermanenteElfo,
            TipoRaca.Anao => expPermanenteAnao,
            TipoRaca.Humano => expPermanenteHumano,
            _ => 0
        };
    }

    public void AdicionarExpPermanenteRaca(TipoRaca racaAlvo, int delta)
    {
        if (delta == 0)
            return;
        switch (racaAlvo)
        {
            case TipoRaca.Goblin:
                expPermanenteGoblin = Mathf.Max(0, expPermanenteGoblin + delta);
                break;
            case TipoRaca.Elfo:
                expPermanenteElfo = Mathf.Max(0, expPermanenteElfo + delta);
                break;
            case TipoRaca.Anao:
                expPermanenteAnao = Mathf.Max(0, expPermanenteAnao + delta);
                break;
            case TipoRaca.Humano:
                expPermanenteHumano = Mathf.Max(0, expPermanenteHumano + delta);
                break;
        }
    }

    public int ObterNivelRaca(TipoRaca racaAlvo)
    {
        return NivelRacaCalculadora.CalcularNivelPorExpTotal(ObterExpPermanenteRaca(racaAlvo));
    }

    private static string ObterNomePadrao(TipoRaca raca)
    {
        return raca switch
        {
            TipoRaca.Goblin => "Goblin",
            TipoRaca.Elfo => "Elfo",
            TipoRaca.Anao => "Anão",
            TipoRaca.Humano => "Humano",
            _ => "Perfil"
        };
    }

    public bool DescricaoDesbloqueada(string idReliquia) =>
        reliquiasDescricaoDesbloqueada != null && reliquiasDescricaoDesbloqueada.Contains(idReliquia);

    public void DesbloquearDescricao(string idReliquia)
    {
        if (reliquiasDescricaoDesbloqueada == null)
            reliquiasDescricaoDesbloqueada = new List<string>();
        if (!reliquiasDescricaoDesbloqueada.Contains(idReliquia))
            reliquiasDescricaoDesbloqueada.Add(idReliquia);
    }

    /// <summary>Retorna descrição curta para exibir no slot (ex: "Goblin - 2h").</summary>
    public string ObterDescricaoResumida()
    {
        if (!ocupado) return "Vazio";
        string tempoStr = FormatarTempoJogo(tempoJogoSegundos);
        return $"{nomePerfil} - {tempoStr}";
    }

    public static string FormatarTempoJogo(float segundos)
    {
        int total = Mathf.FloorToInt(segundos);
        int h = total / 3600;
        int m = (total % 3600) / 60;
        if (h > 0)
            return $"{h}h {m}min";
        if (m > 0)
            return $"{m} min";
        return $"{total}s";
    }
}
