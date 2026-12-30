# FileSure | Company Search

A full-stack company discovery application built over 600 fictional company records.
Supports typo-tolerant search across current names, previous names, and company numbers, with multi-select filters, flexible sorting, and a responsive search interface.

## Solution Overview

The application addresses the problem of identifying companies when users do not remember their exact registered names or company numbers.

It combines normalized text matching, fuzzy string similarity, and structured filtering to retrieve relevant company records while preserving the distinction between current and historical company names.

## Architecture

The application follows a modular client-server architecture, separating the frontend, API layer, search engine, and database.

### Technology Stack

| Component       | Technology      | Purpose                          |
| --------------- | --------------- | -------------------------------- |
| Frontend        | React.js, Vite  | User interface and interactions  |
| Styling         | CSS (Custom)    | Responsive UI and design tokens  |
| Backend         | Python, FastAPI | API endpoints and business logic |
| Search Engine   | RapidFuzz       | Fuzzy string matching            |
| Database        | SQLite          | Company record storage           |
| Data Processing | Pandas          | CSV ingestion and validation     |
| Testing         | Pytest          | Unit and API testing             |

### System Architecture

```text
                    USER
                     |
                     v
             React + Vite Frontend
                     |
       Search / Filters / Sort / Pagination
                     |
                     v
                FastAPI API
                     |
             +-------+-------+
             |               |
             v               v
        Search Service   Filter Metadata
             |
             v
       SQLite Database
             |
       600 Company Records
```

### Search Workflow

1. The user enters a company name, previous name, or company number (up to 200 characters).
2. The frontend sends the query, selected filters, and sort order to the FastAPI backend.
3. The query is normalized by converting it to lowercase and removing punctuation and whitespace.
4. SQLite filters candidate records by state(s), status(es), incorporation date range, paid-up capital range, and optional `has_old_name` flag.
5. RapidFuzz evaluates candidate similarity to identify exact, partial, and fuzzy matches across `company_number`, `name`, and `old_name`.
6. If an exact company number match exists, only the exact match(es) are returned; otherwise results are ranked by match category, similarity score, or the selected `sort_by` option.
7. The API returns paginated results along with match metadata and empty-result recovery hints (`unfiltered_total` and `suggestions`).

### Matching and Ranking Strategy

The search engine supports three types of matching:

- **Exact matching:** Identifies direct matches in company names, previous names, and company numbers.
- **Partial matching:** Finds records where the search query appears within a company name, previous name, or company number.
- **Fuzzy matching:** Uses RapidFuzz similarity algorithms (`ratio` and `partial_ratio`, threshold `70` for queries of 3+ characters) to identify likely matches despite spelling mistakes.

Default relevance ranking prioritizes stronger matches:

| Priority | Match category                  |
| -------- | ------------------------------- |
| 1        | Exact company number            |
| 2        | Partial company number          |
| 3        | Exact current company name      |
| 4        | Exact previous company name     |
| 5        | Partial current company name    |
| 6        | Partial previous company name   |
| 7        | Fuzzy current company name      |
| 8        | Fuzzy previous company name     |
| 9        | Fuzzy company number            |

Current-name and previous-name matches are independently evaluated, allowing users to discover companies through historical names without confusing them with their current registered identities.

### Filtering, Sorting, and Empty-State Handling

Search queries can be combined with the following filters:

- **State / UT:** Multi-select across all 36 Indian states and union territories.
- **Status:** Multi-select supporting `Active` and `Inactive` grouping, with conditional sub-statuses (`Strike Off`, `Amalgamated`, `Under Liquidation`).
- **Incorporation date:** Date range filter (`incorporated_from`, `incorporated_to`).
- **Paid-up capital:** Numeric range filter (`min_paid_up_capital`, `max_paid_up_capital`).
- **Only companies with old names:** Dedicated toggle (`has_old_name`) to restrict results to renamed companies.

A search query is required to display results; when the search field is empty (even with filters applied), no companies are listed and the UI prompts the user to enter a search term.

Supported `sort_by` options include:
- `relevance`
- `name_asc` (A to Z) and `name_desc` (Z to A)
- `old_name_first`
- `capital_desc` and `capital_asc`
- `incorporated_desc` and `incorporated_asc`
- `status`

The backend exposes `GET /api/companies/filters` to dynamically retrieve available filter metadata (states, statuses, incorporation date bounds, and paid-up capital bounds).

