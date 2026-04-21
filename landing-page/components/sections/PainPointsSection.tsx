export default function PainPointsSection() {
  return (
    <section
      id="problem"
      className="px-5 py-12 sm:px-8 sm:py-14 lg:px-12 lg:py-20 bg-white scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <div>
          <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
            Problèmes rencontrés
          </p>
          <h2 className="text-dark text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight max-w-3xl">
            Un projet salle de bain, ça se joue sur les détails.
          </h2>
          <p className="text-dark/60 mt-3 max-w-2xl leading-relaxed">
            Sans repères, le client compare mal et perd du temps. L’objectif: rendre la décision simple avant la visite.
          </p>
        </div>

        <div className="mt-10 grid grid-cols-1 lg:grid-cols-2 gap-10">
          <div>
            <p className="text-dark font-semibold">Sans CastorBot</p>
            <p className="text-dark/60 text-sm mt-1">Ce qui bloque la décision</p>

            <div className="relative mt-6 pl-6">
              {[
                ["Trop de choix", "Des centaines de références, difficile de décider."],
                ["Comparaison compliquée", "Verre 6mm vs 8mm, thermostatique vs mécanique…"],
                ["Compatibilités", "Quelle paroi avec quel receveur? Quel joint pour quelle épaisseur?"],
                ["Budget", "Optimiser sans sacrifier la qualité, sans connaître les gammes."],
                ["Attente en magasin", "Un conseiller gère 50 à 100 clients/jour: attente et frustration."],
              ].map(([title, desc]) => (
                <div key={title} className="relative py-4">
                  <div className="absolute -left-[26px] top-6 h-3 w-3 rounded-full bg-accent" aria-hidden="true" />
                  <p className="text-dark font-semibold">{title}</p>
                  <p className="text-dark/60 text-sm mt-1 leading-relaxed">{desc}</p>
                </div>
              ))}
            </div>
          </div>

          <div>
            <p className="text-dark font-semibold">Avec CastorBot</p>
            <p className="text-dark/60 text-sm mt-1">Ce qui change concrètement</p>

            <div className="relative mt-6 pl-6">
              {[
                ["Questions ciblées", "Budget, surface, style, type de projet"],
                ["Recommandations", "Produits Castorama uniquement"],
                ["Comparaison claire", "Différences techniques expliquées simplement"],
                ["Panier cohérent", "Accessoires indispensables inclus"],
              ].map(([title, desc]) => (
                <div key={title} className="relative py-4">
                  <div className="absolute -left-[26px] top-6 h-3 w-3 rounded-full bg-accent" aria-hidden="true" />
                  <p className="text-dark font-semibold">{title}</p>
                  <p className="text-dark/60 text-sm mt-1 leading-relaxed">{desc}</p>
                </div>
              ))}
            </div>

            <p className="mt-6 text-dark/60 text-sm leading-relaxed">
              Résultat: le client arrive en magasin avec une liste de références compatibles et un budget clair.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
