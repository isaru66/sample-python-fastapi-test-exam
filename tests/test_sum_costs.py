"""Tests for GET /products/summary endpoint."""

import pytest

POINTS = {
    "test_summary_endpoint_returns_200": 5,
    "test_returns_summary_for_all_categories": 10,
    "test_summary_contains_required_fields": 10,
    "test_correct_total_cost_for_electronics": 10,
    "test_correct_total_cost_for_food": 5,
    "test_number_of_categories": 5,
}

# Pre-calculated expected totals from seed data
EXPECTED_TOTALS = {
    "Electronics": 230.47,
    "Clothing": 279.96,
    "Food": 51.47,
    "Books": 162.96,
    "Sports": 70.96,
}


class TestSumCosts:
    """Test suite for the product cost summary endpoint."""

    def test_summary_endpoint_returns_200(self, client):
        """GET /products/summary should return 200 OK."""
        response = client.get("/products/summary")
        assert response.status_code == 200

    def test_returns_summary_for_all_categories(self, client):
        """GET /products/summary should return entries for all categories."""
        response = client.get("/products/summary")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        categories = {item["category"] for item in data}
        for expected_cat in EXPECTED_TOTALS:
            assert expected_cat in categories

    def test_summary_contains_required_fields(self, client):
        """Each summary entry should have category and total_cost."""
        response = client.get("/products/summary")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        for item in data:
            assert "category" in item
            assert "total_cost" in item

    def test_correct_total_cost_for_electronics(self, client):
        """Total cost for Electronics should be 230.47."""
        response = client.get("/products/summary")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        electronics = next(
            (item for item in data if item["category"] == "Electronics"), None
        )
        assert electronics is not None
        assert round(electronics["total_cost"], 2) == 230.47

    def test_correct_total_cost_for_food(self, client):
        """Total cost for Food should be 51.47."""
        response = client.get("/products/summary")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        food = next((item for item in data if item["category"] == "Food"), None)
        assert food is not None
        assert round(food["total_cost"], 2) == 51.47

    def test_number_of_categories(self, client):
        """Number of summary entries should match number of distinct categories."""
        response = client.get("/products/summary")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 5
