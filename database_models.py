from sqlalchemy import CheckConstraint, Column, Integer, Float, String
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):

    __tablename__ = "product"
    __table_args__ = (
        CheckConstraint("id > 0", name="check_product_id_positive"),
        CheckConstraint("price >= 0", name="check_product_price_nonnegative"),
        CheckConstraint("quantity >= 0", name="check_product_quantity_nonnegative"),
    )

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer)