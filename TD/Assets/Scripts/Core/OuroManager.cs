using UnityEngine;
using System;

/// <summary>
/// Singleton Unity que expõe OuroLogica ao runtime do jogo.
/// Toda regra de negócio vive em <see cref="OuroLogica"/> — testável sem MonoBehaviour.
/// </summary>
public class OuroManager : MonoBehaviour
{
    public static OuroManager Instance { get; private set; }

    [Header("Configuração")]
    [SerializeField] private int ouroInicial = 0;

    /// <summary>Lógica pura de ouro. Acessível para testes de integração.</summary>
    public OuroLogica Logica { get; private set; }

    /// <summary>A madeira segue as mesmas regras do ouro: nunca fica negativa.</summary>
    public OuroLogica Madeira { get; private set; }

    /// <summary>Disparado quando o valor do ouro muda (valor atual).</summary>
    public event Action<int> OnOuroAlterado
    {
        add    => Logica.OnOuroAlterado += value;
        remove => Logica.OnOuroAlterado -= value;
    }

    /// <summary>Proxy estatico: disparado ao adicionar ouro (delta, total).</summary>
    public static event Action<int, int> OnOuroAdicionadoStatic;
    /// <summary>Proxy estatico: disparado ao gastar ouro (delta).</summary>
    public static event Action<int> OnOuroGastoStatic;

    /// <summary>Quanto vale derrubar este inimigo: os mais fortes pagam mais.</summary>
    public static int Recompensa(UnidadeController u) => u.faccao == Faccao.Inimigo && !u.Reforco ? Mathf.Max(8, u.vidaMaxima / 8) : 0;

    private void PagarPelaMorte(UnidadeController u) => AdicionarOuro(HabilidadeDoJogador.OuroPorMorte(Recompensa(u)) * (RunaEstadoInimigo.Saiu(u, TipoEfeitoRuna.OuroEmDobro) ? 2 : 1));

    private void OnDestroy() => UnidadeController.OnUnidadeMorreu -= PagarPelaMorte;

    private void Awake()
    {
        if (Instance == null)
        {
            Instance = this;
            Logica = new OuroLogica(ouroInicial);
            Madeira = new OuroLogica(ColetaRegras.MadeiraInicial);
            Logica.OnOuroAdicionado += (delta, total) => OnOuroAdicionadoStatic?.Invoke(delta, total);
            UnidadeController.OnUnidadeMorreu += PagarPelaMorte;
            Logica.OnOuroGasto      += delta           => OnOuroGastoStatic?.Invoke(delta);
        }
        else
        {
            Destroy(gameObject);
        }
    }

    /// <summary>Retorna a quantidade atual de ouro.</summary>
    public int GetOuro() => Logica.GetOuro();

    /// <summary>Adiciona ouro. Retorna a quantidade efetivamente adicionada.</summary>
    public int AdicionarOuro(int quantidade) => Logica.AdicionarOuro(quantidade);

    /// <summary>Gasta ouro se houver saldo. Retorna true se conseguiu gastar.</summary>
    public bool GastarOuro(int quantidade) => Logica.GastarOuro(quantidade);

    /// <summary>Define o ouro diretamente (ex.: ao carregar save).</summary>
    public void SetOuro(int valor) => Logica.SetOuro(valor);
}
