import CompanyCard from "./CompanyCard";

export default function EmptyState({
  mode,
  query,
  activeFilterCount,
  unfilteredTotal,
  suggestions,
  errorMessage,
  onClearFilters,
  onClearAll,
  onRetry,
  onSelectQuery,
}) {
  if (mode === "error") {
    return (
      <div className="state-box is-error" role="alert">
        <h2>Unable to load companies</h2>
        <p>{errorMessage || "Something went wrong while contacting the server."}</p>
        <div className="state-actions">
          <button type="button" className="btn-primary" onClick={onRetry}>
            Try again
          </button>
        </div>
      </div>
    );
  }

  if (mode === "initial") {
    return (
      <div className="state-box is-initial">
        <h2>Start searching</h2>
        <p>
          Enter a company name, previous name, or CIN above, or apply filters to browse.
        </p>
        <div className="initial-hints">
          <button type="button" className="hint-card" onClick={() => onSelectQuery("Bluepeak")}>
            <strong>Similar names</strong>
            <span>Try “Bluepeak” to compare entities</span>
          </button>
          <button type="button" className="hint-card" onClick={() => onSelectQuery("mnthan")}>
            <strong>Typo tolerance</strong>
            <span>Try “mnthan” to find “Manthan”</span>
          </button>
          <button type="button" className="hint-card" onClick={() => onSelectQuery("Everline Foods")}>
            <strong>Old names</strong>
            <span>Try “Everline Foods” (renamed)</span>
          </button>
        </div>
      </div>
    );
  }

  if (mode === "empty_query_with_filters") {
    return (
      <div className="state-box is-initial">
        <h2>Enter a search term</h2>
        <p>
          Your search bar is empty. Type a company name, previous name, or CIN above to search within your selected filters.
        </p>
        <div className="state-actions" style={{ justifyContent: "center" }}>
          <button
            type="button"
            className="btn-primary"
            onClick={() => onSelectQuery("Bluepeak")}
          >
            Try “Bluepeak”
          </button>
          {activeFilterCount > 0 && (
            <button type="button" className="btn-secondary" onClick={onClearFilters}>
              Clear filters
            </button>
          )}
        </div>
      </div>
    );
  }

  // No matches state
  const isEmptyQuery = !query;
  const hasOnlySymbols = Boolean(query) && !/[a-z0-9]/i.test(query);
  const isTooShortForFuzzy = Boolean(query) && !hasOnlySymbols && query.replace(/[^a-z0-9]/gi, "").length < 3;

  return (
    <div className="state-box is-empty">
      <h2>
        {isEmptyQuery
          ? "No companies match the selected filters"
          : "No matching companies found"}
      </h2>
      <p>
        {hasOnlySymbols
          ? `“${query}” doesn't contain any letters or numbers to search.`
          : isEmptyQuery
          ? "Your search bar is empty, and no companies in the 600-company dataset match your current filter combination."
          : `We couldn't find any company matching “${query}”${
              activeFilterCount > 0 ? " with the current filters." : "."
            }`}
      </p>

      {!isEmptyQuery && activeFilterCount > 0 && unfilteredTotal > 0 && (
        <div className="recovery-callout">
          <span>
            <strong>{unfilteredTotal}</strong>{" "}
            {unfilteredTotal === 1 ? "company matches" : "companies match"} “{query}”
            across all states and statuses.
          </span>
          <button type="button" className="btn-primary" onClick={onClearFilters}>
            Clear filters to view {unfilteredTotal}
          </button>
        </div>
      )}

      <div className="what-to-try">
        <h3>What to try next</h3>
        <ul>
          {hasOnlySymbols && (
            <li>
              Enter letters or digits, such as a company name, previous name, or CIN.
            </li>
          )}
          {isTooShortForFuzzy && (
            <li>
              Your query is under 3 characters, so typo-tolerant matching is off. Try typing at least 3 characters.
            </li>
          )}
        {!isEmptyQuery && activeFilterCount > 0 && unfilteredTotal > 0 && (
            <li>
              Remove or widen your filters (for example, select more states, include both Active and Inactive, or widen the date/capital range).
            </li>
          )}
          {isEmptyQuery ? (
            <li>
              Type a company name, old name, or CIN in the search bar above, or clear filters to start fresh.
            </li>
          ) : (
            <>
              <li>
                Search using a shorter keyword (e.g. just the first word of the name)
                or the 21-character CIN / company number.
              </li>
              <li>
                Try the company’s previous registered name if it was recently renamed.
              </li>
            </>
          )}
        </ul>

        <div className="state-actions">
        {!isEmptyQuery && activeFilterCount > 0 && unfilteredTotal > 0 && (
            <button type="button" className="btn-primary" onClick={onClearFilters}>
              Clear filters
            </button>
          )}
          <button type="button" className="btn-secondary" onClick={onClearAll}>
            Reset search
          </button>
          {isEmptyQuery && (
            <button
              type="button"
              className="btn-secondary"
              onClick={() => {
                onClearFilters();
                onSelectQuery("Bluepeak");
              }}
            >
              Try “Bluepeak”
            </button>
          )}
        </div>
      </div>

      {suggestions && suggestions.length > 0 && (
        <div className="suggestions-block">
          <h3>Closest alternatives (not an exact match)</h3>
          <div className="results-list">
            {suggestions.map((company) => (
              <CompanyCard
                key={company.id}
                company={company}
                isSuggestion
                onSelectSuggestion={onSelectQuery}
              />
            ))}
          </div>
        </div>
      )}
    </div>
  );
}
