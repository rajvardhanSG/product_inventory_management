from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from models import Product
from database import session,engine
import database_models 
from sqlalchemy.orm import Session

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"]
)


database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="laptop", description="Hp's new laptop series", price=99999.99, quantity=12),
    Product(id=2, name="pen", description="Hp's new laptop series", price=99999.99, quantity=12),
    Product(id=3, name="mobil", description="Hp's new laptop series", price=99999.99, quantity=12),
    Product(id=4, name="book", description="Hp's new laptop series", price=99999.99, quantity=12)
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

@app.get("/")
async def greet():
    return "Welcome to Raj's App"

# @app.get("/products")
# async def get_all_products():
#     db = session()
#     return products

@app.get("/products/")
async def get_all_products_from_db(db: Session = Depends(get_db)):
    db_products = db.query(database_models.Product).all()

    return db_products

@app.get("/products/{p_id}")
async def get_product_by_id(p_id: int, db: Session = Depends(get_db)):
    product = db.query(database_models.Product).filter(database_models.Product.id == p_id).first()

    if product:
        return product
    else:
        return {"error": "product not found"}
    

@app.post("/products/")
async def add_product(product: Product, db: Session = Depends(get_db)):
    try:
        db.add(database_models.Product(**product.model_dump()))
        db.commit()
        return product
    except Exception as e:
        return {"error": f"Got error {e}"}

@app.put("/products/{p_id}")
async def update_product(p_id: int, product: Product, db: Session=Depends(get_db)):
    try:
        existing_product = db.query(database_models.Product).filter(database_models.Product.id == p_id).first()
    except:
        return {"error": "error while fetching product"}
    
    if existing_product:
        existing_product.name = product.name
        existing_product.description = product.description
        existing_product.price = product.price
        existing_product.quantity = product.quantity
        db.commit()
        return {"status": "product updated"}
    else:
        return {"status":"product not found"}


@app.delete("/products/{p_id}")
async def delete_product(p_id: int, db: Session=Depends(get_db)):
    try:
        existing_product = db.query(database_models.Product).filter(database_models.Product.id == p_id).first()
    except:
        return {"error": "error while fetching product"}
    
    if existing_product:
        db.delete(existing_product)
        db.commit()
        return {"status": "product deleted"}
    else:
        return {"status":"product not found"}