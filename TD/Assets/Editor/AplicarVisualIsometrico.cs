#if UNITY_EDITOR
using System.Collections.Generic;
using System.IO;
using System.Linq;
using UnityEditor;
using UnityEditor.SceneManagement;
using UnityEngine;

/// <summary>
/// Põe o visual isométrico nos prefabs e no Mapa_1. Pode rodar de novo a cada nova exportação do Blender:
/// troca só o visual e o colisor, sem mexer em vida, dano, velocidade ou ondas.
/// </summary>
public static class AplicarVisualIsometrico
{
    public const string PrefabCastelo = "Assets/Sprites/Castelo/CasteloGoblin/Castelo.prefab";
    private const string GuerreiroGoblin = "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab";
    private const string GuerreiraGoblin = "Assets/Prefabs/Characters/Goblins/GoblinGuerreiroFeminina.prefab";
    private const string FeiticeiroGoblin = "Assets/Prefabs/Characters/Goblins/GoblinFeiticeiro.prefab";
    private const string FeiticeiraGoblin = "Assets/Prefabs/Characters/Goblins/GoblinFeiticeiroFeminina.prefab";
    private const string Tiros = "Assets/Prefabs/Projeteis";
    private const string Anoes = "Assets/Prefabs/Characters/Anoes/", GuerreiroAnao = Anoes + "AnaoGuerreiro.prefab";
    private const string Harpia = "Assets/Sprites/Npc/Harpia/MobHarpia.prefab";
    private const string Fada = "Assets/Sprites/Npc/Fada/MobFada.prefab";
    private const string Lanca = "Assets/Sprites/Racas/Goblins/LancaProjetil.prefab";
    public static Vector2 CentroCastelo => Lugar(ImportadorFolhaBlender.Ler(Pasta + "/Castelos.json").posicoes[0]);

    private const string Pasta = ImportadorFolhaBlender.Pasta;
    private const string Mapa = "Assets/Scenes/Mapas/Mapa_1/Mapa_1.unity";
    private static readonly string[] Racas = { "goblin", "humano", "elfo", "anao" }; // ordem de TipoRaca

    /// <summary>Folha, prefab e raio do corpo no chão.</summary>
    public static readonly (string folha, string prefab, float raio)[] Criaturas =
    {
        ("Orc", "Assets/Sprites/Npc/Orc/MobOrc.prefab", 0.65f),
        ("Ogro", "Assets/Sprites/Npc/Ogro/MobOgre.prefab", 0.9f),
        ("Tigre", "Assets/Sprites/Npc/Tigre/MobTigre.prefab", 0.75f),
        ("Minotauro", "Assets/Sprites/Npc/Minotauro/MobMinotauro.prefab", 0.85f),
        ("Golem", "Assets/Sprites/Npc/GolemDePedra/MobGolemPedra.prefab", 0.9f),
        ("Formiga", "Assets/Sprites/Npc/Formiga/MobFormiga.prefab", 0.65f),
        ("Espantalho", "Assets/Sprites/Npc/Espantalho/MobEspantalho.prefab", 0.6f),
        ("Amazona", "Assets/Sprites/Npc/Amazona/MobAmazon.prefab", 0.6f),
        ("Harpia", "Assets/Sprites/Npc/Harpia/MobHarpia.prefab", 0.65f),
        ("Fada", Fada, 0.55f),
        ("Lobo", "Assets/Sprites/Npc/Lobo/MobLobo.prefab", 0.7f),
        ("Esqueleto", "Assets/Sprites/Npc/Esqueleto/MobEsqueleto.prefab", 0.6f),
        ("Zumbi", "Assets/Sprites/Npc/Zumbie/MobZumbie.prefab", 0.6f),
        ("Rato", "Assets/Sprites/Npc/Rato/MobRato.prefab", 0.6f),
        ("Aranha", "Assets/Sprites/Npc/Aranha/MobAranha.prefab", 0.7f),
        ("ChefeGoblin", "Assets/Prefabs/Characters/Goblins/BossGoblinNivel3.prefab", 0.9f),
        ("Pirata", "Assets/Prefabs/Herois/HeroiPirata.prefab", 0.6f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_Prefab.prefab", 0.55f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiroN.prefab", 0.55f),
        ("Goblin", "Assets/Prefabs/Characters/Goblins/GoblinGuerreiro_AnimTest.prefab", 0.55f),
        ("AnaoGuerreiro", "Assets/Prefabs/Characters/Anoes/AnaoGuerreiro.prefab", 0.55f),
        ("AnaoGuerreiroFeminina", "Assets/Prefabs/Characters/Anoes/AnaoGuerreiroFeminina.prefab", 0.55f),
        ("AnaoMago", Anoes + "AnaoMago.prefab", 0.55f),
        ("AnaoMagoFeminina", Anoes + "AnaoMagoFeminina.prefab", 0.55f),
        ("AnaoBucaneiro", Anoes + "AnaoBucaneiro.prefab", 0.55f),
        ("AnaoBucaneiroFeminina", Anoes + "AnaoBucaneiroFeminina.prefab", 0.55f),
        ("ElfoMago", "Assets/Prefabs/Characters/Elfos/ElfoMago.prefab", 0.55f),
        ("ElfoMagoFeminina", "Assets/Prefabs/Characters/Elfos/ElfoMagoFeminina.prefab", 0.55f),
        ("GoblinLanceiro", "Assets/Prefabs/Characters/Goblins/GoblinLanceiro.prefab", 0.55f),
        ("GoblinLanceiroFeminina", "Assets/Prefabs/Characters/Goblins/GoblinLanceiroFeminina.prefab", 0.55f),
        ("HumanoGuerreiro", "Assets/Prefabs/Characters/Humanos/HumanoGuerreiro.prefab", 0.55f),
        ("HumanoGuerreiroFeminina", "Assets/Prefabs/Characters/Humanos/HumanoGuerreiroFeminina.prefab", 0.55f),
        ("HumanoArqueiro", "Assets/Sprites/Racas/Humanos/HumanoArqueiro.prefab", 0.55f),
        ("HumanoArqueiroFeminina", "Assets/Sprites/Racas/Humanos/HumanoArqueiroFeminina.prefab", 0.55f),
        ("ElfoAssassino", "Assets/Sprites/Racas/Elfos/ElfoAssassinoAliado.prefab", 0.55f),
        ("ElfoAssassinoFeminina", "Assets/Sprites/Racas/Elfos/ElfoAssassinoFemininaAliado.prefab", 0.55f),
        ("HumanoFeiticeiro", "Assets/Sprites/Racas/Humanos/HumanoFeiticeira.prefab", 0.55f),
        ("HumanoFeiticeiroFeminina", "Assets/Sprites/Racas/Humanos/HumanoFeiticeiraFeminina.prefab", 0.55f),
        ("GoblinFeminina", GuerreiraGoblin, 0.55f),
        ("GoblinFeiticeiro", FeiticeiroGoblin, 0.55f),
        ("GoblinFeiticeiroFeminina", FeiticeiraGoblin, 0.55f),
    };

