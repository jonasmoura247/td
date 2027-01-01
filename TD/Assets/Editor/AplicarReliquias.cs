using System.Linq;
using UnityEditor;
using UnityEngine;

/// <summary>Cria as relíquias e as runas do jogo a partir das listas abaixo. Pode rodar de novo.</summary>
public static class AplicarReliquias
{
    private const string Pasta = "Assets/Data/Reliquias/", Folha = "Assets/Resources/Reliquias/icones";
    private const RaridadeReliquia Comum = RaridadeReliquia.Comum, Incomum = RaridadeReliquia.Incomum, Raro = RaridadeReliquia.Raro, Lendario = RaridadeReliquia.Lendario;

    private static readonly (string id, string nome, string texto, RaridadeReliquia raridade)[] Tenda =
    {
        ("moeda", "Moeda furada", "Você começa a fase com 40 de ouro a mais.", Comum),
        ("dado", "Dado viciado", "Cada tropa tem 10% de chance de sair de graça.", Raro),
        ("martelo", "Martelo do pedreiro", "Construir torres custa 10% menos.", Incomum),
        ("bota", "Bota velha", "Suas tropas andam 15% mais rápido.", Comum),
        ("lanterna", "Lanterna", "Suas torres alcançam 8% mais longe.", Incomum),
        ("sino", "Sino rachado", "Chamar a onda antes da hora dá 3 de ouro por segundo que faltava.", Incomum),
        ("cantil", "Cantil", "Entre as ondas, suas tropas recuperam 5% da vida por segundo.", Comum),
        ("ampulheta", "Ampulheta", "Seus poderes recarregam 15% mais rápido.", Raro),
        ("contrato", "Contrato assinado", "Os mercenários ficam 1 fase a mais com você.", Lendario)
    };

