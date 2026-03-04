from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    description: str
    cost: float
    category: str


class CategorySummary(BaseModel):
    category: str
    total_cost: float
