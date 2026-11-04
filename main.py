from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import database_models
from models import Product
from database import session, engine
from sqlalchemy.orm import Session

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

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()

def init_db():
    db = session()
    count = db.query(database_models.Product).count()

    if count == 0:
        for product in products:
            db.add(database_models.Product(**product.model_dump()))

        db.commit()

init_db()

def find_product_by_id(id: int, db: Session):
    return db.query(database_models.Product).filter(database_models.Product.id == id).first()

@app.get("/products")
def get_all_products(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()
    return db_products

@app.get("/products/{id}")
def get_product_by_id(id: int, db: Session = Depends(get_db)):
    db_product = find_product_by_id(id=id, db=db)

    if db_product:
        return db_product
    
    raise HTTPException(status_code=404, detail="Product not found")

@app.post("/products")
def add_product(product: Product, db: Session = Depends(get_db)):
    db_product = find_product_by_id(id=product.id, db=db)
        
    if db_product:
        raise HTTPException(status_code=409, detail="Product Already Exists...") 
            
    db.add(database_models.Product(**product.model_dump()))
    db.commit()

    return {"message": "Product Added..."}

@app.put("/products")
def update_product(product: Product, db: Session = Depends(get_db)):
    db_product = find_product_by_id(id=product.id, db=db)
            
    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found")
    
    db_product.name = product.name
    db_product.description = product.description
    db_product.price = product.price
    db_product.quantity = product.quantity

    db.commit()
    db.refresh(db_product)

    return {"message": "Product updated..."}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):
    db_product = find_product_by_id(id=id, db=db)

    if not db_product:
        raise HTTPException(status_code=404, detail="Product not found") 

    db.delete(db_product)
    db.commit()

    return { "message": "Product deleted..."}