    private static readonly (string mundo, (string id, string nome, string texto, string chefe, string nomeDoChefe)[] lista)[] DosChefes =
    {
        ("Natural", new[]
        {
            ("coroa", "Coroa roída", "Cada inimigo morto tem 15% de chance de soltar um rato que luta por você.", "mob_reirato", "Rei Rato"),
            ("ovo", "Ovo âmbar", "Cada compra de tropa tem 10% de chance de vir em dobro.", "mob_formigarainha", "Formiga Rainha"),
            ("presa", "Presa lascada", "Golpes de perto têm 10% de chance de empurrar o inimigo.", "mob_javaliguerra", "Javali de Guerra"),
            ("ferrao", "Ferrão", "O seu veneno dura 30% mais.", "mob_rainhavespa", "Rainha Vespa"),
            ("lingua", "Língua seca", "Cada golpe tem 5% de chance de engolir um inimigo com pouca vida.", "mob_sapoboi", "Sapo-Boi"),
            ("pele", "Pele listrada", "Suas tropas têm 10% de chance de esquivar.", "mob_tigrefantasma", "Tigre Fantasma"),
            ("clava", "Clava do Ogro", "Golpes de tropa têm 6% de chance de atordoar todos em volta.", "mob_ogre", "Ogro"),
            ("penas", "Escudo de penas", "Tropas ao lado de outra levam 10% menos dano.", "mob_rainhaamazona", "Rainha Amazona"),
            ("gorro", "Gorro vermelho", "Golpes de tropa têm 8% de chance de fazer o inimigo voltar um trecho.", "mob_sacivelho", "Saci Velho"),
            ("trompa", "Trompa", "Toque em um inimigo para marcar: ele leva 15% mais dano. Um por vez.", "mob_centaurocapitao", "Centauro Capitão"),
            ("pegada", "Pegada ao contrário", "Um inimigo que cai tem 4% de chance de levantar do seu lado.", "mob_curupiraanciao", "Curupira Ancião"),
            ("semente", "Semente viva", "Entre as ondas, o castelo recupera 1% da vida por segundo.", "mob_ent", "Ent Ancião")
        }),
        ("Gelo", new[]
        {
            ("uivo", "Uivo preso", "Três ou mais tropas juntas atacam 10% mais rápido.", "mob_loboalfa", "Lobo Alfa"),
            ("saco", "Saco sem fundo", "Cada inimigo morto tem 10% de chance de dar o dobro de ouro.", "mob_ladraomor", "Duende Ladrão-Mor"),
            ("pena", "Pena de aço", "Inimigos que voam levam 20% mais dano.", "mob_rainhaharpia", "Rainha Harpia"),
            ("escama", "Escama fria", "O frio deixa os inimigos 15% mais lentos.", "mob_serpenteancia", "Serpente Anciã"),
            ("veu", "Véu", "Inimigos que atacam de longe alcançam 10% menos.", "mob_damanevasca", "Dama da Nevasca"),
            ("marfim", "Marfim", "Suas torres têm 15% de chance de ignorar um feitiço.", "mob_morsaalmirante", "Morsa Almirante"),
            ("coracao", "Coração gelado", "Golpes de tropa têm 5% de chance de congelar.", "mob_yeti", "Yeti"),
            ("anzol", "Anzol", "Tiros de torre têm 6% de chance de puxar o inimigo para trás.", "mob_ipupiararei", "Ipupiara Rei"),
            ("frasco", "Frasco escuro", "Cada tropa que cai deixa as outras 5% mais fortes, até 50%.", "mob_capeloboanciao", "Capelobo Ancião"),
            ("peitoral", "Peitoral partido", "Suas tropas devolvem 10% do dano a quem bate de perto.", "mob_generalcongelado", "General Congelado"),
            ("osso", "Osso do cerco", "O castelo tem 15% mais vida.", "mob_mamutecerco", "Mamute de Cerco"),
            ("sopro", "Sopro engarrafado", "Inimigos congelados estilhaçam com o dobro de força.", "mob_dragao", "Dragão de Gelo")
        }),
        ("Magma", new[]
        {
            ("espelho", "Espelho de brasa", "Golpes de tropa têm 8% de chance de acertar duas vezes.", "mob_diabretemor", "Diabrete-Mor"),
            ("calice", "Cálice vermelho", "Tropas que lutam de perto se curam em 6% do dano de cada golpe.", "mob_morcegorei", "Morcego Rei"),
            ("faixa", "Faixa de guerra", "Tropas com menos de 30% da vida batem 30% mais forte.", "mob_orcsenhor", "Orc Senhor da Guerra"),
            ("coleira", "Coleira de três", "Golpes de tropa têm 8% de chance de acertar mais 2 inimigos por perto.", "mob_cerbero", "Cérbero"),
            ("cauda", "Cauda em brasa", "Inimigo que morre pegando fogo deixa fogo no chão.", "mob_salamandrarainha", "Salamandra Rainha"),
            ("adaga", "Adaga do ritual", "Quando uma tropa cai, as que estão perto recuperam 15% da vida.", "mob_sumocultista", "Sumo Cultista"),
            ("nucleo", "Núcleo partido", "Tiros de torre têm 12% de chance de mandar metade do dano para outro inimigo.", "mob_golempedra", "Golem"),
            ("ferradura", "Ferradura quente", "Golpes de tropa têm 8% de chance de pôr fogo no inimigo.", "mob_mulainfernal", "Mula Infernal"),
            ("chama", "Chama azul", "O fogo causa 20% mais dano.", "mob_elementalazul", "Elemental Azul"),
            ("casco", "Casco rachado", "Tropas paradas levam 12% menos dano.", "mob_tartarugavulcao", "Tartaruga Vulcão"),
            ("olho_fogo", "Olho de fogo", "Golpes de tropa têm 8% de chance de cegar: o inimigo erra o próximo golpe.", "mob_boitataancestral", "Boitatá Ancestral"),
            ("vulcao", "Pedra do vulcão", "A cada 25 inimigos mortos, uma pedra de lava cai onde há mais deles.", "mob_senhor", "Senhor do Vulcão")
        }),
        ("Deserto", new[]
        {
            ("cranio", "Crânio coroado", "A tropa que ia morrer tem 12% de chance de ficar com 1 de vida.", "mob_esqueletorei", "Esqueleto Rei"),
            ("escaravelho", "Escaravelho de ouro", "Golpes de tropa pelas costas causam 20% mais dano.", "mob_escaravelhodourado", "Escaravelho Dourado"),
            ("garra", "Garra do abutre", "Inimigos com menos de 25% da vida levam 20% mais dano.", "mob_abutrerei", "Abutre Rei"),
            ("escorpiao", "Cauda do escorpião", "Inimigos envenenados batem 15% mais fraco.", "mob_escorpiaoimperador", "Escorpião Imperador"),
            ("sagrada", "Faixa sagrada", "Os inimigos se curam só pela metade.", "mob_mumiasacerdotisa", "Múmia Sacerdotisa"),
            ("olho_pedra", "Olho de pedra", "Golpes de tropa têm 4% de chance de virar o inimigo em pedra por 2 segundos. Não pega em chefes.", "mob_nagarainha", "Naga Rainha"),
            ("chifre", "Chifre do labirinto", "Cada golpe seguido no mesmo inimigo causa 4% mais dano, até 20%.", "mob_minotauro", "Minotauro"),
            ("boneco", "Boneco amarrado", "Quem mata uma tropa sua perde 15% da vida. Chefes perdem 3%.", "mob_corposecoanciao", "Corpo-seco Ancião"),
            ("lampada", "Lâmpada", "Cada onda sorteia um bônus: 15% de dano, 15% de pressa ao atacar ou 25% de ouro.", "mob_geniomaior", "Gênio Maior"),
            ("pepita", "Pepita viva", "Os mineiros trazem 15% mais ouro.", "mob_maedoouroreal", "Mãe-do-ouro Real"),
            ("dente", "Dente do verme", "Os inimigos ficam 20% mais lentos nos primeiros 8 segundos de estrada.", "mob_vermecolossal", "Verme Colossal"),
            ("mascara", "Máscara do Faraó", "Cada chefe morto levanta 2 múmias que lutam por você por 20 segundos.", "mob_farao", "Faraó")
        }),
        ("Sombria", new[]
        {
            ("novelo", "Novelo de teia", "Tiros de torre têm 8% de chance de prender o inimigo por 1 segundo.", "mob_viuvanegra", "Viúva-Negra"),
            ("varinha", "Varinha da fada", "Os seus poderes causam 20% mais dano.", "mob_rainhafada", "Rainha Fada"),
            ("mao", "Mão podre", "Quem acerta uma tropa sua fica 10% mais fraco por 3 segundos.", "mob_zumbigigante", "Zumbi Gigante"),
            ("chapeu", "Chapéu de palha", "Inimigos que atacam de longe erram 12% dos tiros.", "mob_reiespantalho", "Rei Espantalho"),
            ("pente", "Pente de prata", "Golpes de tropa têm 8% de chance de interromper o ataque do inimigo.", "mob_banshee", "Banshee"),
            ("apito", "Apito da Matinta", "Tropas e torres têm 6% a mais de chance de acerto crítico.", "mob_matintaancia", "Matinta Anciã"),
            ("abobora", "Abóbora acesa", "Cada inimigo morto tem 10% de chance de explodir.", "mob_semcabeca", "Cavaleiro sem Cabeça"),
            ("caldeirao", "Caldeirão", "Golpes de tropa têm 3% de chance de virar o inimigo em sapo por 3 segundos. Não pega em chefes.", "mob_bruxamestra", "Bruxa-Mestra"),
            ("asa", "Asa de pedra", "Tropas juntas dividem entre elas 20% do dano.", "mob_gargulaguardia", "Gárgula Guardiã"),
            ("lua", "Lua de prata", "A tropa que mata um inimigo ataca 20% mais rápido por 3 segundos.", "mob_lobisomemalfa", "Lobisomem Alfa"),
            ("caixinha", "Caixinha de ninar", "Golpes de tropa têm 4% de chance de fazer o inimigo dormir. Não pega em chefes.", "mob_cucarainha", "Cuca Rainha"),
            ("livro", "Livro dos mortos", "A tropa que cai tem 10% de chance de voltar como esqueleto por 20 segundos.", "mob_lich", "Lich")
        })
    };

