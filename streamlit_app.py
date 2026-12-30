import math
import sys
from datetime import date
from html import escape
from pathlib import Path

import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.db.database import DB_PATH, get_connection, initialize_database
from app.services.company_search import get_filter_options, search_companies

ALL_INDIAN_STATES = [
    "Andaman and Nicobar Islands",
    "Andhra Pradesh",
    "Arunachal Pradesh",
    "Assam",
    "Bihar",
    "Chandigarh",
    "Chhattisgarh",
    "Dadra and Nagar Haveli and Daman and Diu",
    "Delhi",
    "Goa",
    "Gujarat",
    "Haryana",
    "Himachal Pradesh",
    "Jammu and Kashmir",
    "Jharkhand",
    "Karnataka",
    "Kerala",
    "Ladakh",
    "Lakshadweep",
    "Madhya Pradesh",
    "Maharashtra",
    "Manipur",
    "Meghalaya",
    "Mizoram",
    "Nagaland",
    "Odisha",
    "Puducherry",
    "Punjab",
    "Rajasthan",
    "Sikkim",
    "Tamil Nadu",
    "Telangana",
    "Tripura",
    "Uttar Pradesh",
    "Uttarakhand",
    "West Bengal",
]

SORT_OPTIONS = {
    "Relevance": "relevance",
    "Name: A to Z": "name_asc",
    "Name: Z to A": "name_desc",
    "Old names first": "old_name_first",
    "Paid-up capital: High to Low": "capital_desc",
    "Paid-up capital: Low to High": "capital_asc",
    "Incorporated: Newest first": "incorporated_desc",
    "Incorporated: Oldest first": "incorporated_asc",
    "Status": "status",
}

LOGO_PATH = ROOT_DIR / "frontend" / "src" / "assets" / "filesure-logo.png"

st.set_page_config(
    page_title="FileSure | Company Search",
    page_icon="🏢",
    layout="centered",
)

