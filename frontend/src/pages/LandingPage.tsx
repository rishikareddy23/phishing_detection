import { useState, useEffect } from "react";
import { DottedSurface } from "@/components/ui/dotted-surface";
import { FlowButton } from "@/components/ui/flow-button";
import { Link } from "react-router-dom";
import {
  Shield,
  Search,
  Upload,
  Globe,
  Camera,
  Brain,
  ChevronRight,
  ArrowRight,
  ScanSearch,
  AlertTriangle,
  CheckCircle,
} from "lucide-react";

export default function LandingPage() {
  const isDark = document.documentElement.classList.contains("dark");
  const [, forceUpdate] = useState(0);

  // Re-render when theme changes so isDark is recalculated
  useEffect(() => {
    const observer = new MutationObserver(() => forceUpdate((n) => n + 1));
    observer.observe(document.documentElement, { attributes: true, attributeFilter: ["class"] });
    return () => observer.disconnect();
  }, []);

  return (
    <div className="min-h-screen">
      {/* Hero */}
      <section className="relative min-h-screen flex items-center justify-center overflow-hidden">
        <DottedSurface isDark={isDark} />
        <div className="relative z-10 container mx-auto px-4 text-center">
          <h1 className="text-4xl sm:text-5xl md:text-7xl font-bold tracking-tight mb-6 max-w-4xl mx-auto leading-tight">
            AI Powered{" "}
            <span className="text-black dark:text-white">Phishing Detection</span>{" "}
            System
          </h1>
          <p className="text-lg md:text-xl text-muted-foreground max-w-2xl mx-auto mb-10">
            Detect suspicious websites using AI-based URL and screenshot analysis.
            Stay protected from phishing attacks in real-time.
          </p>
          <div className="flex flex-col sm:flex-row gap-4 justify-center">
            <Link to="/detect">
              <FlowButton text="Analyze URL" />
            </Link>
            <Link to="/detect?tab=screenshot">
              <FlowButton text="Upload Screenshot" />
            </Link>
          </div>
        </div>
      </section>

      {/* Features */}
      <section className="py-24 relative">
        <div className="container mx-auto px-4">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              Powerful <span className="gradient-text">Features</span>
            </h2>
            <p className="text-muted-foreground max-w-xl mx-auto">
              Advanced AI-powered tools to keep you safe from phishing threats.
            </p>
          </div>
          <div className="grid md:grid-cols-3 gap-6 max-w-5xl mx-auto">
            {[
              {
                icon: Globe,
                title: "URL Analysis",
                desc: "Analyze suspicious URLs using AI to detect phishing patterns and malicious indicators.",
              },
              {
                icon: Camera,
                title: "Screenshot Analysis",
                desc: "Upload screenshots of suspicious websites and analyze their visual content for threats.",
              },
              {
                icon: Brain,
                title: "AI Prediction",
                desc: "The system predicts whether the website is safe or malicious with high accuracy.",
              },
            ].map((f, i) => (
              <div
                key={i}
                className="glass-card p-8 group hover:border-primary/30 transition-all duration-300 hover:-translate-y-1"
              >
                <div className="h-12 w-12 rounded-xl bg-primary/10 flex items-center justify-center mb-5 group-hover:glow-primary transition-all">
                  <f.icon className="h-6 w-6 text-primary" />
                </div>
                <h3 className="text-xl font-semibold mb-3">{f.title}</h3>
                <p className="text-muted-foreground text-sm leading-relaxed">{f.desc}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* How it Works */}
      <section className="py-24 bg-muted/30">
        <div className="container mx-auto px-4">
          <div className="text-center mb-16">
            <h2 className="text-3xl md:text-4xl font-bold mb-4">
              How It <span className="gradient-text">Works</span>
            </h2>
            <p className="text-muted-foreground max-w-xl mx-auto">
              Simple yet powerful detection in four easy steps.
            </p>
          </div>
          <div className="grid sm:grid-cols-2 lg:grid-cols-4 gap-6 max-w-5xl mx-auto">
            {[
              {
                step: "01",
                icon: ScanSearch,
                title: "Input",
                desc: "Enter a suspicious URL or upload a screenshot.",
              },
              {
                step: "02",
                icon: Search,
                title: "Analyze",
                desc: "The system analyzes patterns and indicators.",
              },
              {
                step: "03",
                icon: AlertTriangle,
                title: "Detect",
                desc: "AI detects phishing indicators in real-time.",
              },
              {
                step: "04",
                icon: CheckCircle,
                title: "Result",
                desc: "A prediction result is shown to the user.",
              },
            ].map((s, i) => (
              <div key={i} className="relative">
                <div className="glass-card p-6 text-center h-full">
                  <span className="text-xs font-mono font-bold text-primary mb-3 block">
                    STEP {s.step}
                  </span>
                  <div className="h-10 w-10 rounded-lg bg-primary/10 flex items-center justify-center mx-auto mb-4">
                    <s.icon className="h-5 w-5 text-primary" />
                  </div>
                  <h3 className="font-semibold mb-2">{s.title}</h3>
                  <p className="text-muted-foreground text-sm">{s.desc}</p>
                </div>
                {i < 3 && (
                  <div className="hidden lg:flex absolute top-1/2 -right-3 -translate-y-1/2 z-10">
                    <ChevronRight className="h-5 w-5 text-primary/40" />
                  </div>
                )}
              </div>
            ))}
          </div>
          <div className="text-center mt-12">
            <Link to="/detect">
              <FlowButton text="Get Started" />
            </Link>
          </div>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-border/50 py-8">
        <div className="container mx-auto px-4 flex flex-col sm:flex-row items-center justify-between gap-4">
          <div className="flex items-center gap-2">
            <Shield className="h-5 w-5 text-primary" />
            <span className="font-semibold text-sm">PhishGuard AI</span>
          </div>
          <p className="text-xs text-muted-foreground">
            © 2026 PhishGuard AI. Frontend demonstration only.
          </p>
        </div>
      </footer>
    </div>
  );
}
