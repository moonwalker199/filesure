import { useEffect, useMemo, useRef, useState } from "react";
import { ALL_INDIAN_STATES } from "../constants/indianStates";

export default function FilterPanel({
  filters,
  sortBy,
  filterOptions,
  activeFilterCount,
  onFilterChange,
  onSortChange,
  onClearFilters,
}) {
  const [mobileOpen, setMobileOpen] = useState(false);
  const [stateDropdownOpen, setStateDropdownOpen] = useState(false);
  const [stateSearch, setStateSearch] = useState("");
  const dropdownRef = useRef(null);

  const minDate = filterOptions.incorporated_range?.min || "";
  const maxDate = filterOptions.incorporated_range?.max || "";

  // Merge all Indian states/UTs with any additional states from the DB.
  const allStates = useMemo(() => {
    const set = new Set([...ALL_INDIAN_STATES, ...(filterOptions.states || [])]);
    return Array.from(set).sort((a, b) => a.localeCompare(b));
  }, [filterOptions.states]);

  const visibleStates = useMemo(() => {
    const term = stateSearch.trim().toLowerCase();
    if (!term) return allStates;
    return allStates.filter((st) => st.toLowerCase().includes(term));
  }, [allStates, stateSearch]);

  const inactiveSubStatuses = useMemo(() => {
    const fromDb = (filterOptions.statuses || []).filter(
      (s) => s.toLowerCase() !== "active"
    );
    return fromDb.length > 0
      ? fromDb
      : ["Strike Off", "Amalgamated", "Under Liquidation"];
  }, [filterOptions.statuses]);

  const getSubStatusTone = (sub) => {
    const s = sub.trim().toLowerCase();
    if (s === "strike off" || s === "under liquidation") return "tone-red";
    if (s === "amalgamated") return "tone-orange";
    return "";
  };

  useEffect(() => {
    const handleClickOutside = (event) => {
      if (dropdownRef.current && !dropdownRef.current.contains(event.target)) {
        setStateDropdownOpen(false);
      }
    };
    document.addEventListener("mousedown", handleClickOutside);
    return () => document.removeEventListener("mousedown", handleClickOutside);
  }, []);

  const toggleState = (st) => {
    const exists = filters.state.includes(st);
    const next = exists
      ? filters.state.filter((item) => item !== st)
      : [...filters.state, st];
    onFilterChange("state", next);
  };

  const toggleTopStatus = (val) => {
    const exists = filters.status.includes(val);
    const next = exists
      ? filters.status.filter((item) => item !== val)
      : [...filters.status, val];
    onFilterChange("status", next);
  };

  const toggleInactiveSubStatus = (sub) => {
    const exists = filters.inactive_statuses.includes(sub);
    const next = exists
      ? filters.inactive_statuses.filter((item) => item !== sub)
      : [...filters.inactive_statuses, sub];
    onFilterChange("inactive_statuses", next);
  };

  const isInactiveSelected = filters.status.includes("inactive");

  const stateButtonLabel =
    filters.state.length === 0
      ? "All states (36)"
      : filters.state.length === 1
      ? filters.state[0]
      : `${filters.state.length} states selected`;

  return (
    <section className="filter-section" aria-label="Filters">
      <div className="filter-mobile-bar">
        <button
          type="button"
          className="filter-toggle-btn"
          onClick={() => setMobileOpen((prev) => !prev)}
          aria-expanded={mobileOpen}
        >
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round">
            <polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3" />
          </svg>
          <span>Filters</span>
          {activeFilterCount > 0 && (
            <span className="filter-badge">{activeFilterCount}</span>
          )}
        </button>

        {activeFilterCount > 0 && (
          <button
            type="button"
            className="text-link-btn"
            onClick={onClearFilters}
          >
            Clear all filters
          </button>
        )}
      </div>

      <div className={`filter-panel-body ${mobileOpen ? "is-open" : ""}`}>
        <div className="filter-grid">
          {/* Multi-select States */}
          <div className="filter-field" ref={dropdownRef}>
            <label htmlFor="filter-state-trigger">State / UT</label>
            <div className="multi-select-wrap">
              <button
                id="filter-state-trigger"
                type="button"
                className="multi-select-trigger"
                aria-expanded={stateDropdownOpen}
                onClick={() => setStateDropdownOpen((o) => !o)}
              >
                <span className="multi-select-label">{stateButtonLabel}</span>
                <span className="chevron" aria-hidden="true">▾</span>
              </button>

              {stateDropdownOpen && (
                <div className="multi-select-menu" role="listbox" aria-multiselectable="true">
                  <div className="multi-select-search">
                    <input
                      type="text"
                      placeholder="Filter states..."
                      value={stateSearch}
                      onChange={(e) => setStateSearch(e.target.value)}
                      autoFocus
                    />
                    {filters.state.length > 0 && (
                      <button
                        type="button"
                        className="text-link-btn"
                        onClick={() => onFilterChange("state", [])}
                      >
                        Reset
                      </button>
                    )}
                  </div>
                  <div className="multi-select-list">
                    {visibleStates.length === 0 ? (
                      <div className="multi-select-empty">No matching states</div>
                    ) : (
                      <div className="state-pill-grid">
                        {visibleStates.map((st) => {
                          const selected = filters.state.includes(st);
                          return (
                            <button
                              key={st}
                              type="button"
                              className={`state-pill-btn ${selected ? "is-checked" : ""}`}
                              aria-pressed={selected}
                              onClick={() => toggleState(st)}
                            >
                              {st}
                            </button>
                          );
                        })}
                      </div>
                    )}
                  </div>
                </div>
              )}
            </div>
          </div>

          {/* Incorporation Date Range */}
          <div className="filter-field">
            <label htmlFor="filter-inc-from">Incorporated From</label>
            <input
              id="filter-inc-from"
              type="date"
              value={filters.incorporated_from}
              min={minDate || undefined}
              max={filters.incorporated_to || maxDate || undefined}
              onChange={(e) => onFilterChange("incorporated_from", e.target.value)}
            />
          </div>

          <div className="filter-field">
            <label htmlFor="filter-inc-to">Incorporated To</label>
            <input
              id="filter-inc-to"
              type="date"
              value={filters.incorporated_to}
              min={filters.incorporated_from || minDate || undefined}
              max={maxDate || undefined}
              onChange={(e) => onFilterChange("incorporated_to", e.target.value)}
            />
          </div>

          {/* Paid-up Capital Range */}
          <div className="filter-field">
            <label htmlFor="filter-cap-min">Min Capital (₹)</label>
            <input
              id="filter-cap-min"
              type="number"
              min="0"
              step="100000"
              placeholder="e.g. 1000000"
              value={filters.min_paid_up_capital}
              onChange={(e) => onFilterChange("min_paid_up_capital", e.target.value)}
            />
          </div>

          <div className="filter-field">
            <label htmlFor="filter-cap-max">Max Capital (₹)</label>
            <input
              id="filter-cap-max"
              type="number"
              min="0"
              step="100000"
              placeholder="e.g. 50000000"
              value={filters.max_paid_up_capital}
              onChange={(e) => onFilterChange("max_paid_up_capital", e.target.value)}
            />
          </div>
        </div>

        {/* Status Filter: Only Active & Inactive, with Inactive subfields shown conditionally */}
        <div className="status-filter-row">
          <div className="status-group">
            <span className="status-group-label">Company Status:</span>
            <label className={`status-check-pill tone-green ${filters.status.includes("Active") ? "is-checked" : ""}`}>
              <input
                type="checkbox"
                checked={filters.status.includes("Active")}
                onChange={() => toggleTopStatus("Active")}
              />
              <span>Active</span>
            </label>

            <label className={`status-check-pill ${isInactiveSelected ? "is-checked" : ""}`}>
              <input
                type="checkbox"
                checked={isInactiveSelected}
                onChange={() => toggleTopStatus("inactive")}
              />
              <span>Inactive</span>
            </label>
          </div>

          {isInactiveSelected && (
            <div className="inactive-subfields" role="group" aria-label="Inactive sub-statuses">
              <span className="subfield-label">Inactive type (optional):</span>
              {inactiveSubStatuses.map((sub) => (
                <label
                  key={sub}
                  className={`status-check-pill ${getSubStatusTone(sub)} ${
                    filters.inactive_statuses.includes(sub) ? "is-checked" : ""
                  }`}
                >
                  <input
                    type="checkbox"
                    checked={filters.inactive_statuses.includes(sub)}
                    onChange={() => toggleInactiveSubStatus(sub)}
                  />
                  <span>{sub}</span>
                </label>
              ))}
            </div>
          )}

          <div className="old-name-jump">
            <button
              type="button"
              className={`status-check-pill ${filters.has_old_name ? "is-checked" : ""}`}
              aria-pressed={filters.has_old_name}
              onClick={() => onFilterChange("has_old_name", !filters.has_old_name)}
            >
              <span>Only companies with old names</span>
            </button>
          </div>

          <div className="sort-control">
            <label htmlFor="sort-by-select">Sort by:</label>
            <select
              id="sort-by-select"
              value={sortBy}
              onChange={(e) => onSortChange(e.target.value)}
            >
              <option value="relevance">Relevance</option>
              <option value="name_asc">Name: A to Z</option>
              <option value="name_desc">Name: Z to A</option>
              <option value="old_name_first">Old names first</option>
              <option value="capital_desc">Paid-up capital: High to Low</option>
              <option value="capital_asc">Paid-up capital: Low to High</option>
              <option value="incorporated_desc">Incorporated: Newest first</option>
              <option value="incorporated_asc">Incorporated: Oldest first</option>
              <option value="status">Status</option>
            </select>
          </div>
        </div>
      </div>

      {activeFilterCount > 0 && (
        <div className="active-filters-bar">
          {filters.state.map((st) => (
            <FilterChip
              key={`state-${st}`}
              label={`State: ${st}`}
              onRemove={() => toggleState(st)}
            />
          ))}
          {filters.status.includes("Active") && (
            <FilterChip
              label="Status: Active"
              onRemove={() => toggleTopStatus("Active")}
            />
          )}
          {isInactiveSelected && filters.inactive_statuses.length === 0 && (
            <FilterChip
              label="Status: Inactive (All)"
              onRemove={() => toggleTopStatus("inactive")}
            />
          )}
          {isInactiveSelected &&
            filters.inactive_statuses.map((sub) => (
              <FilterChip
                key={`sub-${sub}`}
                label={`Status: ${sub}`}
                onRemove={() => toggleInactiveSubStatus(sub)}
              />
            ))}
          {filters.incorporated_from && (
            <FilterChip
              label={`From: ${filters.incorporated_from}`}
              onRemove={() => onFilterChange("incorporated_from", "")}
            />
          )}
          {filters.incorporated_to && (
            <FilterChip
              label={`To: ${filters.incorporated_to}`}
              onRemove={() => onFilterChange("incorporated_to", "")}
            />
          )}
          {filters.min_paid_up_capital !== "" && (
            <FilterChip
              label={`Min ₹${Number(filters.min_paid_up_capital).toLocaleString("en-IN")}`}
              onRemove={() => onFilterChange("min_paid_up_capital", "")}
            />
          )}
          {filters.max_paid_up_capital !== "" && (
            <FilterChip
              label={`Max ₹${Number(filters.max_paid_up_capital).toLocaleString("en-IN")}`}
              onRemove={() => onFilterChange("max_paid_up_capital", "")}
            />
          )}
          {filters.has_old_name && (
            <FilterChip
              label="Only with old names"
              onRemove={() => onFilterChange("has_old_name", false)}
            />
          )}
          <button
            type="button"
            className="text-link-btn desktop-only"
            onClick={onClearFilters}
          >
            Clear all
          </button>
        </div>
      )}
    </section>
  );
}

function FilterChip({ label, onRemove }) {
  return (
    <span className="active-chip">
      <span>{label}</span>
      <button type="button" onClick={onRemove} aria-label={`Remove ${label}`}>
        ×
      </button>
    </span>
  );
}
