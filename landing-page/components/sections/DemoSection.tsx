import Chat from "../Chat";

export default function DemoSection() {
  return (
    <section
      id="demo"
      className="px-5 py-10 sm:px-8 sm:py-12 lg:px-12 lg:py-16 bg-primary/5 border-y border-dark/10 scroll-mt-24"
    >
      <div className="mx-auto w-full max-w-6xl">
        <div>
          <p className="text-primary text-sm sm:text-base lg:text-xl uppercase mb-3 lg:mb-4 tracking-wide">Démo</p>
          <h2 className="text-dark text-2xl sm:text-3xl lg:text-4xl font-bold tracking-tight">
            Testez CastorBot en conditions réelles
          </h2>
          <p className="text-dark/60 mt-3 max-w-2xl leading-relaxed">
            Pose ta question comme un client Castorama (dimensions, style, budget). CastorBot t’aide à clarifier le besoin
            puis à construire une liste de produits cohérente.
          </p>
        </div>

        <div className="mt-8">
          <div className="border border-dark/15 rounded-2xl bg-white overflow-hidden h-[660px]">
            <Chat className="h-full" />
          </div>
        </div>
      </div>
    </section>
  );
}