    /// <summary>Folha (e script, sem o "Mob"), nome no bestiário, raio, alcance (0 = o do Rato), tiro e mal que passa.</summary>
    public static readonly (string folha, string nome, float raio, float alcance, string tiro, string mal)[] Novas =
    {
        ("Javali", "Javali", 0.7f, 0f, "", ""),
        ("Vespa", "Vespa gigante", 0.6f, 6f, "Ferrao", "Veneno"),
        ("Sapo", "Sapo gigante", 0.75f, 4f, "", ""),
        ("Saci", "Saci", 0.5f, 0f, "", ""),
        ("Centauro", "Centauro", 0.8f, 7f, "Flecha", ""),
        ("Curupira", "Curupira", 0.55f, 0f, "", ""),
        ("Ent", "Ent ancião", 1.1f, 3f, "", ""),
        ("Duende", "Duende do gelo", 0.5f, 0f, "", ""),
        ("Morsa", "Morsa guerreira", 0.8f, 0f, "", ""),
        ("Serpente", "Serpente de gelo", 0.7f, 0f, "", ""),
        ("Espirito", "Espírito da nevasca", 0.6f, 6f, "OrbeAzul", ""),
        ("Ipupiara", "Ipupiara", 0.65f, 0f, "", ""),
        ("Capelobo", "Capelobo", 0.75f, 0f, "", ""),
        ("Cavaleiro", "Cavaleiro congelado", 0.65f, 0f, "", ""),
        ("Mamute", "Mamute", 1.1f, 2.6f, "", ""),
        ("Yeti", "Yeti", 1f, 6f, "BlocoDeGelo", ""),
        ("Dragao", "Dragão de gelo", 1.1f, 7f, "OrbeAzul", ""),
        ("Diabrete", "Diabrete", 0.5f, 6f, "OrbeLaranja", ""),
        ("Cao", "Cão infernal", 0.7f, 0f, "", "Queimadura"),
        ("Morcego", "Morcego de brasa", 0.55f, 0f, "", ""),
        ("Salamandra", "Salamandra", 0.75f, 6f, "OrbeLaranja", "Queimadura"),
        ("Elemental", "Elemental de fogo", 0.75f, 0f, "", "Queimadura"),
        ("Tartaruga", "Tartaruga vulcânica", 0.9f, 6f, "OrbeLaranja", ""),
        ("Cultista", "Cultista do fogo", 0.55f, 6f, "OrbeLaranja", ""),
        ("Senhor", "Senhor do vulcão", 1.1f, 3f, "", "Queimadura"),
        ("Boitata", "Boitatá", 0.8f, 6f, "OrbeLaranja", "Queimadura"),
        ("Mula", "Mula sem cabeça", 0.8f, 0f, "", "Queimadura"),
        ("Escaravelho", "Escaravelho", 0.6f, 0f, "", ""),
        ("Escorpiao", "Escorpião gigante", 0.8f, 2.2f, "", "Veneno"),
        ("Mumia", "Múmia", 0.6f, 0f, "", ""),
        ("Verme", "Verme da areia", 0.9f, 2.4f, "", ""),
        ("Naga", "Naga", 0.7f, 6f, "OrbeVerde", "Veneno"),
        ("Abutre", "Abutre", 0.6f, 0f, "", ""),
        ("Genio", "Gênio", 0.65f, 6f, "OrbeAzul", ""),
        ("Farao", "Faraó", 0.7f, 7f, "OrbeLaranja", ""),
        ("CorpoSeco", "Corpo-seco", 0.6f, 0f, "", ""),
        ("MaeDoOuro", "Mãe-do-ouro", 0.6f, 6f, "OrbeLaranja", ""),
        ("Fantasma", "Fantasma", 0.55f, 0f, "", ""),
        ("Lobisomem", "Lobisomem", 0.7f, 0f, "", ""),
        ("Bruxa", "Bruxa", 0.6f, 6f, "Pocao", "Veneno"),
        ("Gargula", "Gárgula", 0.7f, 0f, "", ""),
        ("SemCabeca", "Cavaleiro sem cabeça", 0.95f, 2.4f, "", ""),
        ("Lich", "Lich", 0.7f, 7f, "OrbeVerde", ""),
        ("Cuca", "Cuca", 0.75f, 6f, "OrbeRoxo", ""),
        ("Matinta", "Matinta Pereira", 0.55f, 0f, "", ""),
        // Chefes do Gelo
        ("LoboAlfa", "Lobo Alfa", 0.8f, 0f, "", ""),
        ("LadraoMor", "Duende Ladrão-Mor", 0.6f, 0f, "", ""),
        ("RainhaHarpia", "Rainha Harpia", 0.75f, 7f, "Lanca", ""),
        ("SerpenteAncia", "Serpente Anciã", 0.95f, 2.4f, "", ""),
        ("DamaNevasca", "Dama da Nevasca", 0.7f, 7f, "OrbeAzul", ""),
        ("MorsaAlmirante", "Morsa Almirante", 0.95f, 2.2f, "", ""),
        ("IpupiaraRei", "Ipupiara Rei", 0.85f, 2.2f, "", ""),
        ("CapeloboAnciao", "Capelobo Ancião", 0.95f, 2.2f, "", ""),
        ("GeneralCongelado", "General Congelado", 0.9f, 2.6f, "", ""),
        ("MamuteCerco", "Mamute de Cerco", 1.4f, 3f, "", ""),
        // Chefes do Natural
        ("ReiRato", "Rei Rato", 0.7f, 0f, "", ""),
        ("FormigaRainha", "Formiga Rainha", 0.95f, 2.2f, "", ""),
        ("JavaliGuerra", "Javali de Guerra", 0.9f, 2.2f, "", ""),
        ("RainhaVespa", "Rainha Vespa", 0.8f, 6.5f, "Ferrao", "Veneno"),
        ("SapoBoi", "Sapo-Boi", 1f, 4.5f, "", ""),
        ("TigreFantasma", "Tigre Fantasma", 0.85f, 2.2f, "", ""),
        ("RainhaAmazona", "Rainha Amazona", 0.7f, 2.4f, "", ""),
        ("SaciVelho", "Saci Velho", 0.6f, 0f, "", ""),
        ("CentauroCapitao", "Centauro Capitão", 0.95f, 7.5f, "Flecha", ""),
        ("CurupiraAnciao", "Curupira Ancião", 0.65f, 2.2f, "", ""),
        // Chefes do Magma
        ("DiabreteMor", "Diabrete-Mor", 0.6f, 2.2f, "", ""),
        ("MorcegoRei", "Morcego Rei", 0.75f, 2.2f, "", ""),
        ("OrcSenhor", "Orc Senhor da Guerra", 0.9f, 2.2f, "", ""),
        ("Cerbero", "Cérbero", 1f, 2.4f, "", "Queimadura"),
        ("SalamandraRainha", "Salamandra Rainha", 0.9f, 6.5f, "OrbeLaranja", "Queimadura"),
        ("SumoCultista", "Sumo Cultista", 0.7f, 7f, "OrbeLaranja", ""),
        ("MulaInfernal", "Mula Infernal", 0.95f, 2.2f, "", "Queimadura"),
        ("ElementalAzul", "Elemental Azul", 0.9f, 2.2f, "", "Queimadura"),
        ("TartarugaVulcao", "Tartaruga Vulcão", 1.2f, 7f, "OrbeLaranja", ""),
        ("BoitataAncestral", "Boitatá Ancestral", 1f, 7.5f, "OrbeLaranja", "Queimadura"),
        // Chefes do Deserto
        ("EsqueletoRei", "Esqueleto Rei", 0.75f, 2.2f, "", ""),
        ("EscaravelhoDourado", "Escaravelho Dourado", 0.9f, 2.2f, "", ""),
        ("AbutreRei", "Abutre Rei", 0.8f, 2.2f, "", ""),
        ("EscorpiaoImperador", "Escorpião Imperador", 1.05f, 2.6f, "", "Veneno"),
        ("MumiaSacerdotisa", "Múmia Sacerdotisa", 0.7f, 7f, "OrbeRoxo", ""),
        ("NagaRainha", "Naga Rainha", 0.85f, 6.5f, "OrbeVerde", ""),
        ("CorpoSecoAnciao", "Corpo-seco Ancião", 0.85f, 2.4f, "", ""),
        ("GenioMaior", "Gênio Maior", 0.9f, 7f, "OrbeAzul", "Queimadura"),
        ("MaeDoOuroReal", "Mãe-do-ouro Real", 0.75f, 7f, "OrbeLaranja", ""),
        ("VermeColossal", "Verme Colossal", 1.3f, 2.8f, "", ""),
        // Chefes da Sombria
        ("ViuvaNegra", "Viúva-Negra", 1f, 2.6f, "", ""),
        ("RainhaFada", "Rainha Fada", 0.7f, 7f, "OrbeRoxo", ""),
        ("ZumbiGigante", "Zumbi Gigante", 1f, 2.6f, "", ""),
        ("ReiEspantalho", "Rei Espantalho", 0.75f, 2.4f, "", ""),
        ("Banshee", "Banshee", 0.7f, 6.5f, "OrbeAzul", ""),
        ("MatintaAncia", "Matinta Anciã", 0.7f, 6.5f, "OrbeRoxo", ""),
        ("BruxaMestra", "Bruxa-Mestra", 0.85f, 7f, "Pocao", ""),
        ("GargulaGuardia", "Gárgula Guardiã", 0.95f, 2.6f, "", ""),
        ("LobisomemAlfa", "Lobisomem Alfa", 0.9f, 2.4f, "", ""),
        ("CucaRainha", "Cuca Rainha", 0.85f, 7f, "OrbeRoxo", ""),
    };

