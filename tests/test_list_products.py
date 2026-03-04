"""Tests for GET /products endpoint."""

import pytest

POINTS = {
    "test_products_endpoint_returns_200": 5,
    "test_returns_all_products": 10,
    "test_filter_by_electronics": 10,
    "test_filter_by_books": 10,
    "test_nonexistent_category_returns_empty": 5,
    "test_response_contains_required_fields": 10,
    "test_filtered_products_have_correct_category": 5,
}


class TestListProducts:
    """Test suite for the list products endpoint."""

    def test_products_endpoint_returns_200(self, client):
        """GET /products should return 200 OK."""
        response = client.get("/products")
        assert response.status_code == 200

    def test_returns_all_products(self, client):
        """GET /products should return all 20 products when no filter."""
        response = client.get("/products")
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 20

    def test_filter_by_electronics(self, client):
        """GET /products?category=Electronics should return 4 products."""
        response = client.get("/products", params={"category": "Electronics"})
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 4

    def test_filter_by_books(self, client):
        """GET /products?category=Books should return 4 products."""
        response = client.get("/products", params={"category": "Books"})
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 4

    def test_nonexistent_category_returns_empty(self, client):
        """GET /products?category=NonExistent should return empty list."""
        response = client.get("/products", params={"category": "NonExistent"})
        data = response.json()
        assert isinstance(data, list)
        assert len(data) == 0

    def test_response_contains_required_fields(self, client):
        """Each product should have id, name, description, cost, category."""
        response = client.get("/products")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        required_fields = {"id", "name", "description", "cost", "category"}
        for product in data:
            assert required_fields.issubset(product.keys())

    def test_filtered_products_have_correct_category(self, client):
        """All returned products should match the requested category."""
        response = client.get("/products", params={"category": "Food"})
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)
        assert len(data) > 0
        for product in data:
            assert product["category"] == "Food"
