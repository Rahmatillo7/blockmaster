from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, DateTime, Table
from sqlalchemy.orm import relationship
from db import Base


class Shipment(Base):
    __tablename__ = "shipment"
    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"))
    address = Column(String)
    status = Column(String, default="preparing")

    order = relationship("Order", back_populates="shipment")