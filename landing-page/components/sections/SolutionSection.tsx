export default function SolutionSection() {
  return (
    <section
      id="solution"
      className="relative overflow-hidden px-5 py-12 sm:px-8 sm:py-14 lg:px-12 lg:py-20 bg-primary-dark scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <p className="text-accent text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
          La solution
        </p>

        <div className="rounded-2xl border border-white/15 bg-white/10 backdrop-blur p-6 sm:p-8">
          <h2 className="text-2xl sm:text-3xl font-semibold text-white leading-tight mb-2 max-w-3xl border-l-4 border-accent pl-4">
            CastorBot est un assistant IA Castorama dédié à la salle de bain.
          </h2>
          <p className="text-white/80 text-sm sm:text-base leading-relaxed max-w-3xl">
            Sur castorama.fr, il aide le client à choisir, à comparer et à vérifier la compatibilité des produits.
            Son objectif: préparer une visite en magasin plus rapide et plus utile.
          </p>

          <div className="mt-6 grid grid-cols-1 sm:grid-cols-2 gap-3">
            {[
              ["Qualification", "Budget, superficie, style, type de projet"],
              ["Catalogue", "Recommandations sur 7000+ références"],
              ["Compatibilité", "Paroi ↔ receveur, joints, profilés…"],
              ["Conseils pose/entretien", "Après l’achat, moins d’erreurs"],
            ].map(([title, desc]) => (
              <div key={title} className="rounded-xl border border-white/15 bg-white/10 p-4">
                <div className="flex items-center gap-2 mb-1">
                  <span className="h-2.5 w-2.5 rounded-full bg-accent/80" aria-hidden="true" />
                  <p className="text-white font-semibold text-sm">{title}</p>
                </div>
                <p className="text-white/75 text-sm leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
