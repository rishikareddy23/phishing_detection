import { useState, useRef, useCallback } from "react";
import { useSearchParams } from "react-router-dom";
import { FlowButton } from "@/components/ui/flow-button";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Badge } from "@/components/ui/badge";
import { useToast } from "@/hooks/use-toast";
import {
  Search,
  Upload,
  Shield,
  AlertTriangle,
  CheckCircle,
  Loader2,
  ArrowLeft,
  X,
  ImageIcon,
} from "lucide-react";
import { cn } from "@/lib/utils";

type Result = { status: "safe" | "phishing"; confidence: number; url?: string } | null;

export default function DetectionPage() {
  const [searchParams] = useSearchParams();
  const initialTab = searchParams.get("tab") === "screenshot" ? "screenshot" : "url";
  const [tab, setTab] = useState<"url" | "screenshot">(initialTab);
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<Result>(null);
  const [image, setImage] = useState<string | null>(null);
  const [imageFile, setImageFile] = useState<File | null>(null);
  const [showWarning, setShowWarning] = useState(false);
  const fileRef = useRef<HTMLInputElement>(null);
  const { toast } = useToast();

  // ---- Real API call for URL analysis ----
  const analyzeUrl = useCallback(async () => {
    if (!url.trim()) return;

    setLoading(true);
    setResult(null);
    setShowWarning(false);

    try {
      const response = await fetch("/api/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ url: url.trim() }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Prediction failed");
      }

      const res: Result = {
        status: data.status as "safe" | "phishing",
        confidence: Math.round(data.confidence),
        url: data.url,
      };

      setResult(res);
      if (res.status === "phishing") setShowWarning(true);
    } catch (error) {
      const message = error instanceof Error ? error.message : "Failed to analyze URL";
      toast({
        title: "Analysis Failed",
        description: message,
        variant: "destructive",
      });
    } finally {
      setLoading(false);
    }
  }, [url, toast]);

  // ---- Real API call for screenshot analysis ----
  const analyzeScreenshot = useCallback(async () => {
    if (!imageFile) return;

    setLoading(true);
    setResult(null);
    setShowWarning(false);

    try {
      const formData = new FormData();
      formData.append("screenshot", imageFile);

      const response = await fetch("/api/predict-screenshot", {
        method: "POST",
        body: formData,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.error || "Screenshot analysis failed");
      }

      const res: Result = {
        status: data.status as "safe" | "phishing",
        confidence: Math.round(data.confidence),
        url: data.url,
      };

      setResult(res);
      if (res.status === "phishing") setShowWarning(true);
    } catch (error) {
      const message = error instanceof Error ? error.message : "Failed to analyze screenshot";
      toast({
        title: "Analysis Failed",
        description: message,
        variant: "destructive",
      });
    } finally {
      setLoading(false);
    }
  }, [imageFile, toast]);

  const handleFileUpload = (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (file && file.type.match(/image\/(png|jpe?g)/)) {
      setImageFile(file);
      const reader = new FileReader();
      reader.onload = (ev) => setImage(ev.target?.result as string);
      reader.readAsDataURL(file);
      setResult(null);
      setShowWarning(false);
    }
  };

  const resetAll = () => {
    setResult(null);
    setShowWarning(false);
    setUrl("");
    setImage(null);
    setImageFile(null);
  };

  return (
    <div className="min-h-screen pt-24 pb-16">
      <div className="container mx-auto px-4 max-w-2xl">
        <div className="text-center mb-10">
          <h1 className="text-3xl md:text-4xl font-bold mb-3">
            Phishing <span className="gradient-text">Detection</span>
          </h1>
          <p className="text-muted-foreground">
            Analyze suspicious URLs or screenshots to detect phishing threats.
          </p>
        </div>

        {/* Tabs */}
        <div className="flex rounded-xl bg-muted p-1 mb-8">
          {(["url", "screenshot"] as const).map((t) => (
            <button
              key={t}
              onClick={() => { setTab(t); resetAll(); }}
              className={cn(
                "flex-1 flex items-center justify-center gap-2 rounded-lg py-2.5 text-sm font-medium transition-all",
                tab === t
                  ? "bg-background shadow-sm text-foreground"
                  : "text-muted-foreground hover:text-foreground"
              )}
            >
              {t === "url" ? <Search className="h-4 w-4" /> : <Upload className="h-4 w-4" />}
              {t === "url" ? "URL Analysis" : "Screenshot Upload"}
            </button>
          ))}
        </div>

        {/* Content */}
        <div className="glass-card p-6 md:p-8">
          {tab === "url" ? (
            <div className="space-y-4">
              <label className="text-sm font-medium">Suspicious URL</label>
              <div className="flex gap-3">
                <Input
                  placeholder="https://suspicious-website.com"
                  value={url}
                  onChange={(e) => setUrl(e.target.value)}
                  onKeyDown={(e) => {
                    if (e.key === "Enter" && url.trim()) analyzeUrl();
                  }}
                  className="font-mono text-sm"
                />
                {loading ? (
                  <Button disabled className="shrink-0">
                    <Loader2 className="h-4 w-4 animate-spin" />
                  </Button>
                ) : (
                  <FlowButton
                    text="Analyze"
                    onClick={analyzeUrl}
                    className={!url.trim() ? "opacity-50 pointer-events-none" : ""}
                  />
                )}
              </div>
            </div>
          ) : (
            <div className="space-y-4">
              <label className="text-sm font-medium">Upload Screenshot</label>
              <input
                ref={fileRef}
                type="file"
                accept="image/png,image/jpeg,image/jpg"
                onChange={handleFileUpload}
                className="hidden"
              />
              {!image ? (
                <button
                  onClick={() => fileRef.current?.click()}
                  className="w-full border-2 border-dashed border-border rounded-xl p-12 flex flex-col items-center gap-3 hover:border-primary/40 transition-colors"
                >
                  <ImageIcon className="h-10 w-10 text-muted-foreground" />
                  <span className="text-sm text-muted-foreground">
                    Click to upload PNG, JPG, or JPEG
                  </span>
                </button>
              ) : (
                <div className="relative rounded-xl overflow-hidden border border-border">
                  <img src={image} alt="Uploaded" className="w-full max-h-64 object-contain bg-muted/50" />
                  <button
                    onClick={() => { setImage(null); setImageFile(null); setResult(null); setShowWarning(false); }}
                    className="absolute top-2 right-2 h-7 w-7 rounded-full bg-background/80 backdrop-blur flex items-center justify-center hover:bg-background"
                  >
                    <X className="h-4 w-4" />
                  </button>
                </div>
              )}
              {image && (
                loading ? (
                  <Button disabled className="w-full">
                    <Loader2 className="h-4 w-4 animate-spin mr-2" />
                    Analyzing...
                  </Button>
                ) : (
                  <div className="flex justify-center">
                    <FlowButton text="Analyze Screenshot" onClick={analyzeScreenshot} />
                  </div>
                )
              )}
            </div>
          )}

          {/* Loading */}
          {loading && (
            <div className="mt-6 flex flex-col items-center gap-3 py-6">
              <Loader2 className="h-8 w-8 animate-spin text-primary" />
              <p className="text-sm text-muted-foreground">Analyzing with URLBERT model...</p>
            </div>
          )}

          {/* Result */}
          {result && !loading && (
            <div className="mt-6 space-y-4">
              <div
                className={cn(
                  "rounded-xl p-6 border",
                  result.status === "safe"
                    ? "border-safe/30 bg-safe/5"
                    : "border-danger/30 bg-danger/5"
                )}
              >
                <div className="flex items-center gap-3 mb-2">
                  {result.status === "safe" ? (
                    <CheckCircle className="h-6 w-6 text-safe" />
                  ) : (
                    <AlertTriangle className="h-6 w-6 text-danger" />
                  )}
                  <h3 className="text-lg font-semibold">
                    {result.status === "safe" ? "Website is Safe" : "Phishing Detected"}
                  </h3>
                  <Badge
                    className={cn(
                      "ml-auto",
                      result.status === "safe"
                        ? "bg-safe/20 text-safe border-safe/30 hover:bg-safe/20"
                        : "bg-danger/20 text-danger border-danger/30 hover:bg-danger/20"
                    )}
                  >
                    {result.confidence}% Confidence
                  </Badge>
                </div>
                <p className="text-sm text-muted-foreground">
                  {result.status === "safe"
                    ? "Our URLBERT AI model indicates this website appears to be legitimate."
                    : "Our URLBERT AI model has detected potential phishing indicators."}
                </p>
              </div>
            </div>
          )}
        </div>

        {/* Warning Modal */}
        {showWarning && (
          <div className="fixed inset-0 z-50 flex items-center justify-center bg-background/80 backdrop-blur-sm p-4">
            <div className="glass-card max-w-md w-full p-8 text-center space-y-5 border-danger/30">
              <div className="mx-auto h-14 w-14 rounded-full bg-danger/10 flex items-center justify-center">
                <AlertTriangle className="h-7 w-7 text-danger" />
              </div>
              <h2 className="text-xl font-bold">Security Warning</h2>
              <p className="text-sm text-muted-foreground leading-relaxed">
                This website appears to be unsafe and may attempt to steal your personal information.
              </p>
              <div className="flex gap-3 justify-center">
                <Button variant="outline" onClick={() => { setShowWarning(false); resetAll(); }}>
                  <ArrowLeft className="h-4 w-4 mr-2" />
                  Go Back
                </Button>
                <Button
                  variant="destructive"
                  onClick={() => setShowWarning(false)}
                >
                  Continue Anyway
                </Button>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
