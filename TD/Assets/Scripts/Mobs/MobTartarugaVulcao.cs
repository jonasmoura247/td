using System.Collections;
using System.Linq;
using UnityEngine;

/// <summary>Chefe. Ferida, se fecha no casco, onde nenhum golpe entra; ao sair, faz chover pedra onde cada tropa está. Quem sai do lugar escapa.</summary>
public class MobTartarugaVulcao : MobAtirador
{
    private const int Pedras = 6;
    private const float NoCasco = 2.5f, Raio = 9f, RaioDaPedra = 1.5f, Queda = 0.7f, Altura = 9f;

    public bool Fechada { get; private set; }

    protected override float Recarga => 9f;

    protected override void Start()
    {
        Ser(700, 26, 3.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (vidaAtual >= vidaMaxima) return false; // só depois de apanhar
        StartCoroutine(Fechar());
        return true;
    }

    private IEnumerator Fechar()
    {
        Fechada = true;
        Combinacoes.Avisar(this, "No casco!", Fogo);
        yield return Arrancar(0.2f, NoCasco);
        Fechada = false;
        if (!estaVivo) yield break;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Fogo, "Chuva de pedras!", 1.8f);
            foreach (UnidadeController u in EmVolta(Raio).OrderBy(u => Vector2.Distance(u.transform.position, transform.position)).Take(Pedras))
                StartCoroutine(Cair(u.transform.position, Random.value * 0.4f));
        });
    }

    private IEnumerator Cair(Vector3 onde, float espera)
    {
        yield return new WaitForSeconds(espera);
        EfeitoVisual sombra = EfeitoVisual.Tocar("marcafica", onde, 1f, -1, Queda), pedra = EfeitoVisual.Tocar("bala_d00", onde + Vector3.up * Altura, 1f, 140, Queda + 0.2f)?.Pintar(Fogo, 1.8f);
        sombra?.Pintar(Color.black, 0.5f);
        for (float t = 0f; t < Queda; t += Time.deltaTime)
        {
            if (pedra != null) pedra.transform.position = onde + Vector3.up * (Altura * (1f - t * t / (Queda * Queda)));
            yield return null;
        }
        if (pedra != null) Destroy(pedra.gameObject);
        EfeitoVisual.Tocar("jorra_brasa", onde, 15f, 32);
        EfeitoVisual.Tocar("racha", onde, 10f, -1);
        TremorDaCamera.Tremer();
        foreach (UnidadeController u in Combinacoes.Vizinhos(onde, RaioDaPedra, OutroLado)) Ferir(u);
    }

    public override bool Defender()
    {
        if (!Fechada) return base.Defender();
        EfeitoVisual.Tocar("escudo", transform.position, 12f, 40);
        return true;
    }
}
