using UnityEngine;

/// <summary>Chefe. O grito corta o golpe de toda tropa em volta, que fica um tempo sem atacar, e derruba flechas e tiros que estão no ar.</summary>
public class MobBanshee : MobAtirador
{
    private const float Raio = 7.5f, Duracao = 2.5f;
    private static readonly Color Agudo = new Color32(110, 236, 240, 255);

    protected override float Recarga => 8f;

    protected override void Start()
    {
        Ser(320, 20, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (EmVolta(Raio).Count == 0) return false;
        NotificarAtaque();
        NoMomentoDoGolpe(() =>
        {
            Onda(Agudo, "Grito!", 2.4f);
            foreach (UnidadeController u in EmVolta(Raio)) EstadoDaUnidade.De(u).Interromper(Duracao);
            foreach (LancaProjetil t in FindObjectsByType<LancaProjetil>(FindObjectsSortMode.None)) Derrubar(t, t.Autor);
            foreach (FireballProjetil t in FindObjectsByType<FireballProjetil>(FindObjectsSortMode.None)) Derrubar(t, t.Autor);
            if (faccao == Faccao.Inimigo) foreach (TiroDeTorre t in FindObjectsByType<TiroDeTorre>(FindObjectsSortMode.None)) Apagar(t);
        });
        return true;
    }

    private void Derrubar(Component tiro, UnidadeController autor)
    {
        if (autor != null && autor.faccao != faccao) Apagar(tiro);
    }

    private void Apagar(Component tiro)
    {
        if (Vector2.Distance(tiro.transform.position, transform.position) > Raio) return;
        EfeitoVisual.Tocar("poeira", tiro.transform.position, 14f, 2)?.Pintar(Agudo, 0.6f);
        Destroy(tiro.gameObject);
    }
}