    private static readonly (string id, string nome, string texto, TipoEfeitoRuna tipo, float chance, float valor)[] Runas =
    {
        ("runa_eco_guerreiro", "Eco de dor", "15% de chance de o golpe tirar mais 5% da vida total.", TipoEfeitoRuna.DanoEcoAoReceberDano, .15f, .05f),
        ("runa_crit_guerreiro", "Crítico brutal", "20% de chance de o golpe causar 150% do dano.", TipoEfeitoRuna.CriticoAoReceberDano, .20f, 1.5f),
        ("toque_venenoso", "Toque venenoso", "10% de chance de o golpe envenenar.", TipoEfeitoRuna.VenenoAoReceberDano, .10f, 0f),
        ("runa_brasa", "Brasa", "10% de chance de o golpe queimar.", TipoEfeitoRuna.Queimar, .10f, 0f),
        ("runa_geada", "Geada", "10% de chance de o golpe deixar lenta.", TipoEfeitoRuna.Gelar, .10f, 0f),
        ("runa_faisca", "Faísca", "10% de chance de o golpe dar choque.", TipoEfeitoRuna.Eletrocutar, .10f, 0f),
        ("runa_corte", "Corte fundo", "10% de chance de o golpe fazer sangrar.", TipoEfeitoRuna.Sangrar, .10f, 0f),
        ("runa_oleo", "Óleo", "8% de chance de o golpe sujar de óleo.", TipoEfeitoRuna.Olear, .08f, 0f),
        ("runa_peso", "Peso", "5% de chance de o golpe atordoar.", TipoEfeitoRuna.Atordoar, .05f, 1.2f),
        ("runa_casco", "Quebra-casco", "Seus golpes ignoram 20% da armadura dela.", TipoEfeitoRuna.FurarArmadura, 1f, .20f),
        ("runa_cacador", "Caçador", "Ela leva 10% mais dano.", TipoEfeitoRuna.DanoAMais, 1f, .10f),
        ("runa_carrasco", "Carrasco", "Com pouca vida, ela leva 25% mais dano.", TipoEfeitoRuna.DanoComPoucaVida, 1f, .25f),
        ("runa_corrente", "Corrente", "10% de chance de o golpe pular para outra.", TipoEfeitoRuna.Saltar, .10f, 0f),
        ("runa_estouro", "Estouro", "15% de chance de explodir ao morrer.", TipoEfeitoRuna.ExplodirAoMorrer, .15f, .30f),
        ("runa_ganancia", "Ganância", "10% de chance de dar ouro em dobro.", TipoEfeitoRuna.OuroEmDobro, .10f, 0f),
        ("runa_medo", "Medo", "5% de chance de andar para trás por um instante.", TipoEfeitoRuna.Assustar, .05f, 1.2f),
        ("runa_silencio", "Silêncio", "15% de chance de a habilidade dela falhar.", TipoEfeitoRuna.Calar, .15f, 0f),
        ("runa_sede", "Sede", "20% de chance de curar um quinto da vida de quem a mata.", TipoEfeitoRuna.CurarQuemMata, .20f, .20f)
    };

