import base64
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
MAX_QUERY_LENGTH = 200

st.set_page_config(
    page_title="FileSure | Company Search",
    page_icon="🏢",
    layout="wide",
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


@st.cache_data
def get_logo_data_uri():
    if not LOGO_PATH.exists():
        return ""
    encoded = base64.b64encode(LOGO_PATH.read_bytes()).decode("ascii")
    return f"data:image/png;base64,{encoded}"


def format_date(date_str):
    if not date_str:
        return "-"
    try:
        parsed = date.fromisoformat(date_str)
        return parsed.strftime("%d %b %Y")
    except ValueError:
        return date_str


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
    inc = escape(format_date(company.get("incorporated")))
    status = escape(company.get("status") or "-")
    capital = escape(format_inr(company.get("paid_up_capital_inr")))
    matched_on = company.get("matched_on") or ""
    match_type = company.get("match_type") or ""
    match_score = company.get("match_score")

    badge_css = status_badge_style(company.get("status"))
    suggestion_cls = " is-suggestion" if is_suggestion else ""

    old_name_html = ""
    if old_name:
        if matched_on == "old_name":
            old_name_html = (
                f'<div class="fs-old-name is-highlighted"><span>Formerly:</span> {old_name}</div>'
            )
        else:
            old_name_html = f'<div class="fs-old-name"><span>Formerly:</span> {old_name}</div>'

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
        f'<span class="fs-match-pill{" is-old-name" if matched_on == "old_name" else ""}">{escape(match_label)}</span>'
        if match_label
        else ""
    )

    # st.markdown(
    #     f"""
    #     <div class="fs-card{suggestion_cls}">
    #       <div class="fs-card-header">
    #         <div>
    #           <div class="fs-company-name">{name}</div>
    #           {old_name_html}
    #         </div>
    #         <span class="fs-status-badge" style="{badge_css}">{status}</span>
    #       </div>
    #       <div class="fs-cin-row">
    #         <span class="fs-cin-label">CIN</span>
    #         <code class="fs-cin">{cin}</code>
    #         {match_pill}
    #       </div>
    #       <div class="fs-meta-grid">
    #         <div><div class="fs-meta-dt">State / RoC</div><div class="fs-meta-dd">{state}</div></div>
    #         <div><div class="fs-meta-dt">Incorporated</div><div class="fs-meta-dd">{inc}</div></div>
    #         <div><div class="fs-meta-dt">Paid-up Capital</div><div class="fs-meta-dd">{capital}</div></div>
    #       </div>
    #     </div>
    #     """,
    #     unsafe_allow_html=True,
    # )
    st.html(
    f"""
    <div class="fs-card{suggestion_cls}">
      <div class="fs-card-header">
        <div>
          <div class="fs-company-name">{name}</div>
          {old_name_html}
        </div>
        <span class="fs-status-badge" style="{badge_css}">{status}</span>
      </div>
      <div class="fs-cin-row">
        <span class="fs-cin-label">CIN</span>
        <code class="fs-cin">{cin}</code>
        {match_pill}
      </div>
      <div class="fs-meta-grid">
        <div><div class="fs-meta-dt">State / RoC</div><div class="fs-meta-dd">{state}</div></div>
        <div><div class="fs-meta-dt">Incorporated</div><div class="fs-meta-dd">{inc}</div></div>
        <div><div class="fs-meta-dt">Paid-up Capital</div><div class="fs-meta-dd">{capital}</div></div>
      </div>
    </div>
    """
)


ensure_database_ready()
filter_opts = cached_filter_options()
logo_uri = get_logo_data_uri()

if "query" not in st.session_state:
    st.session_state.query = ""
if "page" not in st.session_state:
    st.session_state.page = 1
if "reset_counter" not in st.session_state:
    st.session_state.reset_counter = 0

