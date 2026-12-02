
from pydantic import BaseModel, ConfigDict, Field


# Schema for creating a fertilizer
class FertilizerCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    brand: str = Field(min_length=2, max_length=100)
    fertilizer_type: str = Field(min_length=2, max_length=50)
    price: float = Field(gt=0)


# Schema for updating selected fields
class FertilizerUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=2, max_length=100)
    brand: str | None = Field(default=None, min_length=2, max_length=100)
    fertilizer_type: str | None = Field(default=None, min_length=2, max_length=50)
    price: float | None = Field(default=None, gt=0)


# Schema for returning fertilizer details
class FertilizerResponse(BaseModel):
    id: int
    name: str
    brand: str
    fertilizer_type: str
    price: float

    model_config = ConfigDict(from_attributes=True)
