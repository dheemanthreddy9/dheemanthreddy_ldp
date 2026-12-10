
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


class ProductCreate(BaseModel):
    product_name: str = Field(min_length=2, max_length=100)
    company: str = Field(min_length=2, max_length=100)
    category: str
    price: float = Field(gt=0)
    quantity: int = Field(ge=0)
    description: Optional[str] = None


class ProductUpdate(BaseModel):
    product_name: Optional[str] = Field(default=None, min_length=2, max_length=100)
    company: Optional[str] = Field(default=None, min_length=2, max_length=100)
    category: Optional[str] = None
    price: Optional[float] = Field(default=None, gt=0)
    quantity: Optional[int] = Field(default=None, ge=0)
    description: Optional[str] = None


class ProductResponse(ProductCreate):
    id: int

    model_config = ConfigDict(from_attributes=True)
