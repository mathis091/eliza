import Image from "next/image";

const NAV_LINKS = [
  ["#problem", "Problèmes"],
  ["#solution", "Solution"],
  ["#value-chain", "Parcours"],
  ["#kpis", "KPIs"],
  ["#ethics", "Éthique"],
] as const;

export default function Navbar() {
  return (
    <header className="fixed top-0 inset-x-0 z-40 border-b border-dark/10 bg-white/85 backdrop-blur-md">
      <div className="mx-auto w-full max-w-6xl px-5 sm:px-8 lg:px-12">
        <div className="flex h-16 items-center justify-between gap-4">
          <a href="#top" className="flex items-center">
            <Image
              src="/CastorBot-Logo.png"
              alt="CastorBot"
              width={180}
              height={40}
              className="h-6 w-auto"
              unoptimized
              priority
            />
          </a>

          <nav className="hidden lg:flex items-center gap-8 text-sm font-medium text-dark/60">
            {NAV_LINKS.map(([href, label]) => (
              <a key={href} href={href} className="hover:text-dark transition-colors">
                {label}
              </a>
            ))}
          </nav>

          <a
            href="#demo"
            className="rounded-xl bg-primary px-5 py-2.5 text-sm font-semibold text-white hover:bg-primary-dark transition-colors flex-shrink-0"
          >
            Essayer la démo
          </a>
        </div>
      </div>
    </header>
  );
}
