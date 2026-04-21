export default function HeroSection() {
  return (
    <section id="top" className="relative overflow-hidden scroll-mt-24 bg-primary-dark h-[100svh]">
      <div className="pointer-events-none absolute inset-0 z-0">
        <div
          className="absolute inset-0 bg-cover bg-center"
          style={{ backgroundImage: `url('https://cuisinesomega.fr/tendances/wp-content/uploads/2024/07/avantages-douche-italienne.webp')` }}
          aria-hidden="true"
        />
        <div className="absolute inset-0 bg-primary-dark/75" aria-hidden="true" />
      </div>

      <div className="relative z-10 h-full px-5 sm:px-8 lg:px-12">
        <div className="mx-auto w-full max-w-4xl h-full flex items-center justify-center pt-16 sm:pt-20">
          <div className="w-full text-center">
            <h1 className="text-4xl sm:text-5xl lg:text-6xl font-semibold text-white leading-[1.05]">
              Prépare ton projet salle de bain
              <span className="block text-accent">avant de venir en magasin.</span>
            </h1>

            <p className="mt-5 text-white/80 text-base sm:text-lg leading-relaxed max-w-2xl mx-auto">
              CastorBot t’aide à clarifier ton besoin et à choisir des produits compatibles sur castorama.fr.
            </p>

            <div className="mt-8 flex justify-center">
              <a
                href="#demo"
                className="inline-flex items-center justify-center rounded-xl bg-accent px-7 py-3 text-sm font-semibold text-dark hover:bg-accent/85 transition-colors"
              >
                Essayer la démo
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
}
