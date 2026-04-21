export default function ValueChainSection() {
  const roadmap = [
    {
      step: "01",
      badge: "Client",
      title: "Idée → cadrage rapide",
      desc: "Le client décrit son projet (type de douche/baignoire, dimensions, style, budget). CastorBot repère immédiatement ce qui manque.",
      output: "Un brief clair et actionnable",
    },
    {
      step: "02",
      badge: "CastorBot",
      title: "Questions utiles, zéro blabla",
      desc: "Qualification en 4–6 questions maximum (contraintes techniques, pose, délais, configuration de la pièce).",
      output: "Contraintes + critères validés",
    },
    {
      step: "03",
      badge: "Catalogue Castorama",
      title: "Recommandations compatibles",
      desc: "Proposition de références Castorama uniquement, avec explications simples (compatibilité, alternatives, gamme).",
      output: "Shortlist de produits cohérente",
    },
    {
      step: "04",
      badge: "CastorBot",
      title: "Panier complet (les “petits indispensables” inclus)",
      desc: "Ajout des accessoires nécessaires (joints, fixations, profilés, entretien) et vérifications de compatibilité.",
      output: "Panier prêt + moins d’erreurs",
    },
    {
      step: "05",
      badge: "Magasin / RDV",
      title: "Prochaine action nette",
      desc: "Selon le cas: passage en magasin avec liste prête, demande de devis, ou prise de RDV avec un conseiller.",
      output: "Conversion sans friction",
    },
  ] as const;

  return (
    <section
      id="value-chain"
      className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-primary/5 border-y border-dark/10 scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <div className="flex items-end justify-between gap-4 flex-wrap">
          <div>
            <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
              Parcours
            </p>
            <h2 className="text-dark text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight">
              De l’idée au panier, sans friction
            </h2>
          </div>
        </div>

        <div className="mt-10 grid grid-cols-1 lg:grid-cols-12 gap-8 items-start">
          <div className="lg:col-span-8">
            <div className="relative">
              <div aria-hidden="true" className="absolute left-4 sm:left-5 top-3 bottom-3 w-px bg-primary/20" />

              <ol className="space-y-4">
                {roadmap.map((item) => (
                  <li key={item.step} className="relative pl-12 sm:pl-14">
                    <div className="absolute left-0 top-5 h-9 w-9 sm:h-10 sm:w-10 items-center justify-center rounded-full bg-white border border-primary/30 text-dark font-semibold flex shadow-sm">
                      {item.step}
                    </div>

                    <div className="rounded-2xl border border-dark/10 bg-white p-5 sm:p-6 shadow-sm">
                      <div className="flex flex-wrap items-start justify-between gap-3">
                        <div>
                          <div className="flex flex-wrap items-center gap-2">
                            <p className="text-dark font-semibold">{item.title}</p>
                            <span className="inline-flex items-center rounded-full border border-primary/20 bg-primary/10 px-2.5 py-1 text-xs font-medium text-dark/70">
                              {item.badge}
                            </span>
                          </div>
                          <p className="text-dark/60 mt-2 leading-relaxed">{item.desc}</p>
                        </div>

                        <div className="flex-shrink-0">
                          <p className="text-dark/50 text-xs uppercase tracking-wide">Livrable</p>
                          <p className="text-dark text-sm font-medium mt-1">{item.output}</p>
                        </div>
                      </div>
                    </div>
                  </li>
                ))}
              </ol>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
