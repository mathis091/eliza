import Image from "next/image";

export default function Footer() {
  const links = [
    ["#problem", "Problèmes"],
    ["#solution", "Solution"],
    ["#value-chain", "Parcours"],
    ["#kpis", "KPIs"],
    ["#ethics", "Éthique"],
  ] as const;

  return (
    <footer className="border-t border-white/10 bg-primary-dark text-white">
      <div className="mx-auto w-full max-w-6xl px-5 py-10 sm:px-8 lg:px-12">
        <div className="flex flex-col gap-8">
          <div className="flex flex-col gap-6 sm:flex-row sm:items-start sm:justify-between">
            <div className="flex items-center gap-3">
              <Image
                src="/CastorBot-Icon.png"
                alt="CastorBot"
                width={32}
                height={32}
                className="rounded-full"
                unoptimized
              />
              <div>
                <p className="text-white font-semibold leading-tight">CastorBot</p>
                <p className="text-white/70 text-sm">
                  Prototype interne, assistant Castorama dédié à la salle de bain
                </p>
              </div>
            </div>

            <nav className="flex flex-wrap gap-x-6 gap-y-2 text-sm text-white/70">
              {links.map(([href, label]) => (
                <a key={href} href={href} className="hover:text-white transition-colors">
                  {label}
                </a>
              ))}
            </nav>

            <a
              href="#demo"
              className="inline-flex w-fit items-center justify-center rounded-xl bg-accent px-5 py-2.5 text-sm font-semibold text-dark hover:bg-accent/85 transition-colors"
            >
              Essayer la démo
            </a>
          </div>

          <div className="border-t border-white/10 pt-6 flex flex-col gap-2 sm:flex-row sm:items-center sm:justify-between">
            <p className="text-white/60 text-sm">Réservé aux clients Castorama • Données minimisées • Escalade vers un humain si nécessaire</p>

            <Image
              src="/CastorBot-Logo.png"
              alt="CastorBot"
              width={180}
              height={40}
              className="h-5 w-auto opacity-90"
              unoptimized
            />
          </div>
        </div>
      </div>
    </footer>
  );
}
