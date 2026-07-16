from pydantic import BaseModel
from datetime import date

class SaleCreate(BaseModel):
    product_name: str
    category: str
    quantity: int
    price: float
    sale_date: date


class SaleResponse(SaleCreate):
    id: int

    model_config = {
        "from_attributes": True
    }