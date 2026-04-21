export default function BusinessGoalsSection() {
  return (
    <section
      id="goals"
      className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-primary/5 border-y border-dark/10 scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
          Objectifs business
        </p>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          {[
            [
              "Acquisition",
              "Transformer les visiteurs en visites magasin qualifiées (liste de références + budget validé).",
            ],
            [
              "Automation",
              "Répondre 24/7 aux questions simples et libérer les conseillers pour les projets complexes.",
            ],
            [
              "Revenue",
              "Augmenter le panier moyen grâce à la vente croisée (paroi → joints + profilés + receveur…).",
            ],
            [
              "Retention",
              "Accompagner après achat: pose, entretien, redirection vers un pro si besoin.",
            ],
          ].map(([title, desc]) => (
            <div key={title} className="border border-dark/20 rounded-xl bg-white p-5">
              <p className="text-dark font-semibold mb-2">{title}</p>
              <p className="text-dark/60 text-sm leading-relaxed">{desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
