import pandas as pd
from pathlib import Path


CSV_PATH = Path(__file__).resolve().parents[2] / "data" / "companies.csv"

REQUIRED_COLUMNS = [
    "company_number",
    "name",
    "old_name",
    "state",
    "incorporated",
    "status",
    "paid_up_capital_inr"
]


def load_companies():
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"CSV not found: {CSV_PATH}")

    df = pd.read_csv(
        CSV_PATH,
        dtype=str,
        keep_default_na=False
    )

    missing = set(REQUIRED_COLUMNS) - set(df.columns)

    if missing:
        raise ValueError(f"Missing columns: {missing}")

    for column in REQUIRED_COLUMNS:
        df[column] = df[column].fillna("").str.strip()

    return df[REQUIRED_COLUMNS].to_dict(orient="records")


if __name__ == "__main__":
    companies = load_companies()

    print("Total companies:", len(companies))
    print("Sample record:", companies[0] if companies else None)