st.markdown(
    """
    <style>
      #MainMenu, header[data-testid="stHeader"], footer { display: none !important; }
      html, body, [data-testid="stAppViewContainer"] {
        background-color: #f8f9fb !important;
        color: #0f172a !important;
        overflow-x: hidden;
      }
      .block-container {
        max-width: 980px !important;
        padding-top: 0 !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-bottom: 2.5rem !important;
      }
      .fs-topbar {
        background: #ffffff;
        border-bottom: 1px solid #e5e7eb;
        margin: 0 -100vw 1rem;
        padding: 0 100vw;
      }
      .fs-topbar-inner {
        height: 52px;
        display: flex;
        align-items: center;
      }
      .fs-logo {
        height: 22px;
        width: auto;
        display: block;
      }
      .fs-hero {
        text-align: center;
        margin-bottom: 1rem;
      }
      .fs-hero h1 {
        margin: 0 0 0.25rem;
        font-size: clamp(1.35rem, 2.6vw, 1.75rem);
        font-weight: 700;
        letter-spacing: -0.025em;
        color: #0f172a;
      }
      .fs-hero p {
        margin: 0 auto;
        color: #475569;
        font-size: 0.92rem;
        max-width: 56ch;
      }
      /* Match React buttons & inputs */
      div[data-testid="stTextInput"] input {
        border-radius: 8px !important;
        border: 1.5px solid #d1d5db !important;
        background: #ffffff !important;
        font-size: 1rem !important;
        padding: 0.6rem 0.85rem !important;
      }
      div[data-testid="stTextInput"] input:focus {
        border-color: #7e22ce !important;
        box-shadow: 0 0 0 3px rgba(126, 34, 206, 0.12) !important;
      }
      div.stButton > button {
        border-radius: 999px !important;
        border: 1px solid #e5e7eb !important;
        background: #ffffff !important;
        color: #475569 !important;
        font-size: 0.78rem !important;
        padding: 0.25rem 0.65rem !important;
        min-height: 32px !important;
      }
      div.stButton > button:hover {
        border-color: #7e22ce !important;
        color: #7e22ce !important;
        background: #faf5ff !important;
      }
      div[data-testid="stExpander"] {
        background: #ffffff !important;
        border: 1px solid #e5e7eb !important;
        border-radius: 8px !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
      }
      /* Cards */
      .fs-card {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1.05rem 1.15rem;
        margin-bottom: 0.85rem;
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
      .fs-company-name {
        font-size: 1.05rem;
        font-weight: 700;
        color: #0f172a;
        line-height: 1.3;
      }
      .fs-old-name {
        margin-top: 0.25rem;
        font-size: 0.83rem;
        color: #475569;
      }
      .fs-old-name span { color: #64748b; }
      .fs-old-name.is-highlighted {
        display: inline-block;
        background: #fffbeb;
        color: #b45309;
        padding: 0.12rem 0.45rem;
        border-radius: 6px;
        font-weight: 500;
      }
      .fs-status-badge {
        font-size: 0.75rem;
        font-weight: 600;
        padding: 0.22rem 0.6rem;
        border-radius: 999px;
        white-space: nowrap;
      }
      .fs-cin-row {
        margin-top: 0.65rem;
        display: flex;
        flex-wrap: wrap;
        align-items: center;
        gap: 0.45rem;
      }
      .fs-cin-label {
        font-size: 0.72rem;
        font-weight: 700;
        letter-spacing: 0.04em;
        color: #64748b;
      }
      .fs-cin {
        font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
        font-size: 0.83rem;
        background: #f3f4f6;
        color: #0f172a;
        padding: 0.15rem 0.45rem;
        border-radius: 6px;
        word-break: break-all;
      }
      .fs-match-pill {
        margin-left: auto;
        font-size: 0.74rem;
        font-weight: 500;
        color: #64748b;
        background: #f3f4f6;
        padding: 0.15rem 0.5rem;
        border-radius: 999px;
      }
      .fs-match-pill.is-old-name {
        background: #fffbeb;
        color: #b45309;
      }
      .fs-meta-grid {
        margin-top: 0.85rem;
        padding-top: 0.75rem;
        border-top: 1px solid #e5e7eb;
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 0.75rem;
      }
      .fs-meta-dt {
        font-size: 0.72rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.03em;
        color: #64748b;
      }
      .fs-meta-dd {
        margin-top: 0.15rem;
        font-size: 0.88rem;
        font-weight: 500;
        color: #0f172a;
      }
      .fs-state-box {
        background: #ffffff;
        border: 1px solid #e5e7eb;
        border-radius: 8px;
        padding: 1.75rem 1.5rem;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.04);
      }
      .fs-state-box.is-center { text-align: center; }
      .fs-state-box h2 {
        margin: 0 0 0.45rem;
        font-size: 1.15rem;
        color: #0f172a;
      }
      .fs-state-box p {
        margin: 0 auto;
        color: #475569;
        font-size: 0.92rem;
        max-width: 58ch;
      }
      @media (max-width: 680px) {
        .block-container { padding-left: 0.85rem !important; padding-right: 0.85rem !important; }
        div[data-testid="stTextInput"] input { font-size: 16px !important; }
        .fs-card { padding: 0.9rem; }
        .fs-meta-grid { grid-template-columns: 1fr; gap: 0.5rem; }
        .fs-match-pill { margin-left: 0; }
        .fs-state-box { padding: 1.25rem 1rem; }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# Sticky top navbar with FileSure logo
logo_img = f'<img src="{logo_uri}" alt="FileSure" class="fs-logo" />' if logo_uri else "<strong>FileSure</strong>"
st.markdown(
    f'<div class="fs-topbar"><div class="fs-topbar-inner">{logo_img}</div></div>',
    unsafe_allow_html=True,
)

# Centered heading & subheading
st.markdown(
    """
    <div class="fs-hero">
      <h1>Company Search</h1>
      <p>Find any registered company by name, old name, or CIN, even with spelling mistakes.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Search Bar
query = st.text_input(
    "Search companies",
    key="query",
    placeholder="Search by company name, old name, or CIN (e.g. Bluepeak, Everline, U63241...)",
    label_visibility="collapsed",
)

# # Try chips
# ex_cols = st.columns([0.6, 1, 1, 1.2, 1.8])
# ex_cols[0].markdown('<div style="padding-top:6px;font-size:0.8rem;color:#64748b;">Try:</div>', unsafe_allow_html=True)
# for col, example in zip(ex_cols[1:], ["Bluepeak", "mnthan", "Everline Foods", "U63241UP2023PTC100000"]):
#     if col.button(example, key=f"ex_{example}", use_container_width=True):
#         st.session_state.query = example
#         st.session_state.page = 1
#         st.rerun()

if len(query) > MAX_QUERY_LENGTH:
    c_warn, c_trim = st.columns([4, 1])
    c_warn.error(f"Search query is too long ({len(query)}/{MAX_QUERY_LENGTH} characters). Please shorten it.")
    if c_trim.button(f"Trim to {MAX_QUERY_LENGTH}", use_container_width=True):
        st.session_state.query = query[:MAX_QUERY_LENGTH]
        st.rerun()

rk = st.session_state.reset_counter

with st.expander("Filters & Sorting", expanded=True):
    all_states = sorted(set(ALL_INDIAN_STATES) | set(filter_opts.get("states", [])))
    f_cols = st.columns([1.4, 1, 1, 1, 1])
    selected_states = f_cols[0].multiselect("State / UT", options=all_states, default=[], key=f"states_{rk}")
    inc_from = f_cols[1].date_input("Incorporated From", value=None, min_value=date(1950, 1, 1), key=f"inc_from_{rk}")
    inc_to = f_cols[2].date_input("Incorporated To", value=None, min_value=date(1950, 1, 1), key=f"inc_to_{rk}")
    min_cap = f_cols[3].number_input("Min Capital (₹)", min_value=0, value=None, step=100000, key=f"min_cap_{rk}")
    max_cap = f_cols[4].number_input("Max Capital (₹)", min_value=0, value=None, step=100000, key=f"max_cap_{rk}")

    s_cols = st.columns([1.3, 1.3, 1.2, 1.2])
    selected_top_statuses = s_cols[0].multiselect(
        "Company Status",
        options=["Active", "Inactive"],
        default=[],
        key=f"status_{rk}",
    )

    selected_inactive_subs = []
    if "Inactive" in selected_top_statuses:
        sub_opts = [s for s in filter_opts.get("statuses", []) if s.lower() != "active"]
        selected_inactive_subs = s_cols[1].multiselect(
            "Inactive type (optional)",
            options=sub_opts or ["Strike Off", "Amalgamated", "Under Liquidation"],
            default=[],
            key=f"substatus_{rk}",
        )
    else:
        s_cols[1].empty()

    with s_cols[2]:
        st.markdown("<div style='height:28px;'></div>", unsafe_allow_html=True)
        has_old_name = st.checkbox("Only companies with old names", value=False, key=f"old_only_{rk}")

    sort_label = s_cols[3].selectbox(
        "Sort by",
        options=list(SORT_OPTIONS.keys()),
        index=0,
        key=f"sort_{rk}",
    )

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

if len(query) <= MAX_QUERY_LENGTH:
    if inc_from and inc_to and inc_from > inc_to:
        st.error("Incorporation 'From' date cannot be after 'To' date.")
    elif min_cap is not None and max_cap is not None and min_cap > max_cap:
        st.error("Minimum capital cannot exceed maximum capital.")
    elif not trimmed_query and not has_active_filters:
        st.markdown(
            """
            <div class="fs-state-box is-center">
              <h2>Start searching</h2>
              <p>Enter a company name, previous name, or CIN above, or apply filters to browse.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        hc = st.columns(3)
        hints = [
            ("Similar names", "Try “Bluepeak” to compare entities", "Bluepeak"),
            ("Typo tolerance", "Try “mnthan” to find “Manthan”", "mnthan"),
            ("Old names", "Try “Everline Foods” (renamed)", "Everline Foods"),
        ]
        for col, (title, desc, q_val) in zip(hc, hints):
            if col.button(f"{title}: {desc}", key=f"hint_{q_val}", use_container_width=True):
                st.session_state.query = q_val
                st.session_state.page = 1
                st.rerun()
    elif not trimmed_query and has_active_filters:
        st.markdown(
            """
            <div class="fs-state-box is-center">
              <h2>Enter a search term</h2>
              <p>Your search bar is empty. Type a company name, previous name, or CIN above to search within your selected filters.</p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        b1, b2, _ = st.columns([1, 1, 2])
        if b1.button("Try “Bluepeak”", use_container_width=True):
            st.session_state.query = "Bluepeak"
            st.session_state.page = 1
            st.rerun()
        if b2.button("Clear filters", use_container_width=True):
            st.session_state.reset_counter += 1
            st.session_state.page = 1
            st.rerun()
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
            has_only_symbols = not any(ch.isalnum() for ch in trimmed_query)
            alnum_len = sum(1 for ch in trimmed_query if ch.isalnum())
            is_too_short = (not has_only_symbols) and alnum_len < 3

            if has_only_symbols:
                msg = f"“{escape(trimmed_query)}” doesn't contain any letters or numbers to search."
            else:
                suffix = " with the current filters." if has_active_filters else "."
                msg = f"We couldn't find any company matching “{escape(trimmed_query)}”{suffix}"

            st.markdown(
                f"""
                <div class="fs-state-box">
                  <h2>No matching companies found</h2>
                  <p style="margin:0;">{msg}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if has_active_filters and res.get("unfiltered_total", 0) > 0:
                uf = res["unfiltered_total"]
                c_msg, c_btn = st.columns([3, 1.5])
                c_msg.info(f"**{uf}** {'company matches' if uf == 1 else 'companies match'} “{trimmed_query}” across all states and statuses.")
                if c_btn.button(f"Clear filters to view {uf}", use_container_width=True):
                    st.session_state.reset_counter += 1
                    st.session_state.page = 1
                    st.rerun()

            tips = []
            if has_only_symbols:
                tips.append("Enter letters or digits, such as a company name, previous name, or CIN.")
            if is_too_short:
                tips.append("Your query is under 3 characters, so typo-tolerant matching is off. Try typing at least 3 characters.")
            if has_active_filters:
                tips.append("Remove or widen your filters (for example, select more states, include both Active and Inactive, or widen the date/capital range).")
            tips.append("Search using a shorter keyword (e.g. just the first word of the name) or the 21-character CIN / company number.")
            tips.append("Try the company's previous registered name if it was recently renamed.")

            st.markdown("**What to try next**\n" + "\n".join(f"- {t}" for t in tips))

            if has_active_filters:
                if st.button("Clear filters"):
                    st.session_state.reset_counter += 1
                    st.session_state.page = 1
                    st.rerun()

            if res.get("suggestions"):
                st.subheader("Closest alternatives (not an exact match)")
                for item in res["suggestions"]:
                    render_company_card(item, is_suggestion=True)
        else:
            total_pages = max(1, math.ceil(total / 25))
            if st.session_state.page > total_pages:
                st.session_state.page = 1

            st.markdown(
                f'<div style="display:flex;justify-content:space-between;align-items:center;margin:0.5rem 0 0.75rem;font-size:0.9rem;color:#475569;">'
                f'<span><strong>{total}</strong> {"company" if total == 1 else "companies"} for “{escape(trimmed_query)}”</span>'
                f'<span style="font-size:0.82rem;color:#64748b;">Page {res["page"]} of {total_pages}</span>'
                f'</div>',
                unsafe_allow_html=True,
            )

            for company in res["results"]:
                render_company_card(company)

            if total_pages > 1:
                start_idx = (res["page"] - 1) * 25 + 1
                end_idx = min(res["page"] * 25, total)
                p1, p2, p3 = st.columns([2, 1, 1])
                p1.caption(f"Showing {start_idx}–{end_idx} of {total}")
                if p2.button("Previous", disabled=st.session_state.page <= 1, use_container_width=True):
                    st.session_state.page -= 1
                    st.rerun()
                if p3.button("Next", disabled=st.session_state.page >= total_pages, use_container_width=True):
                    st.session_state.page += 1
                    st.rerun()
