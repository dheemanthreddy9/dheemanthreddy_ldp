
from fastapi import FastAPI, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_

import models
import schemas
from database import engine, get_db


app = FastAPI(title="Fertilizer Management API")

models.Base.metadata.create_all(bind=engine)


# CREATE - Insert a fertilizer
@app.post(
    "/fertilizers",
    response_model=schemas.FertilizerResponse,
    status_code=status.HTTP_201_CREATED
)
def create_fertilizer(
    fertilizer: schemas.FertilizerCreate,
    db: Session = Depends(get_db)
):
    new_fertilizer = models.Fertilizer(**fertilizer.model_dump())

    db.add(new_fertilizer)
    db.commit()
    db.refresh(new_fertilizer)

    return new_fertilizer


# READ - Retrieve fertilizers with search, filtering and pagination
@app.get(
    "/fertilizers",
    response_model=list[schemas.FertilizerResponse]
)
def get_all_fertilizers(
    search: str | None = None,
    fertilizer_type: str | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db)
):
    query = db.query(models.Fertilizer)

    if search:
        query = query.filter(
            or_(
                models.Fertilizer.name.ilike(f"%{search}%"),
                models.Fertilizer.brand.ilike(f"%{search}%")
            )
        )

    if fertilizer_type:
        query = query.filter(
            models.Fertilizer.fertilizer_type == fertilizer_type
        )

    return query.offset(skip).limit(limit).all()


# READ - Retrieve a fertilizer by ID
@app.get(
    "/fertilizers/{fertilizer_id}",
    response_model=schemas.FertilizerResponse
)
def get_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db)
):
    fertilizer = db.query(models.Fertilizer).filter(
        models.Fertilizer.id == fertilizer_id
    ).first()

    if fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found"
        )

    return fertilizer


# UPDATE - Update the complete fertilizer record
@app.put(
    "/fertilizers/{fertilizer_id}",
    response_model=schemas.FertilizerResponse
)
def update_fertilizer(
    fertilizer_id: int,
    fertilizer: schemas.FertilizerCreate,
    db: Session = Depends(get_db)
):
    db_fertilizer = db.query(models.Fertilizer).filter(
        models.Fertilizer.id == fertilizer_id
    ).first()

    if db_fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found"
        )

    for key, value in fertilizer.model_dump().items():
        setattr(db_fertilizer, key, value)

    db.commit()
    db.refresh(db_fertilizer)

    return db_fertilizer


# PATCH - Update selected fertilizer fields
@app.patch(
    "/fertilizers/{fertilizer_id}",
    response_model=schemas.FertilizerResponse
)
def patch_fertilizer(
    fertilizer_id: int,
    fertilizer: schemas.FertilizerUpdate,
    db: Session = Depends(get_db)
):
    db_fertilizer = db.query(models.Fertilizer).filter(
        models.Fertilizer.id == fertilizer_id
    ).first()

    if db_fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found"
        )

    update_data = fertilizer.model_dump(exclude_unset=True)

    if not update_data:
        raise HTTPException(
            status_code=400,
            detail="At least one field must be provided"
        )

    for key, value in update_data.items():
        setattr(db_fertilizer, key, value)

    db.commit()
    db.refresh(db_fertilizer)

    return db_fertilizer


# DELETE - Delete a fertilizer
@app.delete("/fertilizers/{fertilizer_id}")
def delete_fertilizer(
    fertilizer_id: int,
    db: Session = Depends(get_db)
):
    fertilizer = db.query(models.Fertilizer).filter(
        models.Fertilizer.id == fertilizer_id
    ).first()

    if fertilizer is None:
        raise HTTPException(
            status_code=404,
            detail="Fertilizer not found"
        )

    db.delete(fertilizer)
    db.commit()

    return {"message": "Fertilizer deleted successfully"}
