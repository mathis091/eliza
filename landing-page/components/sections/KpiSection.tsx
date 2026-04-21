export default function KpiSection() {
  const kpis = [
    ["Taux de conversion", "Plus de paniers qualifiés qui deviennent des achats"],
    ["Panier moyen", "Recommandations + accessoires indispensables"],
    ["Temps de réponse", "Réponses immédiates 24/7, même aux pics"],
    ["Satisfaction", "Conseils clairs + transparence sur les limites"],
    ["Redirection conseiller", "Escalade fluide quand c’est nécessaire"],
    ["Coût par contact", "Automatisation des demandes répétitives"],
  ];

  return (
    <section
      id="kpis"
      className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-primary/5 border-y border-dark/10 scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
          KPIs
        </p>

        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6 items-start">
          <div>
            <h2 className="text-dark text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight">
              Mesurer l’impact, pas juste les messages
            </h2>
            <p className="text-dark/60 mt-3 leading-relaxed">
              L’objectif n’est pas de “faire parler un chatbot”. CastorBot doit améliorer l’expérience client et la performance
              commerciale, avec des indicateurs suivis.
            </p>
          </div>

          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {kpis.map(([name, desc]) => (
              <div key={name} className="border border-dark/20 rounded-xl bg-white p-5">
                <p className="text-dark font-semibold">{name}</p>
                <p className="text-dark/60 text-sm mt-2 leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
