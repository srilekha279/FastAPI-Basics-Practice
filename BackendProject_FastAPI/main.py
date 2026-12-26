from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to FastAPI Tutorial"

products = [
    Product(id = 1, name = "Mobile", description = "budget mobile", price = 20000.12, quantity = 1),
    Product(id = 2, name = "Laptop", description = "gaming laptop", price = 80000, quantity = 1),
    Product(id = 3, name = "Notepad", description = "notepad for rough work", price = 10.5, quantity = 1),
    Product(id = 4, name = "Headphones", description = "dolby audio headphones", price = 1000.25, quantity = 1),   
]
@app.get("/products")
def get_all_products():
    return products