from pydantic import BaseModel, ConfigDict

# -------- Category --------
class CategoryBase(BaseModel):
    name: str

class CategoryCreate(CategoryBase):
    pass

class CategoryResponse(CategoryBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# -------- Product --------
class ProductBase(BaseModel):
    name: str
    price: int
    category_id: int

class ProductCreate(ProductBase):
    pass

class ProductResponse(BaseModel):
    id: int
    name: str
    price: int
    category: CategoryResponse
    model_config = ConfigDict(from_attributes=True)