import Navbar from "@/components/layout/Navbar";
import AudienceSection from "@/components/sections/AudienceSection";
import BusinessGoalsSection from "@/components/sections/BusinessGoalsSection";
import DemoSection from "@/components/sections/DemoSection";
import HeroSection from "@/components/sections/HeroSection";
import KpiSection from "@/components/sections/KpiSection";
import PainPointsSection from "@/components/sections/PainPointsSection";
import SolutionSection from "@/components/sections/SolutionSection";
import TrustEthicsSection from "@/components/sections/TrustEthicsSection";
import ValueChainSection from "@/components/sections/ValueChainSection";
import Footer from "@/components/layout/Footer";

export default function Home() {
  return (
    <main className="min-h-screen bg-white overflow-x-hidden">
      <Navbar />
      <HeroSection />
      <PainPointsSection />
      <SolutionSection />
      <AudienceSection />
      <BusinessGoalsSection />
      <ValueChainSection />
      <DemoSection />
      <KpiSection />
      <TrustEthicsSection />
      <Footer />
    </main>
  );
}