    /// <summary>O chefe de cada raça, na ordem de TipoRaca.</summary>
    public static readonly (string folha, string nome, float raio, float alcance, string tiro, string mal)[] DeRaca =
    {
        ("ChefeDosGoblins", "Chefe dos Goblins", 0.85f, 2.3f, "", ""),
        ("ChefeDosHumanos", "Chefe dos Humanos", 0.8f, 2.3f, "", ""),
        ("ChefeDosElfos", "Chefe dos Elfos", 0.7f, 7.5f, "Flecha", ""),
        ("ChefeDosAnoes", "Chefe dos Anões", 0.75f, 7f, "BalaDeChumbo", "")
    };

    /// <summary>O que os chefes largam na estrada. Não é criatura: não entra no bestiário.</summary>
    public static readonly (string folha, float raio, string servo)[] Largados = { ("Ovo", 0.4f, "Formiga"), ("Ninho", 0.55f, "Vespa"), ("CanhaoAnao", 0.7f, "") };

    public static string PrefabDoLargado(string folha) => $"Assets/Prefabs/Largados/Mob{folha}.prefab";

    private static void CriarLargados()
    {
        Directory.CreateDirectory("Assets/Prefabs/Largados");
        AssetDatabase.Refresh();
        foreach (var l in Largados)
        {
            ImportadorFolhaBlender.Importar($"{Pasta}/{l.folha}Isometrico.json");
            Copiar("Assets/Sprites/Npc/Rato/MobRato.prefab", PrefabDoLargado(l.folha));
            Editar(PrefabDoLargado(l.folha), raiz =>
            {
                raiz.name = "Mob" + l.folha;
                TrocarScript<MobController>(raiz, typeof(MobController).Assembly.GetType(raiz.name, true));
                VestirCriatura(raiz, l.folha, l.raio);
                Object.DestroyImmediate(raiz.GetComponent<SistemaIAUnidade>());
                Object.DestroyImmediate(raiz.GetComponent<RegistoMorteBestiario>());
                Object.DestroyImmediate(raiz.GetComponent<IdentificadorBestiarioInimigo>());
                Definir<MobController>(raiz, "servo", AssetDatabase.LoadAssetAtPath<GameObject>(PrefabDe(l.servo)));
            });
        }
    }

    public static string PrefabDe(string folha) => $"Assets/Sprites/Npc/{folha}/Mob{folha}.prefab";

    private static readonly (string prefab, TipoTorre tipo)[] Torres =
    {
        ("Assets/Prefabs/Torres/TorreGoblinLanceira.prefab", TipoTorre.Besta),
        ("Assets/Prefabs/Torres/TorreGoblinFogo.prefab", TipoTorre.Fogo),
        ("Assets/Prefabs/Torres/TorreGoblinVeneno.prefab", TipoTorre.Veneno),
    };

