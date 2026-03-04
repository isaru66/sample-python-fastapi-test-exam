from fastapi import FastAPI, Query
from typing import List, Optional

from app import database, models


app = FastAPI(
    title="Product API",
    description="FastAPI Candidate Test - Implement the endpoints below",
)


# ---------------------------------------------------------------------------
# Product listing endpoint
#
# Implements GET /products:
#   - Accepts optional query parameter `category` (string).
#   - When provided, restricts results to that category. Otherwise returns all
#     products.
#   - Uses the SQLite connection factory from `app.database` and the
#     `Product` pydantic model defined in `app.models` for response validation.
#
# Summary endpoint
#
# Implements GET /products/summary:
#   - Aggregates total cost by category using a SQL GROUP BY query.
#   - Returns a list of `CategorySummary` models.
# ---------------------------------------------------------------------------

@app.get("/products", response_model=List[models.Product])
def list_products(category: Optional[str] = Query(None, description="Filter by category")):
    """Return products optionally filtered by category."""

    # obtain a database connection from the mounted module
    conn = database.get_db_connection()
    cursor = conn.cursor()

    if category:
        cursor.execute(
            "SELECT id, name, description, cost, category FROM products WHERE category = ?",
            (category,),
        )
    else:
        cursor.execute("SELECT id, name, description, cost, category FROM products")

    rows = cursor.fetchall()
    conn.close()

    # convert each sqlite3.Row to dict and then to Product model
    products = [models.Product(**dict(row)) for row in rows]
    return products


@app.get("/products/summary", response_model=List[models.CategorySummary])
def products_summary():
    """Return total cost grouped by product category."""

    conn = database.get_db_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT category, SUM(cost) as total_cost FROM products GROUP BY category"
    )
    rows = cursor.fetchall()
    conn.close()

    summary = [models.CategorySummary(category=row["category"], total_cost=row["total_cost"]) for row in rows]
    return summary
