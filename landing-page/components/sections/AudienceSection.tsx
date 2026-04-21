export default function AudienceSection() {
  return (
    <section id="audience" className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-white scroll-mt-24">
      <div className="mx-auto w-full max-w-6xl">
        <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
          Pour qui ?
        </p>

        <div className="border border-dark/20 rounded-2xl p-5 sm:p-6 bg-dark/5">
          <h2 className="text-2xl sm:text-3xl font-semibold text-dark leading-tight mb-2 max-w-3xl">
            Les clients Castorama en ligne qui préparent une rénovation de salle de bain.
          </h2>
          <p className="text-dark/60 text-sm sm:text-base leading-relaxed max-w-3xl">
            Profil type: propriétaire ou rénovateur de 25 à 55 ans sur castorama.fr, qui compare les produits mais
            manque de confiance pour décider sans l’avis d’un conseiller.
          </p>
        </div>

        <div className="mt-6 grid grid-cols-1 sm:grid-cols-3 gap-3">
          {[
            ["Avant la visite magasin", "Arriver avec une liste claire"],
            ["Avant l’achat", "Comprendre les différences techniques"],
            ["Après l’achat", "Conseils de pose et d’entretien"],
          ].map(([title, desc]) => (
            <div key={title} className="border border-dark/20 rounded-xl p-5">
              <p className="text-dark font-semibold mb-1">{title}</p>
              <p className="text-dark/60 text-sm leading-relaxed">{desc}</p>
            </div>
          ))}
        </div>
      </div>
    </section>
  );
}