    [MenuItem("TD/Aplicar Visual Isometrico")]
    public static void Aplicar()
    {
        ImportarSprites();
        Copiar(GuerreiroGoblin, GuerreiraGoblin);
        Copiar(FeiticeiraGoblin, FeiticeiroGoblin);
        foreach (string s in new[] { "", "Feminina" })
        {
            Copiar($"{Anoes}AnaoGuerreiro{s}.prefab", $"{Anoes}AnaoMago{s}.prefab");
            Copiar($"{Anoes}AnaoGuerreiro{s}.prefab", $"{Anoes}AnaoBucaneiro{s}.prefab");
            Editar($"{Anoes}AnaoMago{s}.prefab", VirarAtirador<AnaoMago>);
            Editar($"{Anoes}AnaoBucaneiro{s}.prefab", VirarAtirador<AnaoBucaneiro>);
        }
        CriarFada();
        CriarNovas();
        foreach (var c in Criaturas) Editar(c.prefab, raiz => VestirCriatura(raiz, c.folha, c.raio));
        Editar(GuerreiroAnao, raiz => EscolherAlvoPelaFaccao(raiz.GetComponent<SistemaIAUnidade>()));
        Editar(GuerreiroGoblin, LigarCombate);
        Editar(GuerreiraGoblin, LigarCombate);
        Editar("Assets/Prefabs/Characters/Anoes/AnaoGuerreiroFeminina.prefab", LigarCombate); // só o homem perseguia
        foreach (string p in new[] { FeiticeiroGoblin, FeiticeiraGoblin }) Editar(p, VirarFeiticeiro);
        ArmarComTiro();
        Editar(Harpia, ArmarHarpia);
        Editar(PrefabCastelo, VestirCastelo);
        AplicarTorres();
        VestirTrabalhadores();
        OrdenarProjeteisERecursos();
        AplicarNoMapa();
        AbrirSlotsDosGuerreiros();
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] pronto");
    }

    /// <summary>Só o mapa e os castelos, sem reimportar os personagens.</summary>
    [MenuItem("TD/Aplicar Mapa Natural")]
    public static void AplicarMapaNatural()
    {
        AssetDatabase.Refresh();
        foreach (string folha in new[] { "MapaNatural", "Castelos" }) ImportadorFolhaBlender.Importar($"{Pasta}/{folha}.json");
        ImportadorFolhaBlender.ConfigurarTextura(Pasta + "/ChaoNatural.png", 32, SpriteImportMode.Single);
        Editar(PrefabCastelo, VestirCastelo);
        AplicarNoMapa();
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] mapa pronto");
    }

    // Torres que só uma raça tem: custo, dano, alcance e intervalo. Nascem copiadas da torre de veneno.
    private static readonly (TipoTorre tipo, int custo, int dano, float alcance, float intervalo)[] TorresDeUmaRaca =
    {
        (TipoTorre.Raio, 90, 24, 11f, 2.2f), (TipoTorre.Gelo, 80, 12, 12f, 1.8f), (TipoTorre.Vento, 90, 8, 11f, 4.5f), (TipoTorre.Oleo, 70, 8, 11f, 4f)
    };

    private static void CriarTorresDeUmaRaca()
    {
        const string Pasta = "Assets/Resources/Torres/Prefabs", Modelo = "Assets/Prefabs/Torres/TorreGoblinVeneno";
        Directory.CreateDirectory(Pasta);
        AssetDatabase.Refresh();
        foreach (var t in TorresDeUmaRaca)
        {
            string destino = $"{Pasta}/Torre{t.tipo}";
            if (!File.Exists(destino + "Dados.asset")) AssetDatabase.CopyAsset(Modelo + "Dados.asset", destino + "Dados.asset");
            if (!File.Exists(destino + ".prefab")) AssetDatabase.CopyAsset(Modelo + ".prefab", destino + ".prefab");
            var dados = AssetDatabase.LoadAssetAtPath<TorreDadosSO>(destino + "Dados.asset");
            TipoRaca raca = TorresDaRaca.Dona(t.tipo, TipoRaca.Goblin);
            (dados.raca, dados.tipo, dados.nomeExibicao, dados.efeitoDotAoAcertar) = (raca, t.tipo, TorresDaRaca.Nome(raca, t.tipo), null);
            (dados.custoConstrucao, dados.danoBase, dados.alcanceAtaque, dados.intervaloEntreAtaques) = (t.custo, t.dano, t.alcance, t.intervalo);
            EditorUtility.SetDirty(dados);
            Editar(destino + ".prefab", raiz =>
            {
                var so = new SerializedObject(raiz.GetComponent<TorreController>());
                so.FindProperty("dados").objectReferenceValue = dados;
                so.ApplyModifiedPropertiesWithoutUndo();
                VestirTorre(raiz, t.tipo);
            });
        }
    }

    /// <summary>Importa as torres e os efeitos e arma os prefabs de torre.</summary>
    [MenuItem("TD/Aplicar Torres")]
    public static void AplicarTorres()
    {
        AssetDatabase.Refresh();
        foreach (string pasta in new[] { "Torres", "Efeitos", "Recursos" })
            foreach (string json in Directory.GetFiles("Assets/Resources/" + pasta, "*.json")) ImportadorFolhaBlender.Importar(json.Replace('\\', '/'));
        foreach (var t in Torres) Editar(t.prefab, raiz => VestirTorre(raiz, t.tipo));
        CriarTorresDeUmaRaca();
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] torres prontas");
    }

    public static void ImportarSprites()
    {
        ImportadorFolhaBlender.ImportarTudo();
        ImportadorFolhaBlender.ConfigurarTextura(Pasta + "/ChaoNatural.png", 32, SpriteImportMode.Single);
        foreach (string tiro in new[] { "OrbeVerde", "OrbeRoxo", "OrbeAzul", "OrbeLaranja", "Adaga", "BalaDeChumbo" })
            ImportadorFolhaBlender.ConfigurarTextura($"{Pasta}/{tiro}.png", 32, SpriteImportMode.Single);
    }

    internal static Vector2 Lugar(ImportadorFolhaBlender.Posicao p) => new Vector2(p.x, p.y);

    private static void Editar(string caminho, System.Action<GameObject> mudanca)
    {
        GameObject raiz = PrefabUtility.LoadPrefabContents(caminho);
        mudanca(raiz);
        PrefabUtility.SaveAsPrefabAsset(raiz, caminho);
        PrefabUtility.UnloadPrefabContents(raiz);
    }

    private static T Garantir<T>(GameObject go) where T : Component => go.TryGetComponent(out T c) ? c : go.AddComponent<T>();

    private static void VestirCriatura(GameObject raiz, string folha, float raio)
    {
        Object.DestroyImmediate(raiz.GetComponent<AnimacaoAtaqueSprite>());
        Object.DestroyImmediate(raiz.GetComponent<AnimacaoSpritePorVelocidade2D>());
        raiz.transform.localScale = Vector3.one;

        var dados = AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>($"{Pasta}/{folha}Isometrico.asset");
        Garantir<AnimadorCriatura>(raiz).Configurar(dados);
        Garantir<OrdemPorProfundidade>(raiz);
        var sprite = raiz.GetComponent<SpriteRenderer>();
        sprite.sprite = dados.quadros[0];
        sprite.flipX = false;

        // Alguns vinham com o contorno da arte antiga.
        Object.DestroyImmediate(raiz.GetComponent<PolygonCollider2D>());
        var colisor = Garantir<CapsuleCollider2D>(raiz);
        colisor.direction = CapsuleDirection2D.Horizontal;
        colisor.offset = new Vector2(0f, 0.25f);
        colisor.size = new Vector2(raio * 1.85f, raio * 1.08f);
        raiz.GetComponent<MovimentoUnidade>().raioUnidade = raio;
    }

    /// <summary>Raça, trabalho, sexo e cor de cada trabalhador; só humanos e anões têm a versão negra.</summary>
    public static IEnumerable<(string raca, string folha, bool lenhador)> Trabalhadores =>
        from raca in new[] { "Humano", "Goblin", "Elfo", "Anao" }
        from trabalho in new[] { "Mineiro", "Lenhador" }
        from cor in raca is "Humano" or "Anao" ? new[] { "", "Negro" } : new[] { "" }
        from sexo in new[] { "", "Feminina" }
        select (raca, raca + trabalho + cor + sexo, trabalho == "Lenhador");

    public static string PrefabDoTrabalhador(string raca, string folha, bool lenhador) => $"Assets/Resources/Trabalhadores/{raca}{(lenhador ? "Lenhador" : "Mineiro")}/{folha}.prefab";

    /// <summary>Todos nascem de uma cópia do mineiro da raça, com a folha e o trabalho de cada um. Pode rodar de novo.</summary>
    [MenuItem("TD/Aplicar Trabalhadores")]
    public static void VestirTrabalhadores()
    {
        AssetDatabase.Refresh();
        foreach (string nome in new[] { "Lenhador", "ElfoLenhador" }) foreach (int lado in new[] { 41, 46 }) AplicarHudPartida.Importar($"Assets/Resources/Hud/{nome}_{lado}.png");
        foreach (var (raca, folha, lenhador) in Trabalhadores)
        {
            ImportadorFolhaBlender.Importar($"{Pasta}/{folha}Isometrico.json");
            string prefab = PrefabDoTrabalhador(raca, folha, lenhador);
            Directory.CreateDirectory(Path.GetDirectoryName(prefab));
            AssetDatabase.Refresh();
            Copiar(PrefabDoTrabalhador(raca, raca + "Mineiro", false), prefab);
            Editar(prefab, raiz =>
            {
                raiz.name = folha;
                VestirCriatura(raiz, folha, 0.55f);
                var so = new SerializedObject(raiz.GetComponent<MineiroAliadoController>());
                so.FindProperty("trabalho").enumValueIndex = lenhador ? 1 : 0;
                so.ApplyModifiedPropertiesWithoutUndo();
            });
            EditorUtility.UnloadUnusedAssetsImmediate();
        }
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] trabalhadores prontos");
    }

    /// <summary>A Fada nasce de uma cópia do Rato, com magia de longe.</summary>
    public static void CriarFada()
    {
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/estados.json");
        Copiar("Assets/Sprites/Npc/Rato/MobRato.prefab", Fada);
        Editar(Fada, raiz =>
        {
            raiz.name = "MobFada";
            TrocarScript<MobController, MobFada>(raiz);
            VestirCriatura(raiz, "Fada", 0.55f);
            Definir<MobFada>(raiz, "magiaPrefab", AssetDatabase.LoadAssetAtPath<GameObject>(Tiros + "/OrbeVerde.prefab"));
            Identificar(raiz, "mob_fada");
            var ia = raiz.GetComponent<SistemaIAUnidade>();
            (ia.alcanceAtaque, ia.ehRanged, ia.distanciaSegurancaKite) = (6f, true, 0f);
        });

        Cadastrar("mob_fada", "Fada", "Fada");
        AssetDatabase.SaveAssets();
    }

    /// <summary>As outras criaturas de cada mundo, também de cópias do Rato. Pode rodar de novo.</summary>
    [MenuItem("TD/Criar Criaturas Novas")]
    public static void CriarNovas()
    {
        AssetDatabase.Refresh();
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/poderes.json"); // a poça de lava
        ImportadorFolhaBlender.Importar("Assets/Resources/Efeitos/estados.json"); // os corvos
        foreach (string tiro in new[] { "BlocoDeGelo", "Pocao", "Ferrao" })
        {
            ImportadorFolhaBlender.ConfigurarTextura($"{Pasta}/{tiro}.png", 32, SpriteImportMode.Single);
            CriarTiro<LancaProjetil>(tiro);
        }
        foreach (var c in Novas.Concat(DeRaca))
        {
            ImportadorFolhaBlender.Importar($"{Pasta}/{c.folha}Isometrico.json");
            foreach (int lado in new[] { 41, 46 }) AplicarHudPartida.Importar($"Assets/Resources/Hud/{c.folha}_{lado}.png");
            string prefab = PrefabDe(c.folha);
            Directory.CreateDirectory(Path.GetDirectoryName(prefab));
            AssetDatabase.Refresh();
            Copiar("Assets/Sprites/Npc/Rato/MobRato.prefab", prefab);
            Editar(prefab, raiz =>
            {
                raiz.name = "Mob" + c.folha;
                TrocarScript<MobController>(raiz, typeof(MobController).Assembly.GetType(raiz.name, true));
                VestirCriatura(raiz, c.folha, c.raio);
                if (c.tiro != "") Definir<MobController>(raiz, "tiroPrefab", AssetDatabase.LoadAssetAtPath<GameObject>(c.tiro == "Flecha" ? "Assets/Resources/Projetis/Flecha.prefab" : c.tiro == "Lanca" ? Lanca : $"{Tiros}/{c.tiro}.prefab"));
                if (c.mal != "") Definir<MobController>(raiz, "mal", AssetDatabase.LoadAssetAtPath<DefinicaoDanoPorTempoSO>($"Assets/Data/Combate/Definicao{c.mal}Goblin.asset"));
                Identificar(raiz, "mob_" + c.folha.ToLowerInvariant());
                var ia = raiz.GetComponent<SistemaIAUnidade>();
                if (c.alcance > 0f) (ia.alcanceAtaque, ia.ehRanged, ia.distanciaSegurancaKite) = (c.alcance, c.tiro != "", 0f);
            });
            int raca = System.Array.IndexOf(DeRaca, c);
            Cadastrar("mob_" + c.folha.ToLowerInvariant(), c.nome, c.folha, raca < 0 ? "mobs" : BestiarioRacaIdUtil.ParaId((TipoRaca)raca));
        }
        CriarLargados();
        foreach ((string quem, string servo) in new[] { ("Farao", PrefabDe("Mumia")), ("ReiRato", PrefabDe("Rato")), ("FormigaRainha", PrefabDoLargado("Ovo")), ("RainhaVespa", PrefabDoLargado("Ninho")), ("ViuvaNegra", PrefabDe("Aranha")), ("BruxaMestra", PrefabDe("Sapo")), ("ChefeDosAnoes", PrefabDoLargado("CanhaoAnao")) })
            Editar(PrefabDe(quem), raiz => Definir<MobController>(raiz, "servo", AssetDatabase.LoadAssetAtPath<GameObject>(servo)));
        AssetDatabase.SaveAssets();
        Debug.Log("[AplicarVisualIsometrico] criaturas novas prontas");
    }

    private static void Identificar(GameObject raiz, string id)
    {
        var so = new SerializedObject(raiz.GetComponent<IdentificadorBestiarioInimigo>());
        so.FindProperty("criaturaId").stringValue = id;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    private static void Cadastrar(string id, string nome, string folha, string raca = "mobs")
    {
        var livro = new SerializedObject(AssetDatabase.LoadAssetAtPath<BestiarioDatabase>("Assets/Resources/Bestiario/BestiarioDatabase.asset"));
        SerializedProperty criaturas = livro.FindProperty("criaturas");
        if (Enumerable.Range(0, criaturas.arraySize).Any(i => criaturas.GetArrayElementAtIndex(i).FindPropertyRelative("id").stringValue == id)) return;
        criaturas.InsertArrayElementAtIndex(criaturas.arraySize - 1); // repete a última e troca o que é dela
        SerializedProperty nova = criaturas.GetArrayElementAtIndex(criaturas.arraySize - 1);
        nova.FindPropertyRelative("id").stringValue = id;
        nova.FindPropertyRelative("racaId").stringValue = raca;
        nova.FindPropertyRelative("nomeExibicao").stringValue = nova.FindPropertyRelative("descricaoTooltip").stringValue = nome;
        nova.FindPropertyRelative("icone").objectReferenceValue = nova.FindPropertyRelative("iconeSilhueta").objectReferenceValue =
            AssetDatabase.LoadAssetAtPath<DadosAnimacaoCriatura>($"{Pasta}/{folha}Isometrico.asset").quadros[0];
        livro.ApplyModifiedPropertiesWithoutUndo();
    }

    // Arremessa de longe e não recua.
    private static void ArmarHarpia(GameObject raiz)
    {
        var so = new SerializedObject(raiz.GetComponent<MobHarpia>());
        so.FindProperty("tiroPrefab").objectReferenceValue = AssetDatabase.LoadAssetAtPath<GameObject>(Lanca);
        so.ApplyModifiedPropertiesWithoutUndo();
        var ia = raiz.GetComponent<SistemaIAUnidade>();
        ia.alcanceAtaque = 7f;
        ia.ehRanged = true;
        ia.distanciaSegurancaKite = 0f;
    }

    // O guerreiro goblin não tinha IA e ficava parado; luta com os mesmos valores do anão guerreiro.
    private static void LigarCombate(GameObject raiz)
    {
        var modelo = AssetDatabase.LoadAssetAtPath<GameObject>(GuerreiroAnao);
        var ia = Garantir<SistemaIAUnidade>(raiz);
        EditorUtility.CopySerialized(modelo.GetComponent<SistemaIAUnidade>(), ia);
        EscolherAlvoPelaFaccao(ia);
    }

    private static void Copiar(string de, string para)
    {
        if (AssetDatabase.LoadAssetAtPath<GameObject>(para) == null) AssetDatabase.CopyAsset(de, para);
    }

    // Era só um GoblinController, que não ataca. Trocar o script mantém o que aponta para o componente.
    private static void VirarFeiticeiro(GameObject raiz) => TrocarScript<GoblinController, GoblinFeiticeiro>(raiz);

    // Cópia do guerreiro sem a IA de corpo a corpo.
    private static void VirarAtirador<T>(GameObject raiz) where T : AnaoAtirador
    {
        TrocarScript<AnoesController, T>(raiz);
        Object.DestroyImmediate(raiz.GetComponent<SistemaIAUnidade>());
    }

    private static void TrocarScript<TDe, TPara>(GameObject raiz) where TDe : MonoBehaviour where TPara : TDe => TrocarScript<TDe>(raiz, typeof(TPara));

    private static void TrocarScript<TDe>(GameObject raiz, System.Type para) where TDe : MonoBehaviour
    {
        if (raiz.GetComponent(para) != null) return;
        var temporario = (MonoBehaviour)new GameObject().AddComponent(para);
        var so = new SerializedObject(raiz.GetComponent<TDe>());
        so.FindProperty("m_Script").objectReferenceValue = MonoScript.FromMonoBehaviour(temporario);
        so.ApplyModifiedPropertiesWithoutUndo();
        Object.DestroyImmediate(temporario.gameObject);
    }

    private static void ArmarComTiro()
    {
        GameObject verde = CriarTiro<FireballProjetil>("OrbeVerde"), roxo = CriarTiro<FireballProjetil>("OrbeRoxo"),
            azul = CriarTiro<FireballProjetil>("OrbeAzul"), adaga = CriarTiro<LancaProjetil>("Adaga"),
            laranja = CriarTiro<FireballProjetil>("OrbeLaranja"), bala = CriarTiro<LancaProjetil>("BalaDeChumbo");
        foreach (string s in new[] { "", "Feminina" })
        {
            Editar($"Assets/Prefabs/Characters/Elfos/ElfoMago{s}.prefab", raiz =>
            {
                Definir<ElfoMago>(raiz, "magiaPrefab", verde);
                raiz.GetComponent<ElfoMago>().danoBase = 2; // vinha -4: não feria ninguém
            });
            Editar($"{Anoes}AnaoMago{s}.prefab", raiz => ArmarAtirador<AnaoMago>(raiz, laranja, 2, 2f, 14f));
            Editar($"{Anoes}AnaoBucaneiro{s}.prefab", raiz => ArmarAtirador<AnaoBucaneiro>(raiz, bala, 3, 2f, 12f));
            Editar($"Assets/Prefabs/Characters/Goblins/GoblinFeiticeiro{s}.prefab", raiz => Definir<GoblinFeiticeiro>(raiz, "magiaPrefab", roxo));
            Editar($"Assets/Sprites/Racas/Humanos/HumanoFeiticeira{s}.prefab", raiz => Definir<HumanoFeiticeiraController>(raiz, "fireballPrefab", azul));
            Editar($"Assets/Sprites/Racas/Elfos/ElfoAssassino{s}Aliado.prefab", raiz => Definir<ElfoAssassino>(raiz, "prefabFlecha", adaga));
        }
    }

    private static void ArmarAtirador<T>(GameObject raiz, GameObject tiro, int dano, float intervalo, float alcance) where T : AnaoAtirador
    {
        var so = new SerializedObject(raiz.GetComponent<T>());
        so.FindProperty("tiroPrefab").objectReferenceValue = tiro;
        so.FindProperty("danoBase").intValue = dano;
        so.FindProperty("intervaloAtaque").floatValue = intervalo;
        so.FindProperty("distanciaAtaque").floatValue = alcance;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    private static GameObject CriarTiro<T>(string nome) where T : MonoBehaviour
    {
        Directory.CreateDirectory(Tiros);
        var go = new GameObject(nome);
        var sr = go.AddComponent<SpriteRenderer>();
        sr.sprite = AssetDatabase.LoadAssetAtPath<Sprite>($"{Pasta}/{nome}.png");
        sr.sortingOrder = OrdemPorProfundidade.AcimaDeTudo;
        go.AddComponent<T>();
        GameObject prefab = PrefabUtility.SaveAsPrefabAsset(go, $"{Tiros}/{nome}.prefab");
        Object.DestroyImmediate(go);
        return prefab;
    }

    private static void Definir<T>(GameObject raiz, string campo, Object valor) where T : Component
    {
        var so = new SerializedObject(raiz.GetComponent<T>());
        so.FindProperty(campo).objectReferenceValue = valor;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    /// <summary>Goblins, humanos e anões compram o guerreiro no terceiro botão, com homem e mulher.</summary>
    public static void AbrirSlotsDosGuerreiros()
    {
        const string humano = "Assets/Prefabs/Characters/Humanos/HumanoGuerreiro.prefab", humana = "Assets/Prefabs/Characters/Humanos/HumanoGuerreiroFeminina.prefab";
        Editar(humano, LigarCombate);
        Editar(humana, LigarCombate);

        var cena = EditorSceneManager.OpenScene(Mapa, OpenSceneMode.Single);
        SerializedObject goblins = AbrirSlotDoGuerreiro("Goblin", GuerreiroGoblin, GuerreiraGoblin);
        // O botão do feiticeiro sorteava o guerreiro como "homem".
        PreencherSlot(goblins.FindProperty("definicoesSlots").GetArrayElementAtIndex(1), "GoblinFeiticeiro", FeiticeiroGoblin, FeiticeiraGoblin);
        goblins.ApplyModifiedPropertiesWithoutUndo();
        AbrirSlotDoGuerreiro("Humano", humano, humana).ApplyModifiedPropertiesWithoutUndo();
        // Os dois primeiros eram o guerreiro repetido.
        SerializedObject anoes = AbrirSlotDoGuerreiro("Anao", GuerreiroAnao, Anoes + "AnaoGuerreiroFeminina.prefab");
        SerializedProperty doAnao = anoes.FindProperty("definicoesSlots");
        PreencherSlot(doAnao.GetArrayElementAtIndex(0), "AnaoBucaneiro", Anoes + "AnaoBucaneiro.prefab", Anoes + "AnaoBucaneiroFeminina.prefab");
        PreencherSlot(doAnao.GetArrayElementAtIndex(1), "AnaoMago", Anoes + "AnaoMago.prefab", Anoes + "AnaoMagoFeminina.prefab");
        anoes.ApplyModifiedPropertiesWithoutUndo();
        EditorSceneManager.MarkSceneDirty(cena);
        EditorSceneManager.SaveScene(cena);
    }

    private static SerializedObject AbrirSlotDoGuerreiro(string raca, string homem, string mulher)
    {
        var so = new SerializedObject(Object.FindObjectsByType<ControladorHUDColocacaoUnidades>(FindObjectsInactive.Include, FindObjectsSortMode.None)
            .Single(h => h.name == "GrupoUnidades" + raca));
        SerializedProperty botoes = so.FindProperty("botoesSlots"), textos = so.FindProperty("textosCustoSlots"), slots = so.FindProperty("definicoesSlots");
        if (botoes.arraySize == 2)
        {
            var modelo = (UnityEngine.UI.Button)botoes.GetArrayElementAtIndex(1).objectReferenceValue;
            var anterior = (RectTransform)((Component)botoes.GetArrayElementAtIndex(0).objectReferenceValue).transform;
            var novo = Object.Instantiate(modelo, modelo.transform.parent);
            novo.name = "BotaoUnidadesGuerreiro" + raca;
            novo.image.sprite = AssetDatabase.LoadAssetAtPath<Sprite>($"Assets/Sprites/HUD/{novo.name}.png");
            ((RectTransform)novo.transform).anchoredPosition = 2f * ((RectTransform)modelo.transform).anchoredPosition - anterior.anchoredPosition;
            botoes.arraySize = textos.arraySize = slots.arraySize = 3;
            so.FindProperty("iconesSlots").arraySize = 3;
            botoes.GetArrayElementAtIndex(2).objectReferenceValue = novo;
            textos.GetArrayElementAtIndex(2).objectReferenceValue = novo.GetComponentInChildren<TMPro.TextMeshProUGUI>(true);
        }
        PreencherSlot(slots.GetArrayElementAtIndex(2), raca + "Guerreiro", homem, mulher);
        return so;
    }

    private static void PreencherSlot(SerializedProperty slot, string nome, string homem, string mulher)
    {
        slot.FindPropertyRelative("nomeInstancia").stringValue = nome;
        slot.FindPropertyRelative("prefabUnidade").objectReferenceValue = AssetDatabase.LoadAssetAtPath<GameObject>(homem);
        slot.FindPropertyRelative("prefabUnidadeFeminina").objectReferenceValue = AssetDatabase.LoadAssetAtPath<GameObject>(mulher);
    }

    // Os guerreiros vinham com as camadas de monstro (alvo = Jogador/Castelo) e ficavam parados do lado do jogador.
    // Vazio = a IA escolhe pela facção.
    private static void EscolherAlvoPelaFaccao(SistemaIAUnidade ia)
    {
        ia.layerAlvos = 0;
        ia.layerUnidades = 0;
    }

    private static void VestirCastelo(GameObject raiz)
    {
        Dictionary<string, Sprite> s = Sprites("Castelos");

        raiz.transform.localScale = Vector3.one;
        raiz.GetComponent<SpriteRenderer>().sprite = s["castelo_goblin_0"];
        Garantir<VisualCastelo>(raiz).Configurar(PorRaca(s, "castelo"), PorRaca(s, "sombra"), Quadros(s, "fogo_"), Chamas("Castelos"));

        // Losango da muralha no chão. As unidades do jogador nascem no centro e precisam atravessar.
        var muralha = raiz.GetComponent<EdgeCollider2D>();
        muralha.points = Losango(9.1f);
        muralha.excludeLayers = LayerMask.GetMask("Jogador");
        DefinirRaio(raiz.GetComponent<CasteloController>());
    }

    /// <summary>Desenhos do castelo na ordem raça x 3 + estado.</summary>
    internal static Sprite[] PorRaca(Dictionary<string, Sprite> s, string tipo) => Racas.SelectMany(r => Enumerable.Range(0, VisualCastelo.Estados).Select(e => s[$"{tipo}_{r}_{e}"])).ToArray();

    internal static VisualCastelo.Chama[] Chamas(string folha) => ImportadorFolhaBlender.Ler($"{Pasta}/{folha}.json").fogos.Select(f => new VisualCastelo.Chama
        { indice = System.Array.IndexOf(Racas, f.nome[..^2]) * VisualCastelo.Estados + (f.nome[^1] - '0'), posicao = Lugar(f) }).ToArray();

    internal static Vector2[] Losango(float l) => new[] { new Vector2(l, 0f), new Vector2(0f, l / 2f), new Vector2(-l, 0f), new Vector2(0f, -l / 2f), new Vector2(l, 0f) };

    internal static Sprite[] Quadros(Dictionary<string, Sprite> s, string nome) => Enumerable.Range(0, 8).Select(i => s[nome + i]).ToArray();

    // A face da muralha fica a até 6,6 unidades do centro.
    private static void DefinirRaio(CasteloController castelo)
    {
        var so = new SerializedObject(castelo);
        so.FindProperty("raioDeteccao").floatValue = 8f;
        so.ApplyModifiedPropertiesWithoutUndo();
    }

    private static void VestirTorre(GameObject raiz, TipoTorre tipo)
    {
        raiz.transform.localScale = Vector3.one;
        var corpo = raiz.GetComponent<SpriteRenderer>();
        corpo.sprite = FolhaDeSprites.Um("Torres/" + TorresDaRaca.Dona(tipo, TipoRaca.Goblin).ToString().ToLowerInvariant(), $"corpo_{tipo.ToString().ToLowerInvariant()}_0");
        Transform velho = raiz.transform.Find("PontoDisparo"), arma = raiz.transform.Find("Arma");
        if (velho != null) Object.DestroyImmediate(velho.gameObject);
        if (arma == null) (arma = new GameObject("Arma").transform).SetParent(raiz.transform, false);
        var sr = Garantir<SpriteRenderer>(arma.gameObject);
        (sr.sharedMaterial, sr.sortingOrder) = (corpo.sharedMaterial, corpo.sortingOrder + 1);
        Garantir<VisualTorre>(raiz).Configurar(tipo, sr);
        Garantir<OrdemPorProfundidade>(raiz);
    }

    private static void OrdenarProjeteisERecursos()
    {
        foreach (string guid in AssetDatabase.FindAssets("t:Prefab", new[] { "Assets" }))
        {
            string caminho = AssetDatabase.GUIDToAssetPath(guid);
            string nome = Path.GetFileNameWithoutExtension(caminho);
            if (nome is "Fireball" or "Flecha" or "LancaProjetil")
                Editar(caminho, raiz =>
                {
                    raiz.GetComponentInChildren<SpriteRenderer>(true).sortingOrder = OrdemPorProfundidade.AcimaDeTudo;
                    if (nome == "LancaProjetil") raiz.transform.localScale = new Vector3(0.9f, 0.9f, 1f); // 3 unidades, na proporção nova
                });
            else if (nome is "Ouro" or "LootAdaga")
                Editar(caminho, raiz => Garantir<OrdemPorProfundidade>(raiz.GetComponentInChildren<SpriteRenderer>(true).gameObject));
        }
    }

    private static void AplicarNoMapa()
    {
        var cena = EditorSceneManager.OpenScene(Mapa, OpenSceneMode.Single);
        MontarTerreno(GameObject.Find("SpriteChao").GetComponent<SpriteRenderer>());

        var castelo = Object.FindFirstObjectByType<CasteloController>();
        castelo.transform.position = CentroCastelo;
        DefinirRaio(castelo);

        ImportadorFolhaBlender.Folha mapa = ImportadorFolhaBlender.Ler(Pasta + "/MapaNatural.json");
        Transform rotas = GameObject.Find("Rota_Esquerda").transform.parent;
        for (int i = rotas.childCount - 1; i >= 0; i--) Object.DestroyImmediate(rotas.GetChild(i).gameObject);
        CriarRota(rotas, "Rota_Esquerda", mapa.rota.Select(Lugar));
        ProibirConstrucao(mapa);

        // O mapa inteiro cabe em qualquer formato de tela; o que sobra fica escuro.
        Camera.main.backgroundColor = new Color32(16, 24, 38, 255);
        var camera = new SerializedObject(Garantir<CameraResponsiva>(Camera.main.gameObject));
        camera.FindProperty("larguraMapaMundial").floatValue = 60f;
        camera.FindProperty("alturaMapaMundial").floatValue = 33.75f;
        camera.ApplyModifiedPropertiesWithoutUndo();

        EditorSceneManager.MarkSceneDirty(cena);
        EditorSceneManager.SaveScene(cena);
    }

    public static Transform CriarRota(Transform pai, string nome, IEnumerable<Vector2> pontos)
    {
        Transform rota = new GameObject(nome).transform;
        rota.SetParent(pai);
        foreach (Vector2 p in pontos)
        {
            Transform ponto = new GameObject("Ponto").transform;
            ponto.SetParent(rota);
            ponto.position = p;
        }
        return rota;
    }

    // Torre não pode ficar na estrada, no rio nem no castelo.
    private const int PontaDaPonte = 31; // ponto da estrada logo antes da ponte

    private static void ProibirConstrucao(ImportadorFolhaBlender.Folha mapa)
    {
        GameObject antiga = GameObject.Find("SemConstrucao");
        if (antiga != null) Object.DestroyImmediate(antiga);
        var area = new GameObject("SemConstrucao") { layer = LayerMask.NameToLayer("Water") };
        foreach (var (linha, meiaLargura) in new[] { (mapa.rota, 1.5f), (mapa.rio, 1.4f) })
        {
            var faixa = area.AddComponent<EdgeCollider2D>();
            faixa.points = linha.Select(Lugar).ToArray();
            faixa.edgeRadius = meiaLargura;
            faixa.isTrigger = true;
        }
        var castelo = area.AddComponent<PolygonCollider2D>();
        castelo.points = Losango(9.1f).Take(4).Select(p => p + CentroCastelo).ToArray();
        castelo.isTrigger = true;

        GameObject antigo = GameObject.Find("Rio");
        if (antigo != null) Object.DestroyImmediate(antigo);
        Vector2[] rota = mapa.rota.Select(Lugar).ToArray(), agua = mapa.rio.Select(Lugar).ToArray();
        // A água desenhada começa na cachoeira; a barreira sobe até fora da tela.
        agua = agua.Prepend(new Vector2(agua[0].x, 25f)).ToArray();
        new GameObject("Rio") { layer = area.layer }.AddComponent<Rio>().Configurar(agua, rota[PontaDaPonte], rota[PontaDaPonte + 4]);
    }

    public static void MontarTerreno(SpriteRenderer chao)
    {
        chao.sprite = AssetDatabase.LoadAssetAtPath<Sprite>(Pasta + "/ChaoNatural.png");
        chao.transform.localScale = Vector3.one;
        chao.transform.position = Vector3.zero;
        chao.sortingOrder = 0;

        GameObject antigos = GameObject.Find("Enfeites");
        if (antigos != null) Object.DestroyImmediate(antigos);
        CriarEnfeites("MapaNatural", chao.sharedMaterial);
    }

    /// <summary>Árvores, pedras e tudo que tem altura no mapa, com as tochas acesas e a água, se houver.</summary>
    internal static Transform CriarEnfeites(string folha, Material material)
    {
        Transform enfeites = new GameObject("Enfeites").transform;
        Dictionary<string, Sprite> sprites = Sprites(folha);
        ImportadorFolhaBlender.Folha mapa = ImportadorFolhaBlender.Ler($"{Pasta}/{folha}.json");
        // Cada faixa é um pedaço do que tem altura, na profundidade do próprio pé: dá para passar atrás.
        foreach (var p in mapa.posicoes.Where(p => p.nome != "agua"))
        {
            var sr = new GameObject(p.nome).AddComponent<SpriteRenderer>();
            sr.transform.SetParent(enfeites);
            sr.transform.position = Lugar(p);
            sr.sharedMaterial = material;
            sr.sprite = sprites[p.nome];
            sr.sortingOrder = OrdemPorProfundidade.Calcular(p.y);
        }
        var agua = mapa.posicoes.FirstOrDefault(p => p.nome == "agua");
        enfeites.gameObject.AddComponent<CenarioAnimado>().Configurar(agua != null ? Quadros(sprites, "agua_") : null, agua != null ? Lugar(agua) : Vector2.zero,
            Quadros(Sprites("Castelos"), "fogo_"), mapa.fogos.Select(f => new Vector3(f.x, f.y, f.pe)).ToArray());
        return enfeites;
    }

    internal static Dictionary<string, Sprite> Sprites(string folha)
        => AssetDatabase.LoadAllAssetsAtPath($"{Pasta}/{folha}.png").OfType<Sprite>().ToDictionary(x => x.name);

    public static void Preencher(SerializedProperty lista, Object[] itens)
    {
        lista.arraySize = itens.Length;
        for (int i = 0; i < itens.Length; i++) lista.GetArrayElementAtIndex(i).objectReferenceValue = itens[i];
    }
}
#endif
