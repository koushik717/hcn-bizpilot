import { useState } from "react";

const fieldStyle = {
  marginBottom: "20px",
};

const labelStyle = {
  display: "block",
  marginBottom: "6px",
  fontWeight: "600",
  color: "#1a1a2e",
  fontSize: "13px",
  fontFamily: "'Inter', sans-serif",
  letterSpacing: "0.01em"
};

const inputBaseStyle = {
  width: "100%",
  padding: "11px 14px",
  border: "1.5px solid #e2e8f0",
  borderRadius: "10px",
  fontSize: "14px",
  boxSizing: "border-box",
  fontFamily: "'Inter', sans-serif",
  outline: "none",
  transition: "border-color 0.2s, box-shadow 0.2s",
  background: "#fafafa",
  color: "#1a1a2e",
};

const sectionDividerStyle = {
  margin: "28px 0 22px",
  borderTop: "1px solid #e8edf2",
  position: "relative",
  textAlign: "center"
};

export default function IntakeForm({ onSubmit, loading }) {
  const [form, setForm] = useState({
    business_name: "",
    business_description: "",
    biggest_challenge: "",
    website_url: "",
    employee_count: "1-5",
    monthly_revenue: "<$10k",
    owner_name: "",
    owner_email: "",
    city: "",
    industry: ""
  });

  const [focused, setFocused] = useState(null);

  const update = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const handleSubmit = (e) => {
    e.preventDefault();
    onSubmit(form);
  };

  const getInputStyle = (name) => ({
    ...inputBaseStyle,
    borderColor: focused === name ? "#0f3460" : "#e2e8f0",
    boxShadow: focused === name ? "0 0 0 3px rgba(15,52,96,0.1)" : "none",
  });

  const SectionLabel = ({ children }) => (
    <div style={sectionDividerStyle}>
      <span style={{
        position: "absolute",
        top: "-10px",
        left: "50%",
        transform: "translateX(-50%)",
        background: "white",
        padding: "0 12px",
        fontSize: "11px",
        color: "#9ca3af",
        fontFamily: "'Inter', sans-serif",
        fontWeight: "600",
        letterSpacing: "0.08em",
        textTransform: "uppercase",
        whiteSpace: "nowrap"
      }}>
        {children}
      </span>
    </div>
  );

  return (
    <form onSubmit={handleSubmit}>
      <style>{`
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
        input::placeholder, textarea::placeholder { color: #bbc1cc; }
        select option { background: white; color: #1a1a2e; }
        .row-2 { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
        @media (max-width: 480px) { .row-2 { grid-template-columns: 1fr; } }
      `}</style>

      {/* Owner Info */}
      <div className="row-2">
        <div style={fieldStyle}>
          <label style={labelStyle}>Your Name *</label>
          <input
            style={getInputStyle("owner_name")}
            name="owner_name" value={form.owner_name}
            onChange={update} required placeholder="Jane Smith"
            onFocus={() => setFocused("owner_name")}
            onBlur={() => setFocused(null)}
          />
        </div>
        <div style={fieldStyle}>
          <label style={labelStyle}>Email Address *</label>
          <input
            style={getInputStyle("owner_email")}
            type="email" name="owner_email" value={form.owner_email}
            onChange={update} required placeholder="jane@yourbiz.com"
            onFocus={() => setFocused("owner_email")}
            onBlur={() => setFocused(null)}
          />
        </div>
      </div>

      <SectionLabel>Business Information</SectionLabel>

      <div className="row-2">
        <div style={fieldStyle}>
          <label style={labelStyle}>Business Name *</label>
          <input
            style={getInputStyle("business_name")}
            name="business_name" value={form.business_name}
            onChange={update} required placeholder="Smith's Hardware"
            onFocus={() => setFocused("business_name")}
            onBlur={() => setFocused(null)}
          />
        </div>
        <div style={fieldStyle}>
          <label style={labelStyle}>Industry *</label>
          <input
            style={getInputStyle("industry")}
            name="industry" value={form.industry}
            onChange={update} required placeholder="e.g. Retail, Restaurant"
            onFocus={() => setFocused("industry")}
            onBlur={() => setFocused(null)}
          />
        </div>
      </div>

      <div className="row-2">
        <div style={fieldStyle}>
          <label style={labelStyle}>City *</label>
          <input
            style={getInputStyle("city")}
            name="city" value={form.city}
            onChange={update} required placeholder="e.g. Bloomington"
            onFocus={() => setFocused("city")}
            onBlur={() => setFocused(null)}
          />
        </div>
        <div style={fieldStyle}>
          <label style={labelStyle}>Website URL (optional)</label>
          <input
            style={getInputStyle("website_url")}
            name="website_url" value={form.website_url}
            onChange={update} placeholder="https://yourbusiness.com"
            onFocus={() => setFocused("website_url")}
            onBlur={() => setFocused(null)}
          />
        </div>
      </div>

      <div style={fieldStyle}>
        <label style={labelStyle}>What does your business do? *</label>
        <textarea
          style={{ ...getInputStyle("business_description"), height: "82px", resize: "vertical" }}
          name="business_description" value={form.business_description}
          onChange={update} required placeholder="Briefly describe your products or services..."
          onFocus={() => setFocused("business_description")}
          onBlur={() => setFocused(null)}
        />
      </div>

      <div style={fieldStyle}>
        <label style={labelStyle}>What is your biggest challenge right now? *</label>
        <textarea
          style={{ ...getInputStyle("biggest_challenge"), height: "82px", resize: "vertical" }}
          name="biggest_challenge" value={form.biggest_challenge}
          onChange={update} required placeholder="e.g. Not enough customers, need better online presence..."
          onFocus={() => setFocused("biggest_challenge")}
          onBlur={() => setFocused(null)}
        />
      </div>

      <SectionLabel>Business Size</SectionLabel>

      <div className="row-2">
        <div style={fieldStyle}>
          <label style={labelStyle}>Number of Employees *</label>
          <select
            style={{ ...getInputStyle("employee_count"), cursor: "pointer" }}
            name="employee_count" value={form.employee_count}
            onChange={update}
            onFocus={() => setFocused("employee_count")}
            onBlur={() => setFocused(null)}
          >
            <option value="1-5">1–5 employees</option>
            <option value="6-20">6–20 employees</option>
            <option value="21-50">21–50 employees</option>
            <option value="50+">50+ employees</option>
          </select>
        </div>
        <div style={fieldStyle}>
          <label style={labelStyle}>Monthly Revenue *</label>
          <select
            style={{ ...getInputStyle("monthly_revenue"), cursor: "pointer" }}
            name="monthly_revenue" value={form.monthly_revenue}
            onChange={update}
            onFocus={() => setFocused("monthly_revenue")}
            onBlur={() => setFocused(null)}
          >
            <option value="<$10k">Less than $10,000</option>
            <option value="$10k-$50k">$10,000 – $50,000</option>
            <option value="$50k-$200k">$50,000 – $200,000</option>
            <option value="$200k+">More than $200,000</option>
          </select>
        </div>
      </div>

      {/* Submit button */}
      <button
        type="submit"
        disabled={loading}
        id="submit-report-btn"
        style={{
          width: "100%",
          padding: "15px",
          background: loading
            ? "#94a3b8"
            : "linear-gradient(135deg, #1a1a2e 0%, #0f3460 100%)",
          color: "white",
          border: "none",
          borderRadius: "12px",
          fontSize: "15px",
          fontFamily: "'Inter', sans-serif",
          cursor: loading ? "not-allowed" : "pointer",
          fontWeight: "700",
          marginTop: "10px",
          letterSpacing: "0.02em",
          boxShadow: loading ? "none" : "0 4px 20px rgba(15,52,96,0.35)",
          transition: "all 0.25s ease",
          display: "flex",
          alignItems: "center",
          justifyContent: "center",
          gap: "10px",
        }}
      >
        {loading ? (
          <>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" style={{ animation: "spin 1s linear infinite" }}>
              <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83"/>
            </svg>
            Generating your report… (~90 seconds)
          </>
        ) : (
          <>
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5">
              <path d="M9 12l2 2 4-4M7.835 4.697a3.42 3.42 0 001.946-.806 3.42 3.42 0 014.438 0 3.42 3.42 0 001.946.806 3.42 3.42 0 013.138 3.138 3.42 3.42 0 00.806 1.946 3.42 3.42 0 010 4.438 3.42 3.42 0 00-.806 1.946 3.42 3.42 0 01-3.138 3.138 3.42 3.42 0 00-1.946.806 3.42 3.42 0 01-4.438 0 3.42 3.42 0 00-1.946-.806 3.42 3.42 0 01-3.138-3.138 3.42 3.42 0 00-.806-1.946 3.42 3.42 0 010-4.438 3.42 3.42 0 00.806-1.946 3.42 3.42 0 013.138-3.138z"/>
            </svg>
            Generate My Free Business Report
          </>
        )}
      </button>

      <style>{`
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        #submit-report-btn:hover:not(:disabled) {
          transform: translateY(-1px);
          box-shadow: 0 8px 28px rgba(15,52,96,0.45) !important;
        }
        #submit-report-btn:active:not(:disabled) {
          transform: translateY(0);
        }
      `}</style>

      {/* Trust badges */}
      <div style={{
        display: "flex",
        justifyContent: "center",
        gap: "20px",
        marginTop: "16px",
        flexWrap: "wrap"
      }}>
        {["🔒 Private & Secure", "📧 Report emailed to you", "✅ No spam, ever"].map((badge) => (
          <span key={badge} style={{
            color: "#9ca3af",
            fontSize: "11px",
            fontFamily: "'Inter', sans-serif"
          }}>{badge}</span>
        ))}
      </div>
    </form>
  );
}
