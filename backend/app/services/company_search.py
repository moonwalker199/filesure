
from rapidfuzz import fuzz

from app.db.database import get_connection, normalize


FUZZY_THRESHOLD = 70
SUGGESTION_THRESHOLD = 50
MAX_QUERY_LENGTH = 200
MAX_PAGE_SIZE = 100

CAPITAL_SQL_EXPR = """
    CAST(
        NULLIF(
            REPLACE(
                REPLACE(
                    REPLACE(paid_up_capital_inr, ',', ''),
                    '₹', ''
                ),
                ' ', ''
            ),
            ''
        ) AS REAL
    )
"""


def get_similarity(query, value):
    if not query or not value:
        return 0

    return max(
        fuzz.ratio(query, value),
        fuzz.partial_ratio(query, value)
    )


def get_match(query, value):
    if not value:
        return "none", 0

    if query == value:
        return "exact", 100

    if query in value:
        return "partial", get_similarity(query, value)

    if len(query) < 3:
        return "none", 0

    score = get_similarity(query, value)

    if score >= FUZZY_THRESHOLD:
        return "fuzzy", score

    return "none", score


def get_filter_options():
    with get_connection() as conn:
        states = [
            row["state"]
            for row in conn.execute(
                "SELECT DISTINCT state FROM companies WHERE state != '' ORDER BY state ASC"
            ).fetchall()
        ]
        statuses = [
            row["status"]
            for row in conn.execute(
                "SELECT DISTINCT status FROM companies WHERE status != '' ORDER BY status ASC"
            ).fetchall()
        ]
        date_row = conn.execute(
            """
            SELECT
                MIN(incorporated) AS min_date,
                MAX(incorporated) AS max_date
            FROM companies
            WHERE incorporated IS NOT NULL AND incorporated != ''
            """
        ).fetchone()
        capital_row = conn.execute(
            f"""
            SELECT
                MIN({CAPITAL_SQL_EXPR}) AS min_capital,
                MAX({CAPITAL_SQL_EXPR}) AS max_capital
            FROM companies
            WHERE {CAPITAL_SQL_EXPR} IS NOT NULL
            """
        ).fetchone()

    return {
        "states": states,
        "statuses": statuses,
        "incorporated_range": {
            "min": date_row["min_date"] if date_row else None,
            "max": date_row["max_date"] if date_row else None,
        },
        "paid_up_capital_range": {
            "min": capital_row["min_capital"] if capital_row else None,
            "max": capital_row["max_capital"] if capital_row else None,
        },
    }


def _score_companies(rows, query, priority, threshold=FUZZY_THRESHOLD):
    results = []

    for row in rows:
        company = dict(row)

        number = company["company_number_search"]
        name = company["name_search"]
        old_name = company["old_name_search"]

        matches = []

        number_type, number_score = get_match(query, number)
        if number_type != "none":
            matches.append((f"company_number_{number_type}", number_score))
        elif len(query) >= 3 and threshold < FUZZY_THRESHOLD:
            sim = get_similarity(query, number)
            if sim >= threshold:
                matches.append(("company_number_fuzzy", sim))

        current_type, current_score = get_match(query, name)
        if current_type != "none":
            matches.append((f"name_{current_type}", current_score))
        elif len(query) >= 3 and threshold < FUZZY_THRESHOLD:
            sim = get_similarity(query, name)
            if sim >= threshold:
                matches.append(("name_fuzzy", sim))

        old_type, old_score = get_match(query, old_name)
        if old_type != "none":
            matches.append((f"old_name_{old_type}", old_score))
        elif len(query) >= 3 and threshold < FUZZY_THRESHOLD:
            sim = get_similarity(query, old_name)
            if sim >= threshold:
                matches.append(("old_name_fuzzy", sim))

        if not matches:
            continue

        match_type, score = max(
            matches,
            key=lambda item: (priority[item[0]], item[1]),
        )

        company["match_score"] = round(score, 2)

        if match_type.startswith("company_number"):
            company["matched_on"] = "company_number"
        elif match_type.startswith("name"):
            company["matched_on"] = "name"
        else:
            company["matched_on"] = "old_name"

        company["match_type"] = match_type.replace("_", " ")

        company.pop("company_number_search", None)
        company.pop("name_search", None)
        company.pop("old_name_search", None)

        company["_rank"] = (priority[match_type], score)
        results.append(company)

    results.sort(
        key=lambda company: (company["_rank"], company["name"].lower()),
        reverse=True,
    )
    return results