st.markdown(
    """
    <style>
      .fs-card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1rem 1.1rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
      }
      .fs-card.is-suggestion { border-style: dashed; }
      .fs-card-header {
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        flex-wrap: wrap;
        gap: 0.5rem 0.75rem;
      }
      .fs-cin {
        font-size: 0.82rem;
        background: #f3f4f6;
        color: #0f172a;
        padding: 2px 6px;
        border-radius: 4px;
        word-break: break-all;
      }
      .fs-meta-grid {
        margin-top: 0.75rem;
        padding-top: 0.65rem;
        border-top: 1px solid #e5e7eb;
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.6rem;
      }
      @media (max-width: 640px) {
        .fs-card { padding: 0.85rem; }
        .fs-meta-grid { grid-template-columns: 1fr; gap: 0.45rem; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def ensure_database_ready():
    if not DB_PATH.exists():
        initialize_database()
        return True
    try:
        with get_connection() as conn:
            count = conn.execute("SELECT COUNT(*) FROM companies").fetchone()[0]
            if count == 0:
                initialize_database()
    except Exception:
        initialize_database()
    return True


@st.cache_data
def cached_filter_options():
    return get_filter_options()


def format_inr(raw):
    if raw is None or raw == "":
        return "-"
    try:
        val = float(str(raw).replace(",", "").replace("₹", "").replace(" ", ""))
    except ValueError:
        return str(raw)
    formatted = f"₹{int(val):,}" if val.is_integer() else f"₹{val:,.2f}"
    if val >= 1e7:
        return f"{formatted} ({val / 1e7:.2f} Cr)"
    if val >= 1e5:
        return f"{formatted} ({val / 1e5:.2f} L)"
    return formatted


def status_badge_style(status_val):
    s = (status_val or "").strip().lower()
    if s == "active":
        return "background:#ecfdf5;color:#047857;"
    if s in ("strike off", "under liquidation"):
        return "background:#fef2f2;color:#b91c1c;"
    if s == "amalgamated":
        return "background:#fff7ed;color:#c2410c;"
    return "background:#f3f4f6;color:#475569;"


def render_company_card(company, is_suggestion=False):
    name = escape(company.get("name") or "")
    old_name = escape(company.get("old_name") or "")
    cin = escape(company.get("company_number") or "")
    state = escape(company.get("state") or "-")
    inc = escape(company.get("incorporated") or "-")
    status = escape(company.get("status") or "-")
    capital = escape(format_inr(company.get("paid_up_capital_inr")))
    matched_on = company.get("matched_on") or ""
    match_type = company.get("match_type") or ""
    match_score = company.get("match_score")

    badge_css = status_badge_style(company.get("status"))
    suggestion_cls = " is-suggestion" if is_suggestion else ""

    old_name_html = ""
    if old_name:
        hl = "background:#fffbeb;color:#b45309;padding:2px 6px;border-radius:4px;" if matched_on == "old_name" else "color:#475569;"
        old_name_html = f'<div style="margin-top:4px;font-size:0.84rem;{hl}">Formerly: {old_name}</div>'

    match_label = ""
    if matched_on and matched_on != "filter":
        field_map = {"name": "Name", "old_name": "Old Name", "company_number": "CIN / Number"}
        fl = field_map.get(matched_on, matched_on)
        if "exact" in match_type:
            match_label = f"Exact match · {fl}"
        elif "fuzzy" in match_type and match_score is not None:
            match_label = f"Close match ({round(match_score)}%) · {fl}"
        else:
            match_label = f"Partial match · {fl}"

    match_pill = (
        f'<span style="margin-left:auto;font-size:0.74rem;color:#64748b;background:#f3f4f6;padding:2px 8px;border-radius:999px;">{escape(match_label)}</span>'
        if match_label
        else ""
    )

    st.markdown(
        f"""
        <div class="fs-card{suggestion_cls}">
          <div class="fs-card-header">
            <div>
              <div style="font-weight:700;font-size:1.02rem;color:#0f172a;">{name}</div>
              {old_name_html}
            </div>
            <span style="{badge_css}font-size:0.75rem;font-weight:600;padding:3px 10px;border-radius:999px;white-space:nowrap;">{status}</span>
          </div>
          <div style="margin-top:0.55rem;display:flex;flex-wrap:wrap;align-items:center;gap:0.45rem;">
            <span style="font-size:0.72rem;font-weight:700;color:#64748b;">CIN</span>
            <code class="fs-cin">{cin}</code>
            {match_pill}
          </div>
          <div class="fs-meta-grid">
            <div><div style="font-size:0.7rem;font-weight:600;color:#64748b;text-transform:uppercase;">State / RoC</div><div style="font-size:0.86rem;font-weight:500;color:#0f172a;">{state}</div></div>
            <div><div style="font-size:0.7rem;font-weight:600;color:#64748b;text-transform:uppercase;">Incorporated</div><div style="font-size:0.86rem;font-weight:500;color:#0f172a;">{inc}</div></div>
            <div><div style="font-size:0.7rem;font-weight:600;color:#64748b;text-transform:uppercase;">Paid-up Capital</div><div style="font-size:0.86rem;font-weight:500;color:#0f172a;">{capital}</div></div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


ensure_database_ready()
filter_opts = cached_filter_options()

if "query" not in st.session_state:
    st.session_state.query = ""
if "page" not in st.session_state:
    st.session_state.page = 1

# Navbar logo
if LOGO_PATH.exists():
    st.image(str(LOGO_PATH), width=145)

st.markdown(
    """
    <div style="text-align:center;margin:0.4rem 0 1rem;">
      <h1 style="margin:0 0 0.25rem;font-size:1.75rem;font-weight:700;color:#0f172a;">Company Search</h1>
      <p style="margin:0 auto;color:#475569;font-size:0.93rem;">Find any registered company by name, old name, or CIN, even with spelling mistakes.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

query = st.text_input(
    "Search companies",
    key="query",
    placeholder="Search by company name, old name, or CIN (e.g. Bluepeak, Everline, U63241...)",
    label_visibility="collapsed",
)

ex_cols = st.columns(4)
examples = ["Bluepeak", "mnthan", "Everline Foods", "U63241UP2023PTC100000"]
for col, example in zip(ex_cols, examples):
    if col.button(example, use_container_width=True):
        st.session_state.query = example
        st.session_state.page = 1
        st.rerun()

with st.expander("Filters & Sorting", expanded=True):
    all_states = sorted(set(ALL_INDIAN_STATES) | set(filter_opts.get("states", [])))
    selected_states = st.multiselect("State / UT", options=all_states, default=[])

    c1, c2 = st.columns(2)
    with c1:
        selected_top_statuses = st.multiselect(
            "Company Status",
            options=["Active", "Inactive"],
            default=[],
        )
    with c2:
        sort_label = st.selectbox("Sort by", options=list(SORT_OPTIONS.keys()), index=0)

    selected_inactive_subs = []
    if "Inactive" in selected_top_statuses:
        sub_opts = [s for s in filter_opts.get("statuses", []) if s.lower() != "active"]
        selected_inactive_subs = st.multiselect(
            "Inactive type (optional)",
            options=sub_opts or ["Strike Off", "Amalgamated", "Under Liquidation"],
            default=[],
        )

    d1, d2 = st.columns(2)
    with d1:
        inc_from = st.date_input("Incorporated From", value=None, min_value=date(1950, 1, 1))
    with d2:
        inc_to = st.date_input("Incorporated To", value=None, min_value=date(1950, 1, 1))

    cap1, cap2 = st.columns(2)
    with cap1:
        min_cap = st.number_input("Min Paid-up Capital (₹)", min_value=0, value=None, step=100000)
    with cap2:
        max_cap = st.number_input("Max Paid-up Capital (₹)", min_value=0, value=None, step=100000)

    has_old_name = st.checkbox("Only companies with old names", value=False)

effective_statuses = []
if "Active" in selected_top_statuses:
    effective_statuses.append("Active")
if "Inactive" in selected_top_statuses:
    if selected_inactive_subs:
        effective_statuses.extend(selected_inactive_subs)
    else:
        effective_statuses.append("inactive")

has_active_filters = any([
    bool(selected_states),
    bool(effective_statuses),
    bool(inc_from),
    bool(inc_to),
    min_cap is not None,
    max_cap is not None,
    bool(has_old_name),
])

trimmed_query = (query or "").strip()

if len(query) > 200:
    st.error(f"Search query is too long ({len(query)}/200 characters). Please shorten it.")
elif inc_from and inc_to and inc_from > inc_to:
    st.error("Incorporation 'From' date cannot be after 'To' date.")
elif min_cap is not None and max_cap is not None and min_cap > max_cap:
    st.error("Minimum capital cannot exceed maximum capital.")
elif not trimmed_query:
    if has_active_filters:
        st.info("Your search bar is empty. Type a company name, previous name, or CIN above to search within your selected filters.")
    else:
        st.info("Enter a company name, previous name, or CIN above, or click one of the examples to start searching.")
else:
    res = search_companies(
        query=trimmed_query,
        state=selected_states,
        status=effective_statuses,
        incorporated_from=inc_from.isoformat() if inc_from else None,
        incorporated_to=inc_to.isoformat() if inc_to else None,
        min_paid_up_capital=float(min_cap) if min_cap is not None else None,
        max_paid_up_capital=float(max_cap) if max_cap is not None else None,
        has_old_name=has_old_name,
        sort_by=SORT_OPTIONS[sort_label],
        page=st.session_state.page,
        page_size=25,
    )

    total = res["total"]
    if total == 0:
        st.warning(f"No matching companies found for “{trimmed_query}”.")
        if has_active_filters and res.get("unfiltered_total", 0) > 0:
            st.info(
                f"{res['unfiltered_total']} matching company(s) exist for “{trimmed_query}” across all states and statuses. Try clearing filters."
            )
        st.markdown(
            "**What to try next:**\n"
            "- Remove or widen your filters (state, status, date, or capital range).\n"
            "- Use at least 3 letters/digits for typo-tolerant matching.\n"
            "- Try the company's previous registered name or 21-character CIN."
        )
        if res.get("suggestions"):
            st.subheader("Closest alternatives (not an exact match)")
            for item in res["suggestions"]:
                render_company_card(item, is_suggestion=True)
    else:
        total_pages = max(1, math.ceil(total / 25))
        if st.session_state.page > total_pages:
            st.session_state.page = 1

        st.caption(f"Found **{total}** {'company' if total == 1 else 'companies'} for “{trimmed_query}” (Page {res['page']} of {total_pages})")
        for company in res["results"]:
            render_company_card(company)

        if total_pages > 1:
            p1, p2, p3 = st.columns([1, 2, 1])
            with p1:
                if st.button("Previous", disabled=st.session_state.page <= 1):
                    st.session_state.page -= 1
                    st.rerun()
            with p3:
                if st.button("Next", disabled=st.session_state.page >= total_pages):
                    st.session_state.page += 1
                    st.rerun()
