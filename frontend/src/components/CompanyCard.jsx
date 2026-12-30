import { useState } from "react";

function formatDate(dateStr) {
  if (!dateStr) return "-";
  const parsed = new Date(`${dateStr}T00:00:00`);
  if (Number.isNaN(parsed.getTime())) return dateStr;
  return parsed.toLocaleDateString("en-IN", {
    day: "2-digit",
    month: "short",
    year: "numeric",
  });
}

function formatCapital(raw) {
  if (raw === null || raw === undefined || raw === "") return "-";
  const numeric = Number(String(raw).replace(/[,₹\s]/g, ""));
  if (Number.isNaN(numeric)) return raw;

  const formattedInr = `₹${numeric.toLocaleString("en-IN")}`;
  if (numeric >= 1e7) {
    return `${formattedInr} (${(numeric / 1e7).toFixed(2)} Cr)`;
  }
  if (numeric >= 1e5) {
    return `${formattedInr} (${(numeric / 1e5).toFixed(2)} L)`;
  }
  return formattedInr;
}

function getStatusVariant(status) {
  const s = (status || "").trim().toLowerCase();
  if (s === "active") return "status-active";
  if (s === "strike off" || s === "under liquidation") return "status-strike";
  if (s === "amalgamated") return "status-amalgamated";
  return "status-other";
}

function formatMatchBadge(company) {
  if (!company.matched_on || company.matched_on === "filter") return null;

  const fieldMap = {
    name: "Name",
    old_name: "Old Name",
    company_number: "CIN / Number",
  };
  const fieldLabel = fieldMap[company.matched_on] || company.matched_on;
  const isFuzzy = (company.match_type || "").includes("fuzzy");
  const isExact = (company.match_type || "").includes("exact");

  if (isExact) return `Exact match · ${fieldLabel}`;
  if (isFuzzy) return `Close match (${Math.round(company.match_score)}%) · ${fieldLabel}`;
  return `Partial match · ${fieldLabel}`;
}

export default function CompanyCard({ company, isSuggestion = false, onSelectSuggestion }) {
  const [copied, setCopied] = useState(false);

  const matchBadge = formatMatchBadge(company);
  const matchedOldName = company.matched_on === "old_name";

  const handleCopy = async () => {
    try {
      await navigator.clipboard.writeText(company.company_number);
      setCopied(true);
      setTimeout(() => setCopied(false), 1500);
    } catch {
      // Clipboard API may be unavailable in non-HTTPS contexts.
    }
  };

  return (
    <article className={`company-card ${isSuggestion ? "is-suggestion" : ""}`}>
      <div className="card-header">
        <div className="card-title-group">
          <h2 className="company-name">
            {isSuggestion && onSelectSuggestion ? (
              <button
                type="button"
                className="suggestion-title-btn"
                onClick={() => onSelectSuggestion(company.name)}
              >
                {company.name}
              </button>
            ) : (
              company.name
            )}
          </h2>

          {company.old_name && (
            <p className={`company-old-name ${matchedOldName ? "is-highlighted" : ""}`}>
              <span>Formerly:</span> {company.old_name}
            </p>
          )}
        </div>

        <span className={`status-badge ${getStatusVariant(company.status)}`}>
          {company.status}
        </span>
      </div>

      <div className="card-cin-row">
        <span className="cin-label">CIN</span>
        <code className="cin-value">{company.company_number}</code>
        <button
          type="button"
          className="copy-cin-btn"
          onClick={handleCopy}
          aria-label={`Copy ${company.company_number}`}
        >
          {copied ? "Copied" : "Copy"}
        </button>

        {matchBadge && (
          <span className={`match-pill ${matchedOldName ? "is-old-name" : ""}`}>
            {matchBadge}
          </span>
        )}
      </div>

      <dl className="card-meta-grid">
        <div className="meta-item">
          <dt>State / RoC</dt>
          <dd>{company.state || "-"}</dd>
        </div>
        <div className="meta-item">
          <dt>Incorporated</dt>
          <dd>{formatDate(company.incorporated)}</dd>
        </div>
        <div className="meta-item">
          <dt>Paid-up Capital</dt>
          <dd>{formatCapital(company.paid_up_capital_inr)}</dd>
        </div>
      </dl>
    </article>
  );
}