def search_companies(
    query=None,
    state=None,
    status=None,
    incorporated_from=None,
    incorporated_to=None,
    min_paid_up_capital=None,
    max_paid_up_capital=None,
    page=1,
    page_size=25
):
    if query is not None and not isinstance(query, str):
        raise ValueError("Invalid search query.")

    if query and len(query) > MAX_QUERY_LENGTH:
        raise ValueError(
            f"Search query cannot exceed {MAX_QUERY_LENGTH} characters."
        )

    query = normalize(query) if query else ""

    has_filters = any([
        bool(state and state.strip()),
        bool(status and status.strip()),
        bool(incorporated_from),
        bool(incorporated_to),
        min_paid_up_capital is not None,
        max_paid_up_capital is not None,
    ])

    if not query and not has_filters:
        return {
            "total": 0,
            "page": page,
            "page_size": page_size,
            "total_pages": 0,
            "results": [],
            "unfiltered_total": 0,
            "suggestions": [],
        }

    if page < 1:
        raise ValueError("Page must be at least 1.")

    if not 1 <= page_size <= MAX_PAGE_SIZE:
        raise ValueError(
            f"Page size must be between 1 and {MAX_PAGE_SIZE}."
        )

    if (
        incorporated_from
        and incorporated_to
        and incorporated_from > incorporated_to
    ):
        raise ValueError(
            "Incorporation start date cannot be after end date."
        )

    if (
        min_paid_up_capital is not None
        and max_paid_up_capital is not None
        and min_paid_up_capital > max_paid_up_capital
    ):
        raise ValueError(
            "Minimum capital cannot exceed maximum capital."
        )

    conditions = []
    params = []

    # State filter
    if state:
        conditions.append("LOWER(state) = LOWER(?)")
        params.append(state.strip())

    # Status filter
    if status:
        normalized_status = status.strip().lower()
        if normalized_status == "inactive":
            conditions.append(
                "LOWER(TRIM(COALESCE(status, ''))) != 'active' "
                "AND TRIM(COALESCE(status, '')) != ''"
            )
        else:
            conditions.append("LOWER(TRIM(COALESCE(status, ''))) = ?")
            params.append(normalized_status)

    # Incorporation date filters.
    # Assumes incorporated is stored in YYYY-MM-DD format.
    if incorporated_from:
        conditions.append("date(incorporated) >= date(?)")
        params.append(incorporated_from)

    if incorporated_to:
        conditions.append("date(incorporated) <= date(?)")
        params.append(incorporated_to)

    if min_paid_up_capital is not None:
        conditions.append(
            f"{CAPITAL_SQL_EXPR} >= ?"
        )
        params.append(min_paid_up_capital)

    if max_paid_up_capital is not None:
        conditions.append(
            f"{CAPITAL_SQL_EXPR} <= ?"
        )
        params.append(max_paid_up_capital)

    where_clause = (
        "WHERE " + " AND ".join(conditions)
        if conditions else ""
    )

    # Ranking priorities.
    priority = {
        "company_number_exact": 700,
        "company_number_partial": 650,
        "name_exact": 600,
        "old_name_exact": 550,
        "name_partial": 500,
        "old_name_partial": 450,
        "name_fuzzy": 400,
        "old_name_fuzzy": 350,
        "company_number_fuzzy": 300
    }

    with get_connection() as conn:
        # Retrieve records after applying filters.
        companies = conn.execute(
            f"""
            SELECT *
            FROM companies
            {where_clause}
            ORDER BY name ASC
            """,
            params
        ).fetchall()

        all_companies = None
        if query and not companies and has_filters:
            all_companies = conn.execute("SELECT * FROM companies").fetchall()
        elif query and len(query) >= 3:
            all_companies = (
                conn.execute("SELECT * FROM companies").fetchall()
                if has_filters
                else companies
            )

    if not query:
        results = []
        for row in companies:
            company = dict(row)
            company["match_score"] = 100
            company["matched_on"] = "filter"
            company["match_type"] = "filter"
            company.pop("company_number_search", None)
            company.pop("name_search", None)
            company.pop("old_name_search", None)
            results.append(company)

        total = len(results)
        offset = (page - 1) * page_size
        paginated_results = results[offset:offset + page_size]

        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": (total + page_size - 1) // page_size,
            "results": paginated_results,
            "unfiltered_total": total,
            "suggestions": [],
        }

    results = _score_companies(companies, query, priority)
    total = len(results)
    offset = (page - 1) * page_size
    paginated_results = results[offset:offset + page_size]

    for company in paginated_results:
        company.pop("_rank", None)

    unfiltered_total = total
    suggestions = []

    if total == 0:
        if has_filters and all_companies is not None:
            unfiltered_matches = _score_companies(all_companies, query, priority)
            unfiltered_total = len(unfiltered_matches)
            for item in unfiltered_matches[:3]:
                item.pop("_rank", None)
                suggestions.append(item)

        if not suggestions and len(query) >= 3 and all_companies is not None:
            relaxed_matches = _score_companies(
                all_companies,
                query,
                priority,
                threshold=SUGGESTION_THRESHOLD,
            )
            for item in relaxed_matches[:3]:
                item.pop("_rank", None)
                suggestions.append(item)

    return {
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": (total + page_size - 1) // page_size,
        "results": paginated_results,
        "unfiltered_total": unfiltered_total,
        "suggestions": suggestions,
    }
