
from sqlalchemy.orm import Session
from models import Product
from schemas import ProductCreate, ProductUpdate


# CREATE PRODUCT
def create_product(db: Session, product: ProductCreate):
    new_product = Product(**product.model_dump())

    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product


# GET ALL PRODUCTS
def get_products(
    db: Session,
    search: str = None,
    category: str = None,
    skip: int = 0,
    limit: int = 10
):
    query = db.query(Product)

    if search:
        query = query.filter(
            Product.product_name.ilike(f"%{search}%")
        )

    if category:
        query = query.filter(
            Product.category.ilike(category)
        )

    return query.offset(skip).limit(limit).all()


# GET PRODUCT BY ID
def get_product(db: Session, product_id: int):
    return db.query(Product).filter(
        Product.id == product_id
    ).first()


def replace_product(
    db: Session,
    product_id: int,
    product_data: ProductCreate
):
    product = get_product(db, product_id)

    if not product:
        return None

    update_data = product_data.model_dump()

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product


# PATCH
def update_product(
    db: Session,
    product_id: int,
    product_data: ProductUpdate
):
    product = get_product(db, product_id)

    if not product:
        return None

    update_data = product_data.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(product, key, value)

    db.commit()
    db.refresh(product)

    return product


# DELETE PRODUCT
def delete_product(db: Session, product_id: int):
    product = get_product(db, product_id)

    if not product:
        return None

    db.delete(product)
    db.commit()

    return product
