from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(title="Product API")

class Product(BaseModel):
    id: int
    name: str
    price: float

products: List[Product] = []

@app.post("/products/")
def create_product(product: Product):
    products.append(product)
    return {"message": "Product added", "product": product}

@app.get("/products/")
def list_products():
    return products