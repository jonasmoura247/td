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
            ("semente", "Semente viva", "Entre as ondas, o castelo recupera 1% da vida por segundo.", "mob_entanciao", "Ent Ancião")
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

        PrimeirasHabilidades.CriarAliado("Rato/MobRato", "RatoAliado");
        AssetDatabase.SaveAssets();
        Debug.Log($"[AplicarVisual] {banco.entradas.Length} reliquias e {b.runas.Length} runas");
    }
}
