from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import database_models
from models import Product
from database import session, engine

app = FastAPI()

database_models.Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# list of products with 4 products like phones, laptops, pens, tables
products = [
    Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
]

def init_db():
    db = session()

    for product in products:
        db.add(database_models.Product(**product.model_dump()))

    db.commit()

init_db()

@app.get("/")
def greet():
    return "Welcome to the page !!"

@app.get("/products")
def get_all_products():
    return products

@app.put("/product")
def add_product(product: Product):
    for i in range(len(products)):
        if product.id == products[i].id:
            return "Product Already Exists..."
            
    products.append(product)

    return "Product Added..."

@app.post("/product")
def update_product(product: Product):
    for i in range(len(products)):
        if product.id == products[i].id:
            products[i] = product
            return "Product updated..."
    return "Product not found"

@app.delete("/product/{id}")
def delete_product(id: int):
    for i in range(len(products)):
        if id == products[i].id:
            products.pop(i)
            return "Product deleted..."
    return "Product not found"