const API_BASE_URL = (import.meta.env.VITE_API_BASE_URL || "").replace(/\/$/, "");

function buildUrl(path, params = {}) {
  const url = `${API_BASE_URL}${path}`;
  const searchParams = new URLSearchParams();

  Object.entries(params).forEach(([key, value]) => {
    if (Array.isArray(value)) {
      value.forEach((item) => {
        if (item !== undefined && item !== null && String(item).trim() !== "") {
          searchParams.append(key, String(item).trim());
        }
      });
    } else if (value !== undefined && value !== null && String(value).trim() !== "") {
      searchParams.set(key, String(value).trim());
    }
  });

  const qs = searchParams.toString();
  return qs ? `${url}?${qs}` : url;
}

export async function fetchFilterOptions(signal) {
  const response = await fetch(buildUrl("/api/companies/filters"), { signal });
  if (!response.ok) {
    throw new Error("Could not load filter options.");
  }
  return response.json();
}

export async function searchCompanies(params, signal) {
  const response = await fetch(buildUrl("/api/companies/search", params), { signal });
  if (!response.ok) {
    let message = "Search request failed.";
    try {
      const payload = await response.json();
      if (payload?.detail) {
        message = typeof payload.detail === "string"
          ? payload.detail
          : "Invalid search parameters.";
      }
    } catch {
      // Ignore JSON parse errors on non-JSON error responses.
    }
    throw new Error(message);
  }
  return response.json();
}
