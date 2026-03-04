# FastAPI Candidate Test Exam

Welcome! This repository is a coding test to evaluate your ability to build REST API endpoints using **Python** and **FastAPI**.

## Getting Started

### Option 1: GitHub Codespaces (Recommended)

1. Click the green **"Code"** button on this repository
2. Select **"Open with Codespaces"** → **"New codespace"**
3. Wait for the environment to set up (dependencies install automatically)
4. You're ready to code!

### Option 2: Local Setup

```bash
pip install -r requirements.txt
python seed_database.py
```

## Your Task

Open `app/main.py` and implement **two API endpoints** as described by the TODO comments:

### 1. `GET /products`

- Accepts an **optional** query parameter: `category` (string)
- If `category` is provided, return only products matching that category
- If `category` is not provided, return **all** products
- Response format: JSON array of product objects

```json
[
  {
    "id": 1,
    "name": "Wireless Mouse",
    "description": "Ergonomic wireless mouse with USB receiver",
    "cost": 29.99,
    "category": "Electronics"
  }
]
```

### 2. `GET /products/summary`

- Returns the **total cost** of products grouped by category
- Response format: JSON array of summary objects

```json
[
  {
    "category": "Electronics",
    "total_cost": 230.47
  }
]
```

## Available Resources

| File | Description |
|------|-------------|
| `app/main.py` | **Your workspace** — implement endpoints here |
| `app/database.py` | Database connection helper (`get_db_connection()`) |
| `app/models.py` | Pydantic models (`Product`, `CategorySummary`) |
| `seed_database.py` | Database seeding script (runs automatically) |

## Database

The SQLite database (`products.db`) contains a `products` table with the following schema:

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Primary key |
| name | TEXT | Product name |
| description | TEXT | Product description |
| cost | REAL | Product price |
| category | TEXT | Product category |

**Categories:** Electronics, Clothing, Food, Books, Sports (4 products each, 20 total)

## Testing Your Solution

Run the API server for manual testing:

```bash
uvicorn app.main:app --reload
```

Run the automated test suite to see your score:

```bash
pytest
```

The test suite will output a **score report** showing which tests passed and your total score out of 100 points.

## Scoring

| Area | Tests | Points |
|------|-------|--------|
| List Products | 7 tests | 55 pts |
| Cost Summary | 6 tests | 45 pts |
| **Total** | **13 tests** | **100 pts** |

Good luck! 🚀
