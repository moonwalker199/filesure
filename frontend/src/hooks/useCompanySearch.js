import { useCallback, useEffect, useMemo, useRef, useState } from "react";
import { fetchFilterOptions, searchCompanies } from "../services/companyApi";

export const MAX_QUERY_LENGTH = 200;

const INITIAL_FILTERS = {
  state: [],
  status: [],
  inactive_statuses: [],
  incorporated_from: "",
  incorporated_to: "",
  min_paid_up_capital: "",
  max_paid_up_capital: "",
  has_old_name: false,
};

export function useCompanySearch() {
  const [query, setQuery] = useState("");
  const [debouncedQuery, setDebouncedQuery] = useState("");
  const [filters, setFilters] = useState(INITIAL_FILTERS);
  const [sortBy, setSortBy] = useState("relevance");
  const [page, setPage] = useState(1);
  const [pageSize] = useState(25);

  const [filterOptions, setFilterOptions] = useState({
    states: [],
    statuses: [],
    incorporated_range: { min: "", max: "" },
    paid_up_capital_range: { min: null, max: null },
  });

  const [data, setData] = useState({
    total: 0,
    page: 1,
    page_size: 25,
    total_pages: 0,
    results: [],
    unfiltered_total: 0,
    suggestions: [],
  });

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [retryToken, setRetryToken] = useState(0);

  const abortRef = useRef(null);

  useEffect(() => {
    const controller = new AbortController();
    fetchFilterOptions(controller.signal)
      .then((opts) => setFilterOptions(opts))
      .catch((err) => {
        if (err.name !== "AbortError") {
          console.error("Failed to fetch filter options:", err);
        }
      });
    return () => controller.abort();
  }, []);

  useEffect(() => {
    const timer = setTimeout(() => {
      setDebouncedQuery(query);
    }, 220);
    return () => clearTimeout(timer);
  }, [query]);

  // Compute effective status list sent to the backend.
  const effectiveStatuses = useMemo(() => {
    const list = [];
    if (filters.status.includes("Active")) {
      list.push("Active");
    }
    if (filters.status.includes("inactive")) {
      if (filters.inactive_statuses.length > 0) {
        list.push(...filters.inactive_statuses);
      } else {
        list.push("inactive");
      }
    }
    return list;
  }, [filters.status, filters.inactive_statuses]);

  const activeFilterCount = useMemo(() => {
    let count = 0;
    count += filters.state.length;
    count += filters.status.includes("Active") ? 1 : 0;
    if (filters.status.includes("inactive")) {
      count += filters.inactive_statuses.length > 0
        ? filters.inactive_statuses.length
        : 1;
    }
    if (filters.incorporated_from) count += 1;
    if (filters.incorporated_to) count += 1;
    if (filters.min_paid_up_capital !== "") count += 1;
    if (filters.max_paid_up_capital !== "") count += 1;
    if (filters.has_old_name) count += 1;
    return count;
  }, [filters]);

  const isQueryTooLong = query.length > MAX_QUERY_LENGTH;
  const hasSearchIntent = debouncedQuery.trim().length > 0;

  const dateRangeError = useMemo(() => {
    if (
      filters.incorporated_from &&
      filters.incorporated_to &&
      filters.incorporated_from > filters.incorporated_to
    ) {
      return "Incorporation 'From' date cannot be after 'To' date.";
    }
    return "";
  }, [filters.incorporated_from, filters.incorporated_to]);

  const capitalRangeError = useMemo(() => {
    if (
      filters.min_paid_up_capital !== "" &&
      filters.max_paid_up_capital !== "" &&
      Number(filters.min_paid_up_capital) > Number(filters.max_paid_up_capital)
    ) {
      return "Minimum capital cannot exceed maximum capital.";
    }
    return "";
  }, [filters.min_paid_up_capital, filters.max_paid_up_capital]);

  const validationError = isQueryTooLong
    ? `Search query is too long (${query.length}/${MAX_QUERY_LENGTH} characters). Please shorten it.`
    : dateRangeError || capitalRangeError;

  useEffect(() => {
    if (abortRef.current) {
      abortRef.current.abort();
    }

    if (validationError) {
      setLoading(false);
      setError("");
      return;
    }

    if (!hasSearchIntent) {
      setLoading(false);
      setError("");
      setData({
        total: 0,
        page: 1,
        page_size: pageSize,
        total_pages: 0,
        results: [],
        unfiltered_total: 0,
        suggestions: [],
      });
      return;
    }

    const controller = new AbortController();
    abortRef.current = controller;

    setLoading(true);
    setError("");

    searchCompanies(
      {
        q: debouncedQuery.trim() || undefined,
        state: filters.state,
        status: effectiveStatuses,
        incorporated_from: filters.incorporated_from,
        incorporated_to: filters.incorporated_to,
        min_paid_up_capital: filters.min_paid_up_capital,
        max_paid_up_capital: filters.max_paid_up_capital,
        has_old_name: filters.has_old_name ? "true" : undefined,
        sort_by: sortBy,
        page,
        page_size: pageSize,
      },
      controller.signal
    )
      .then((res) => {
        setData(res);
      })
      .catch((err) => {
        if (err.name !== "AbortError") {
          setError(err.message || "Unable to fetch companies right now.");
        }
      })
      .finally(() => {
        if (!controller.signal.aborted) {
          setLoading(false);
        }
      });

    return () => controller.abort();
  }, [
    debouncedQuery,
    filters.state,
    effectiveStatuses,
    filters.incorporated_from,
    filters.incorporated_to,
    filters.min_paid_up_capital,
    filters.max_paid_up_capital,
    filters.has_old_name,
    sortBy,
    page,
    pageSize,
    hasSearchIntent,
    validationError,
    retryToken,
  ]);

  const updateQuery = useCallback((nextQuery) => {
    setQuery(nextQuery);
    setPage(1);
  }, []);

  const updateFilter = useCallback((key, value) => {
    setFilters((prev) => {
      if (key === "status") {
        const nextStatus = value;
        return {
          ...prev,
          status: nextStatus,
          inactive_statuses: nextStatus.includes("inactive")
            ? prev.inactive_statuses
            : [],
        };
      }
      return { ...prev, [key]: value };
    });
    setPage(1);
  }, []);

  const updateSortBy = useCallback((nextSort) => {
    setSortBy(nextSort);
    setPage(1);
  }, []);

  const clearFilters = useCallback(() => {
    setFilters(INITIAL_FILTERS);
    setPage(1);
  }, []);

  const clearAll = useCallback(() => {
    setQuery("");
    setDebouncedQuery("");
    setFilters(INITIAL_FILTERS);
    setPage(1);
    setError("");
  }, []);

  const retry = useCallback(() => {
    setRetryToken((t) => t + 1);
  }, []);

  return {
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
  };
}
