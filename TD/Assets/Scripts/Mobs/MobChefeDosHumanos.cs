using System.Collections.Generic;
using System.Linq;
using UnityEngine;

/// <summary>Chefe de raça. Ergue uma parede de escudos que anda na frente dele: nenhum golpe ou tiro atravessa. Quem passa por ela ou vem pelo lado acerta.</summary>
public class MobChefeDosHumanos : MobController
{
    private const float Visao = 11f, Duracao = 6f, Frente = 2.4f, MeiaLargura = 2.6f, EntreEscudos = 1.35f;

    private static readonly List<MobChefeDosHumanos> EmCampo = new();

    private readonly List<EfeitoVisual> _escudos = new();
    private Vector2 _rumo;

    protected override float Recarga => 11f;
    public bool ParedeDePe => _escudos.Count > 0;
    private Vector2 Meio => (Vector2)transform.position + _rumo * Frente;
    private Vector2 Lado => new(-_rumo.y, _rumo.x);

    private void OnEnable() => EmCampo.Add(this);

    private void OnDisable()
    {
        EmCampo.Remove(this);
        Baixar();
    }

    protected override void Start()
    {
        Ser(420, 20, 5f);
        base.Start();
    }

    // A tropa mais perto ou, sem tropa, a torre.
    private Transform Ameaca()
    {
        UnidadeController tropa = EncontrarInimigoMaisProximo(Visao);
        if (tropa != null || faccao == Faccao.Jogador) return tropa != null ? tropa.transform : null;
        return FindObjectsByType<TorreController>(FindObjectsSortMode.None).Select(t => t.transform)
            .Where(t => Vector2.Distance(t.position, transform.position) <= Visao)
            .OrderBy(t => Vector2.Distance(t.position, transform.position)).FirstOrDefault();
    }

    protected override bool UsarHabilidade()
    {
        Transform ameaca = Ameaca();
        if (ameaca == null) return false;
        Golpear(ameaca, () =>
        {
            Vector2 d = ameaca.position - transform.position;
            _rumo = d.sqrMagnitude > 0.01f ? d.normalized : Vector2.right;
            Baixar();
            for (int i = -1; i <= 1; i++) _escudos.Add(EfeitoVisual.Tocar("muro", Meio, 1f, 2, Duracao));
            Combinacoes.Avisar(this, "Parede de escudos!", Dourado);
            Arrumar();
        });
        return true;
    }

    protected override void Update()
    {
        base.Update();
        _escudos.RemoveAll(e => e == null);
        if (!estaVivo) Baixar();
        Arrumar();
    }

    private void Arrumar()
    {
        for (int i = 0; i < _escudos.Count; i++) _escudos[i].transform.position = Meio + Lado * ((i - 1) * EntreEscudos);
    }

    private void Baixar()
    {
        foreach (EfeitoVisual e in _escudos)
            if (e != null) Destroy(e.gameObject);
        _escudos.Clear();
    }

    /// <summary>O golpe que sai de <paramref name="de"/> bate numa parede antes de chegar no alvo?</summary>
    public static bool Segura(UnidadeController alvo, Vector2 de)
    {
        foreach (MobChefeDosHumanos m in EmCampo)
        {
            if (!m.ParedeDePe || !m.estaVivo || m.faccao != alvo.faccao) continue;
            Vector2 ate = alvo.transform.position;
            float fora = Vector2.Dot(de - m.Meio, m._rumo), dentro = Vector2.Dot(ate - m.Meio, m._rumo);
            if (fora <= 0f || dentro >= 0f) continue;
            Vector2 cruza = Vector2.Lerp(de, ate, fora / (fora - dentro));
            if (Mathf.Abs(Vector2.Dot(cruza - m.Meio, m.Lado)) > MeiaLargura) continue;
            EfeitoVisual.Tocar("golpe", cruza + Vector2.up, 18f, 40)?.Pintar(Dourado);
            return true;
        }
        return false;
    }
}
