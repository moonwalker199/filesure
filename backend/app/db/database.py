import sqlite3
from pathlib import Path

from app.services.data_loader import load_companies


DB_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.db"


def normalize(value):
    return "".join(
        char.lower()
        for char in str(value or "")
        if char.isalnum()
    )


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    companies = load_companies()

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)

    with get_connection() as conn:
        conn.execute("DROP TABLE IF EXISTS companies")

        conn.execute("""
            CREATE TABLE companies (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                company_number TEXT NOT NULL,
                name TEXT NOT NULL,
                old_name TEXT DEFAULT '',
                state TEXT NOT NULL,
                incorporated TEXT,
                status TEXT NOT NULL,
                paid_up_capital_inr TEXT,
                company_number_search TEXT NOT NULL,
                name_search TEXT NOT NULL,
                old_name_search TEXT NOT NULL
            )
        """)

        conn.execute("DELETE FROM companies")

        conn.executemany("""
            INSERT INTO companies (
                company_number,
                name,
                old_name,
                state,
                incorporated,
                status,
                paid_up_capital_inr,
                company_number_search,
                name_search,
                old_name_search
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, [
            (
                company["company_number"],
                company["name"],
                company["old_name"],
                company["state"],
                company["incorporated"],
                company["status"],
                company["paid_up_capital_inr"],
                normalize(company["company_number"]),
                normalize(company["name"]),
                normalize(company["old_name"])
            )
            for company in companies
        ])

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_number_search
            ON companies(company_number_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_name_search
            ON companies(name_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_old_name_search
            ON companies(old_name_search)
        """)

        conn.execute("""
            CREATE INDEX IF NOT EXISTS idx_company_state_status
            ON companies(state, status)
        """)

        conn.commit()

    print(f"Imported {len(companies)} companies into SQLite.")


if __name__ == "__main__":
    initialize_database()