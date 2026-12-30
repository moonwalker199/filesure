import { MAX_QUERY_LENGTH } from "../hooks/useCompanySearch";

const QUICK_EXAMPLES = [
  { label: "Bluepeak", hint: "Similar names" },
  { label: "mnthan", hint: "Typo tolerant" },
  { label: "Everline Foods", hint: "Old name" },
  { label: "U63241UP2023PTC100000", hint: "CIN / Number" },
];

export default function SearchBar({
  query,
  onChange,
  onClear,
  loading,
  isTooLong,
}) {
  return (
    <section className="search-section" aria-label="Company search">
      <div className={`search-input-wrap ${isTooLong ? "is-invalid" : ""}`}>
        <span className="search-icon" aria-hidden="true">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <circle cx="11" cy="11" r="8" />
            <path d="m21 21-4.3-4.3" />
          </svg>
        </span>

        <input
          type="search"
          className="search-input"
          value={query}
          onChange={(e) => onChange(e.target.value)}
          placeholder="Search by company name, old name, or CIN (e.g. Bluepeak, Everline, U63241...)"
          aria-label="Search companies by name, old name, or company number"
          autoComplete="off"
          spellCheck="false"
        />

        {loading && (
          <span className="search-spinner" aria-label="Searching" />
        )}

        {query && (
          <button
            type="button"
            className="clear-btn"
            onClick={onClear}
            aria-label="Clear search"
            title="Clear search"
          >
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.2" strokeLinecap="round" strokeLinejoin="round">
              <path d="M18 6 6 18" />
              <path d="m6 6 12 12" />
            </svg>
          </button>
        )}
      </div>

      <div className="search-meta-row">
        <div className="example-chips" aria-label="Try an example search">
          <span className="example-label">Try:</span>
          {QUICK_EXAMPLES.map((item) => (
            <button
              key={item.label}
              type="button"
              className="example-chip"
              onClick={() => onChange(item.label)}
              title={item.hint}
            >
              {item.label}
            </button>
          ))}
        </div>

        {query.length > 140 && (
          <div className={`char-counter ${isTooLong ? "is-over" : ""}`}>
            {query.length}/{MAX_QUERY_LENGTH}
            {isTooLong && (
              <button
                type="button"
                className="trim-btn"
                onClick={() => onChange(query.slice(0, MAX_QUERY_LENGTH))}
              >
                Trim to {MAX_QUERY_LENGTH}
              </button>
            )}
          </div>
        )}
      </div>
    </section>
  );
}
