from fastapi import FastAPI
from .routers import category, product

app = FastAPI()

app.include_router(category.router, prefix="/api")
app.include_router(product.router, prefix="/api")