When no results are found, the application explains why, shows `unfiltered_total` with a one-click option to clear filters when applicable, and displays clearly labelled alternative `suggestions`.

## Database Design

SQLite stores the seven original attributes from the supplied CSV:

| Column                | Description                      |
| --------------------- | -------------------------------- |
| `company_number`      | Unique company identifier        |
| `name`                | Current registered company name  |
| `old_name`            | Previous registered company name |
| `state`               | Registered state                 |
| `incorporated`        | Incorporation date               |
| `status`              | Current company status           |
| `paid_up_capital_inr` | Paid-up capital in INR           |

Additional normalized columns are maintained for search operations:

- `company_number_search`
- `name_search`
- `old_name_search`

Indexes on normalized search fields and `(state, status)` support database retrieval. Fuzzy matching is performed in Python using RapidFuzz.

## Project Structure

```text
filesure/
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/
│   │   │       └── search.py
│   │   ├── db/
│   │   │   └── database.py
│   │   ├── services/
│   │   │   ├── company_search.py
│   │   │   └── data_loader.py
│   │   └── main.py
│   ├── data/
│   │   ├── companies.csv
│   │   └── companies.db
│   ├── tests/
│   │   └── test_search.py
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── assets/
│   │   │   └── filesure-logo.png
│   │   ├── components/
│   │   │   ├── CompanyCard.jsx
│   │   │   ├── EmptyState.jsx
│   │   │   ├── FilterPanel.jsx
│   │   │   ├── Pagination.jsx
│   │   │   └── SearchBar.jsx
│   │   ├── constants/
│   │   │   └── indianStates.js
│   │   ├── hooks/
│   │   │   └── useCompanySearch.js
│   │   ├── services/
│   │   │   └── companyApi.js
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
│
├── ai-chats/
├── docs/
├── .gitignore
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.10+
- Node.js 20+
- npm

### 1. Clone the repository

```bash
git clone https://github.com/moonwalker199/filesure.git
cd filesure
```

### 2. Backend Setup

```bash
cd backend

python -m venv venv
.\venv\Scripts\Activate.ps1

pip install -r requirements.txt
```

Initialize the SQLite database:

```bash
python -m app.db.database
```

Start the backend:

```bash
uvicorn app.main:app --reload
```

Backend URL: `http://127.0.0.1:8000`
API documentation: `http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal:

```bash
cd frontend
npm install
```

Create a `.env` file inside `frontend/` (or rely on the Vite `/api` dev proxy):

```env
VITE_API_BASE_URL=http://127.0.0.1:8000
```

Start the frontend:

```bash
npm run dev
```

Frontend URL: `http://localhost:5173`

## API Endpoints

| Method | Endpoint                 | Description                       |
| ------ | ------------------------ | --------------------------------- |
| GET    | `/`                      | API welcome message               |
| GET    | `/health`                | Backend health check              |
| GET    | `/api/companies/search`  | Search and filter company records |
| GET    | `/api/companies/filters` | Retrieve available filter options |

Example requests:

```text
GET /api/companies/search?q=mnthan

GET /api/companies/search?q=manthan&state=Telangana&status=Active

GET /api/companies/search?q=Private&state=Maharashtra&state=Karnataka&status=Inactive&sort_by=old_name_first

GET /api/companies/filters
```

## Testing

Run the backend test suite from the `backend/` directory:

```bash
python -m pytest -v
```

Tests cover query normalization, exact/partial/fuzzy matching, previous-name searches, exact and fuzzy company-number matching, multi-select filters, sorting, filter metadata, empty-query behavior, empty-result recovery, and API endpoints.

## Deployment

The application can be deployed using separate frontend and backend services.

| Component | Suggested Platform             |
| --------- | ------------------------------ |
| Frontend  | Vercel                         |
| Backend   | Render                         |
| Database  | SQLite with persistent storage |

Configure `VITE_API_BASE_URL` with the deployed backend URL and restrict backend CORS to the deployed frontend domain.

**Note:** SQLite requires persistent storage (or re-running `python -m app.db.database` on startup/build) in the hosting environment to retain company records across restarts and redeployments.

## Future Improvements

- Indexed fuzzy candidate retrieval (e.g. SQLite FTS5 trigram or PostgreSQL `pg_trgm`) for larger datasets (1M+ records).
- Query performance benchmarking and optimization.
- Expanded automated frontend and end-to-end testing.
- Enhanced company detail views.
