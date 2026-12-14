from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
import models
import crud
from database import engine, get_db
from schemas import ProductCreate, ProductUpdate, ProductResponse


# Create database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Fertilizer Management API",
    description="API for managing fertilizer shop products and inventory",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Fertilizer Management API"
    }


@app.post("/products/", response_model=ProductResponse, status_code=201)
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_db)
):
    return crud.create_product(db, product)


@app.get("/products/", response_model=list[ProductResponse])
def read_products(
    search: str = None,
    category: str = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    return crud.get_products(db, search, category, skip, limit)


@app.get("/products/{product_id}", response_model=ProductResponse)
def read_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = crud.get_product(db, product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@app.put("/products/{product_id}", response_model=ProductResponse)
def update_product(
    product_id: int,
    product_data: ProductUpdate,
    db: Session = Depends(get_db)
):
    product = crud.update_product(db, product_id, product_data)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product


@app.delete("/products/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):
    product = crud.delete_product(db, product_id)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return {
        "message": "Product deleted successfully",
        "product_id": product_id
    }
