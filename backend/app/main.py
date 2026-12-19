from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(
    title="FastAPI Example",
    description="This is a simple FastAPI application example.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

class ProductCreate(BaseModel):
    name: str = Field(min_length=1)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)


@app.get("/")
def root():
    return {"message": "IncidentAI is running"}


@app.get("/health")
def health_check(status: str):
    return {"status": status}


@app.post("/products", status_code=201)
def create_product(product: ProductCreate):
    return {
        "message": "Product received",
        "product": product,
    }