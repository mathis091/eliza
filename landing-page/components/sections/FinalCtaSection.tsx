export default function FinalCtaSection() {
  return (
    <section id="contact" className="px-5 py-12 sm:px-8 sm:py-14 lg:px-12 lg:py-20 bg-primary-dark scroll-mt-24">
      <div className="mx-auto w-full max-w-6xl">
        <div className="border border-white/15 rounded-2xl bg-white/10 backdrop-blur p-6 sm:p-8 lg:p-10">
          <div className="flex flex-col lg:flex-row lg:items-center lg:justify-between gap-6">
            <div>
              <h2 className="text-white text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight">
                Prêt à améliorer l’expérience salle de bain?
              </h2>
              <p className="text-white/80 mt-3 max-w-2xl leading-relaxed">
                CastorBot aide les clients Castorama à choisir, composer et acheter plus facilement. Une IA utile, cadrée, et
                mesurable.
              </p>
            </div>

            <div className="flex flex-col sm:flex-row gap-3">
              <a href="#demo" className="rounded-lg bg-white text-dark px-5 py-3 font-semibold hover:bg-white/90 transition">
                Essayer la démo
              </a>
            </div>
          </div>

          <div className="mt-6 border-t border-white/15 pt-5 text-white/70 text-sm">
            Réservé aux clients Castorama • Données minimisées • Escalade vers un humain quand nécessaire
          </div>
        </div>
      </div>
    </section>
  );
}
