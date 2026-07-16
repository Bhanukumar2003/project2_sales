from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
import crud
import database
import schemas

router = APIRouter()


def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Get all existing data
@router.get("/sales")
def get_sales(db: Session = Depends(get_db)):
    return crud.get_all_sales(db)


# Filter data
@router.get("/sales/category/{category}")
def get_sales_by_category(category: str, db: Session = Depends(get_db)):
    return crud.get_sales_by_category(db, category)


# Add new data
@router.post("/sales")
def create_sale(sale: schemas.SaleCreate, db: Session = Depends(get_db)):
    return crud.create_sale(db, sale)


# Analytics
@router.get("/revenue")
def get_revenue(db: Session = Depends(get_db)):
    return crud.get_total_revenue(db)