export default function TrustEthicsSection() {
  const points = [
    [
      "Transparence",
      "CastorBot indique qu’il s’agit d’une IA, et quand il n’est pas sûr (ou quand une validation humaine est préférable).",
    ],
    [
      "Protection des données",
      "Collecte minimale, finalité claire, et pas de réutilisation non consentie des échanges.",
    ],
    [
      "Sécurité & conformité",
      "Recommandations cadrées, pas de consignes dangereuses; redirection vers un conseiller si risque ou ambiguïté.",
    ],
    [
      "Équité",
      "Réponses cohérentes, sans favoritisme; même qualité de service pour tous les clients.",
    ],
  ];

  return (
    <section id="ethics" className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-white scroll-mt-24">
      <div className="mx-auto w-full max-w-6xl">
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <div className="grid grid-cols-1 sm:grid-cols-2 gap-3">
            {points.map(([title, desc]) => (
              <div key={title} className="border border-dark/20 rounded-xl bg-primary/5 p-5">
                <p className="text-dark font-semibold">{title}</p>
                <p className="text-dark/60 text-sm mt-2 leading-relaxed">{desc}</p>
              </div>
            ))}
          </div>
          <div>
            <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">
              Confiance & éthique
            </p>
            <h2 className="text-dark text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight">
              Une IA utile, responsable et cadrée
            </h2>
            <p className="text-dark/60 mt-3 leading-relaxed">
              CastorBot est un assistant pour les clients Castorama. Il doit être fiable, transparent, et savoir passer la main
              quand c’est nécessaire.
            </p>
          </div>
        </div>
      </div>
    </section>
  );
}
