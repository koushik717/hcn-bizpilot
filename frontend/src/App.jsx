import { useState } from "react";
import IntakeForm from "./components/IntakeForm";
import SuccessScreen from "./components/SuccessScreen";

export default function App() {
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);
  const [ownerName, setOwnerName] = useState("");

  const handleSubmit = async (formData) => {
    setLoading(true);
    setOwnerName(formData.owner_name);
    try {
      const apiUrl = import.meta.env.VITE_API_URL || "http://localhost:8000";
      const res = await fetch(`${apiUrl}/analyze`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(formData),
      });
      if (!res.ok) throw new Error("API error");
      setSubmitted(true);
    } catch (err) {
      alert("Something went wrong. Please try again.");
    } finally {
      setLoading(false);
    }
  };

  if (submitted) return <SuccessScreen ownerName={ownerName} />;

  return (
    <div style={{
      minHeight: "100vh",
      background: "linear-gradient(135deg, #1a1a2e 0%, #16213e 40%, #0f3460 100%)",
      display: "flex",
      alignItems: "center",
      justifyContent: "center",
      padding: "20px",
      fontFamily: "'Georgia', serif"
    }}>
      {/* Animated background particles */}
      <div style={{
        position: "fixed",
        inset: 0,
        overflow: "hidden",
        pointerEvents: "none",
        zIndex: 0
      }}>
        {[...Array(6)].map((_, i) => (
          <div key={i} style={{
            position: "absolute",
            borderRadius: "50%",
            background: "rgba(255,255,255,0.03)",
            width: `${120 + i * 80}px`,
            height: `${120 + i * 80}px`,
            top: `${10 + i * 15}%`,
            left: `${-5 + i * 18}%`,
            animation: `float ${6 + i}s ease-in-out infinite alternate`,
          }} />
        ))}
      </div>

      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Playfair+Display:wght@700&display=swap');
        @keyframes float {
          0% { transform: translateY(0px) scale(1); }
          100% { transform: translateY(-30px) scale(1.05); }
        }
        @keyframes fadeInUp {
          from { opacity: 0; transform: translateY(30px); }
          to { opacity: 1; transform: translateY(0); }
        }
        @keyframes shimmer {
          0% { background-position: -200% center; }
          100% { background-position: 200% center; }
        }
        .card-main {
          animation: fadeInUp 0.6s ease-out;
          position: relative;
          z-index: 1;
        }
      `}</style>

      <div className="card-main" style={{
        background: "rgba(255,255,255,0.97)",
        borderRadius: "20px",
        padding: "48px 44px",
        maxWidth: "640px",
        width: "100%",
        boxShadow: "0 30px 80px rgba(0,0,0,0.4), 0 0 0 1px rgba(255,255,255,0.1)",
        backdropFilter: "blur(20px)"
      }}>
        {/* Header */}
        <div style={{ textAlign: "center", marginBottom: "36px" }}>
          <div style={{
            display: "inline-flex",
            alignItems: "center",
            gap: "10px",
            background: "linear-gradient(135deg, #1a1a2e, #0f3460)",
            color: "white",
            padding: "8px 20px",
            borderRadius: "30px",
            fontSize: "12px",
            fontFamily: "'Inter', sans-serif",
            fontWeight: "600",
            letterSpacing: "0.05em",
            marginBottom: "20px"
          }}>
            <span style={{ fontSize: "14px" }}>⚡</span>
            POWERED BY HEARTLAND COMMUNITY NETWORK
          </div>
          <h1 style={{
            color: "#1a1a2e",
            fontSize: "32px",
            margin: "0 0 10px 0",
            fontFamily: "'Playfair Display', Georgia, serif",
            fontWeight: "700",
            lineHeight: "1.2"
          }}>
            HCN BizPilot
          </h1>
          <p style={{
            color: "#4a5568",
            margin: "0 0 6px 0",
            fontSize: "15px",
            fontFamily: "'Inter', sans-serif",
            lineHeight: "1.5"
          }}>
            Get a free AI-powered Business Intelligence Report in under 2 minutes
          </p>
          <p style={{
            color: "#9ca3af",
            margin: 0,
            fontSize: "12px",
            fontFamily: "'Inter', sans-serif"
          }}>
            Competitive analysis · Digital audit · 90-day strategy · HCN service match
          </p>
        </div>

        <IntakeForm onSubmit={handleSubmit} loading={loading} />
      </div>
    </div>
  );
}
