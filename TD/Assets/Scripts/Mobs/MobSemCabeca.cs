using UnityEngine;

/// <summary>Subchefe. Joga a abóbora em chamas, que explode e põe as tropas para correr.</summary>
public class MobSemCabeca : MobController
{
    protected override float Recarga => 7f;

    protected override void Start()
    {
        Ser(600, 30, 6f);
        base.Start();
    }

    protected override bool UsarHabilidade()
    {
        UnidadeController alvo = EncontrarInimigoMaisProximo(9f);
        if (alvo == null) return false;
        StartCoroutine(Jogar("chama", alvo.transform, 1f, 0.5f, () =>
        {
            Vector3 onde = alvo.transform.position;
            EfeitoVisual.Tocar("fogo", onde, 15f, 32);
            foreach (UnidadeController u in Combinacoes.Vizinhos(onde, 3f, OutroLado))
            {
                Ferir(u, TipoDanoCombate.Fogo, 0.8f);
                if (u.EstaVivo) EstadoDaUnidade.De(u).Assustar(onde, 1.8f);
            }
        }));
        Combinacoes.Avisar(this, "Abóbora!", Fogo);
        return true;
    }
}
