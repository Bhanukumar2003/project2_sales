from sqlalchemy import Column, Integer, String, Float, Date
from database import Base

class Sales(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True, index=True)
    product_name = Column(String(100))
    category = Column(String(100))
    quantity = Column(Integer)
    price = Column(Float)
    sale_date = Column(Date)