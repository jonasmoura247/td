using System.Linq;
using UnityEngine;

/// <summary>Chefe. Engole uma tropa por vez; ela volta quando ele cai.</summary>
public class MobSapoBoi : MobController
{
    private const float Lingua = 5f;

    public UnidadeController Engolida { get; private set; }

    protected override float Recarga => 6f;

    protected override void Start()
    {
        Ser(380, 18, 4.5f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        if (Engolida != null) return false;
        UnidadeController alvo = TropaPerto(Lingua);
        if (alvo == null) return false;
        NotificarAtaque();
        if (TryGetComponent(out AnimadorCriatura animador)) animador.OlharPara(alvo.transform.position);
        NoMomentoDoGolpe(() =>
        {
            if (alvo == null || !alvo.EstaVivo || alvo.faccao == faccao) return;
            Engolida = alvo;
            alvo.gameObject.SetActive(false);
            Combinacoes.Avisar(this, "Engoliu!", Verde);
        });
        return true;
    }

    private void Soltar()
    {
        if (Engolida == null) return;
        Engolida.transform.position = transform.position;
        Engolida.gameObject.SetActive(true);
        EfeitoVisual.Tocar("poeira", transform.position, 12f, 2)?.Pintar(Verde);
        Combinacoes.Avisar(Engolida, "Livre!", Verde);
        Engolida = null;
    }

    protected override void Morrer()
    {
        Soltar();
        base.Morrer();
    }

    protected override void OnDestroy()
    {
        if (gameObject.scene.isLoaded) Soltar(); // saiu do mapa sem morrer
        base.OnDestroy();
    }
}
