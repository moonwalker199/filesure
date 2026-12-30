import filesureLogo from "./assets/filesure-logo.png";
import CompanyCard from "./components/CompanyCard";
import EmptyState from "./components/EmptyState";
import FilterPanel from "./components/FilterPanel";
import Pagination from "./components/Pagination";
import SearchBar from "./components/SearchBar";
import { useCompanySearch } from "./hooks/useCompanySearch";

export default function App() {
  const {
    query,
    debouncedQuery,
    filters,
    sortBy,
    filterOptions,
    activeFilterCount,
    hasSearchIntent,
    isQueryTooLong,
    validationError,
    page,
    pageSize,
    data,
    loading,
    error,
    setPage,
    updateQuery,
    updateFilter,
    updateSortBy,
    clearFilters,
    clearAll,
    retry,
  } = useCompanySearch();

  const handlePageChange = (nextPage) => {
    setPage(nextPage);
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="app-shell">
      <header className="top-bar">
        <div className="container top-bar-inner">
          <a href="/" className="brand" aria-label="FileSure Home">
            <img src={filesureLogo} alt="FileSure" className="brand-logo" />
          </a>
        </div>
      </header>

      <main className="container main-content">
        <div className="hero-copy">
          <h1>Company Search</h1>
          <p>
            Find any registered company by name, old name, or CIN, even with spelling mistakes.
          </p>
        </div>

        <SearchBar
          query={query}
          onChange={updateQuery}
          onClear={() => updateQuery("")}
          loading={loading}
          isTooLong={isQueryTooLong}
        />

        {validationError && (
          <div className="validation-banner" role="alert">
            <span>{validationError}</span>
          </div>
        )}

        <FilterPanel
          filters={filters}
          sortBy={sortBy}
          filterOptions={filterOptions}
          activeFilterCount={activeFilterCount}
          onFilterChange={updateFilter}
          onSortChange={updateSortBy}
          onClearFilters={clearFilters}
        />

        <section className="results-section" aria-live="polite">
          {!hasSearchIntent && !validationError && activeFilterCount === 0 && (
            <EmptyState
              mode="initial"
              onSelectQuery={updateQuery}
            />
          )}

          {!hasSearchIntent && !validationError && activeFilterCount > 0 && (
            <EmptyState
              mode="empty_query_with_filters"
              activeFilterCount={activeFilterCount}
              onClearFilters={clearFilters}
              onSelectQuery={updateQuery}
            />
          )}

          {hasSearchIntent && !validationError && error && (
            <EmptyState
              mode="error"
              errorMessage={error}
              onRetry={retry}
            />
          )}

          {hasSearchIntent && !validationError && !error && !loading && data.total === 0 && (
            <EmptyState
              mode="empty"
              query={debouncedQuery.trim()}
              activeFilterCount={activeFilterCount}
              unfilteredTotal={data.unfiltered_total}
              suggestions={data.suggestions}
              onClearFilters={clearFilters}
              onClearAll={clearAll}
              onSelectQuery={updateQuery}
            />
          )}

          {hasSearchIntent && !validationError && !error && data.total > 0 && (
            <>
              <div className="results-toolbar">
                <p className="results-count">
                  <strong>{data.total}</strong>{" "}
                  {data.total === 1 ? "company" : "companies"}
                  {debouncedQuery.trim() ? ` for “${debouncedQuery.trim()}”` : ""}
                </p>
                {data.total_pages > 1 && (
                  <span className="page-indicator">
                    Page {data.page} of {data.total_pages}
                  </span>
                )}
              </div>

              <div className={`results-list ${loading ? "is-loading" : ""}`}>
                {data.results.map((company) => (
                  <CompanyCard key={company.id} company={company} />
                ))}
              </div>

              <Pagination
                page={data.page}
                totalPages={data.total_pages}
                total={data.total}
                pageSize={pageSize}
                onPageChange={handlePageChange}
              />
            </>
          )}
        </section>
      </main>
    </div>
  );
}
