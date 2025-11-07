from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, DateTime, Table
from sqlalchemy.orm import relationship

from db import Base


class Order(Base):
    __tablename__ = "orders"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    quantity = Column(Integer)
    status = Column(String, default="pending")

    product = relationship("Product", back_populates="orders")
    shipment = relationship("Shipment", back_populates="order", uselist=False)