    [MenuItem("TD/Aplicar Relíquias e Runas")]
    public static void Aplicar()
    {
        AssetDatabase.Refresh();
        ImportadorFolhaBlender.Importar(Folha + ".json");
        Sprite[] icones = AssetDatabase.LoadAllAssetsAtPath(Folha + ".png").OfType<Sprite>().ToArray();
        Sprite Icone(string nome) => icones.First(s => s.name == nome);

        var banco = AssetDatabase.LoadAssetAtPath<ReliquiaDatabase>("Assets/Prefabs/Reliquias/ReliquiaDatabase.asset");
        ReliquiaDef Fazer(string id, string nome, string texto, RaridadeReliquia raridade)
        {
            string caminho = $"{Pasta}Reliquia_{id}.asset";
            var r = AssetDatabase.LoadAssetAtPath<ReliquiaDef>(caminho);
            if (r == null) AssetDatabase.CreateAsset(r = ScriptableObject.CreateInstance<ReliquiaDef>(), caminho);
            (r.idReliquia, r.nomeExibicao, r.descricao, r.raridade, r.icone, r.iconeApagado) = ("reliquia_" + id, nome, texto, raridade, Icone(id), Icone("apagada_" + id));
            EditorUtility.SetDirty(r);
            return r;
        }
        ReliquiaDef[] antigas = { banco.ObterPorId(ReliquiaIds.OlhoQueNadaVe), banco.ObterPorId(ReliquiaIds.CarvaoEnxofreSalitre), banco.ObterPorId(ReliquiaIds.BussolaVerme) };
        foreach ((ReliquiaDef r, string desenho) in antigas.Zip(new[] { "olho", "carvao", "bussola" }, (r, d) => (r, d)))
        {
            r.iconeApagado = Icone("apagada_" + desenho);
            EditorUtility.SetDirty(r);
        }
        var todas = antigas.ToList();
        foreach (var t in Tenda)
        {
            ReliquiaDef r = Fazer(t.id, t.nome, t.texto, t.raridade);
            r.guardada = t.id == "contrato"; // só faz sentido quando os heróis chegarem
            todas.Add(r);
        }
        foreach (var (mundo, lista) in DosChefes)
            foreach (var t in lista)
            {
                ReliquiaDef r = Fazer(t.id, t.nome, t.texto, Raro);
                (r.chefe, r.nomeDoChefe, r.mundo) = (t.chefe, t.nomeDoChefe, mundo);
                todas.Add(r);
            }
        banco.entradas = todas.ToArray();
        EditorUtility.SetDirty(banco);

        BestiarioDatabase b = BestiarioCatalogoUtil.CarregarOuNull(null);
        b.runas = Runas.Select(t =>
        {
            BestiarioRunaDef r = b.ObterRuna(t.id) ?? new BestiarioRunaDef { id = t.id };
            (r.nomeExibicao, r.descricaoCatalogo, r.icone, r.tipoEfeito, r.parametroChance, r.parametroValor) = (t.nome, t.texto, Icone(t.id), t.tipo, t.chance, t.valor);
            return r;
        }).ToArray();
        EditorUtility.SetDirty(b);

        foreach ((string de, string nome) in new[] { ("Rato/MobRato", "RatoAliado"), ("Mumia/MobMumia", "MumiaAliada"), ("Esqueleto/MobEsqueleto", "EsqueletoAliado"), ("Sapo/MobSapo", "Sapo") }) PrimeirasHabilidades.CriarAliado(de, nome);
        AssetDatabase.SaveAssets();
        Debug.Log($"[AplicarVisual] {banco.entradas.Length} reliquias e {b.runas.Length} runas");
    }
}
