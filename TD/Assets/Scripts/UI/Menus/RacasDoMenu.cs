using System.Linq;

/// <summary>Textos de cada raça nos menus. Ordem de TipoRaca.</summary>
public static class RacasDoMenu
{
    public class Ficha { public string nome, descricao, armadura; public (string criatura, string nome)[] tropas; }

    private static readonly Ficha[] Todas =
    {
        new Ficha { nome = "Goblins", descricao = "Caóticos e oportunistas, goblins vivem à margem da ordem. Pequenos em tamanho, mas numerosos e imprevisíveis, sobrevivem pela astúcia e pela força do grupo.", armadura = "Couro sujo", tropas = new[] { ("GoblinLanceiro", "Lanceiro"), ("GoblinFeiticeiro", "Feiticeiro"), ("Goblin", "Guerreiro"), ("GoblinMineiro", "Mineiro") } },
        new Ficha { nome = "Humanos", descricao = "Adaptáveis e ambiciosos, os humanos crescem rápido e conquistam pelo esforço. Não são os mais fortes nem os mais antigos, mas compensam com estratégia e determinação.", armadura = "Ferro", tropas = new[] { ("HumanoArqueiro", "Arqueiro"), ("HumanoFeiticeiro", "Feiticeiro"), ("HumanoGuerreiro", "Guerreiro"), ("HumanoMineiro", "Mineiro") } },
        new Ficha { nome = "Elfos", descricao = "Antigos e profundamente ligados à natureza, os elfos vivem em harmonia com a magia. São precisos e agem com elegância e cautela, protegendo florestas e segredos ancestrais.", armadura = "Manto encantado", tropas = new[] { ("ElfoAssassino", "Assassino"), ("ElfoMago", "Mago"), ("ElfoMineiro", "Mineiro") } },
        new Ficha { nome = "Anões", descricao = "Resistentes e honrados, os anões habitam as profundezas das montanhas. São mestres na forja e na construção, e defendem seus lares com uma determinação difícil de quebrar.", armadura = "Placa de forja", tropas = new[] { ("AnaoBucaneiro", "Bucaneiro"), ("AnaoMago", "Mago"), ("AnaoGuerreiro", "Guerreiro"), ("AnaoMineiro", "Mineiro") } }
    };
    private static readonly string[] Danos = { "dano físico", "fogo", "veneno", "magia" };

    public static Ficha De(TipoRaca raca) => Todas[(int)raca];

    /// <summary>Símbolo da tropa em Resources/Hud: só o goblin guerreiro tem nome diferente da folha de criaturas.</summary>
    public static string Simbolo(string criatura) => criatura == "Goblin" ? "GoblinGuerreiro" : criatura;

    /// <summary>A que a raça resiste e a que é fraca, lido da tabela que vale na batalha.</summary>
    public static (string resiste, string fraca) Defesa(TipoRaca raca)
    {
        var a = TabelaDeArmaduras.Da(raca);
        float[] v = { a.fisico, a.fogo, a.veneno, a.magia };
        return (string.Join(" e ", Danos.Where((_, i) => v[i] > 0f)), string.Join(" e ", Danos.Where((_, i) => v[i] < 0f)));
    }
}
