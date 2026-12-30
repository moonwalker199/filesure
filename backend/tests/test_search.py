from fastapi.testclient import TestClient

from app.main import app
from app.services.company_search import (
    get_filter_options,
    get_match,
    get_similarity,
    normalize,
    search_companies,
)

client = TestClient(app)


def test_normalize():
    assert normalize("Manthan Pvt. Ltd.") == "manthanpvtltd"


def test_exact_match():
    match_type, score = get_match("manthan", "manthan")

    assert match_type == "exact"
    assert score == 100


def test_partial_match():
    match_type, score = get_match(
        "manthan",
        "manthanindustries"
    )

    assert match_type == "partial"
    assert score >= 70


def test_typo_similarity():
    score = get_similarity("mnthan", "manthan")

    assert score >= 70


def test_empty_old_name():
    match_type, score = get_match("manthan", "")

    assert match_type == "none"
    assert score == 0


def test_short_query_does_not_fuzzy_match():
    match_type, score = get_match("ma", "manthan")

    assert match_type == "none"
    assert score == 0


def test_search_by_company_number_and_filters():
    res = search_companies(query="100000", state="Uttar Pradesh", status="inactive")
    assert res["total"] >= 1
    assert res["results"][0]["company_number"] == "U63241UP2023PTC100000"
    assert res["results"][0]["matched_on"] == "company_number"


def test_search_by_old_name_with_typo_and_date_capital_filters():
    res = search_companies(
        query="everlne",
        status="Active",
        incorporated_from="1990-01-01",
        incorporated_to="1995-12-31",
        min_paid_up_capital=40000000,
        max_paid_up_capital=50000000,
    )
    assert res["total"] >= 1
    assert any(r["company_number"] == "U91543WB1991PTC100411" for r in res["results"])


def test_filter_options_and_filter_only_search():
    opts = get_filter_options()
    assert len(opts["states"]) == 10
    assert "Active" in opts["statuses"]
    assert opts["incorporated_range"]["min"]
    assert opts["paid_up_capital_range"]["max"] > 0

    res = search_companies(state="Maharashtra", status="Active", page_size=5)
    assert res["total"] > 0
    assert len(res["results"]) <= 5
    assert all(r["state"] == "Maharashtra" and r["status"] == "Active" for r in res["results"])


def test_empty_result_hints():
    res = search_companies(query="U63241UP2023PTC100000", state="Kerala")
    assert res["total"] == 0
    assert res["unfiltered_total"] >= 1
    assert len(res["suggestions"]) >= 1


def test_api_endpoints():
    filters_resp = client.get("/api/companies/filters")
    assert filters_resp.status_code == 200
    assert "states" in filters_resp.json()

    search_resp = client.get("/api/companies/search", params={"q": "mnthan"})
    assert search_resp.status_code == 200
    assert search_resp.json()["total"] >= 1

    too_long_resp = client.get("/api/companies/search", params={"q": "a" * 201})
    assert too_long_resp.status_code == 422