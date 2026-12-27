from fastapi import FastAPI
from models import Product

app = FastAPI()

@app.get("/")
def greet():
    return "Welcome to FastAPI Tutorial"

products = [
    Product(id = 1, name = "Mobile", description = "budget mobile", price = 20000.12, quantity = 1),
    Product(id = 2, name = "Laptop", description = "gaming laptop", price = 80000, quantity = 1),
    Product(id = 5, name = "Notepad", description = "notepad for rough work", price = 10.5, quantity = 1),
    Product(id = 6, name = "Headphones", description = "dolby audio headphones", price = 1000.25, quantity = 1),   
]

# Get all products
@app.get("/products")
def get_all_products():
    return products

# Get product by id
# Read
@app.get("/product/{id}")
def get_product_by_id(id: int):
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         return products[i]
    # return "Product not found"
    for product in products:
        if product.id  == id:
            return product
    return "Product not found"

# Add product
# Create
@app.post("/product")
def add_product(product: Product):
    products.append(product)
    return "product added successfully"

# Modify product
# Update
@app.put("/product")
def update_product(id: int, product: Product):
    for i in range(len(products)):
        if products[i].id == id:
            products[i] = product
            return "product updated successfully"
    return "Product not found"

# Remove the product
# Delete
@app.delete("/product")
def delete_product(id: int):
    for product in products:
        if product.id == id:
            products.remove(product)
    # for i in range(len(products)):
    #     if products[i].id == id:
    #         del products[i]
            return "Product deleted successfully"
    return "Product not found"

# Approach - How to delete
# for product in products	- products.remove(product)
# for i in range(len(products)) - 	del products[i]
# The difference is that for product in products gives you the product object, whereas for i in range(len(products)) gives you its index.