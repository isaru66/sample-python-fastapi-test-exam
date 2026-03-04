from fastapi import FastAPI

app = FastAPI(
    title="Product API",
    description="FastAPI Candidate Test - Implement the endpoints below",
)


# ---------------------------------------------------------------------------
# TODO: Implement the following two endpoints.
#
# 1) GET /products
#    - Accept an optional query parameter: category (str)
#    - If category is provided, return only products matching that category
#    - If category is not provided, return all products
#    - Return a JSON array of product objects:
#      [{"id": 1, "name": "...", "description": "...", "cost": 0.0, "category": "..."}, ...]
#
# 2) GET /products/summary
#    - Return the total cost of products grouped by category
#    - Return a JSON array of summary objects:
#      [{"category": "Electronics", "total_cost": 1234.56}, ...]
#
# Hints:
#   - Use app.database.get_db_connection() to get a SQLite connection
#   - The database table is called "products" with columns:
#     id, name, description, cost, category
#   - Use app.models.Product and app.models.CategorySummary as response models
#   - Check out FastAPI docs: https://fastapi.tiangolo.com/
# ---------------------------------------------------------------------------
