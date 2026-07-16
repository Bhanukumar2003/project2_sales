from sqlalchemy.orm import Session
import models


def get_all_sales(db: Session):
    return db.query(models.Sales).all()


def get_sales_by_category(db: Session, category: str):
    return db.query(models.Sales).filter(models.Sales.category == category).all()


def create_sale(db: Session, sale):
    db_sale = models.Sales(**sale.dict())
    db.add(db_sale)
    db.commit()
    db.refresh(db_sale)
    return db_sale


def get_total_revenue(db: Session):
    sales = db.query(models.Sales).all()
    total = 0

    for s in sales:
        total += s.quantity * s.price

    return {"total_revenue": total}