from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, DateTime, Table
from sqlalchemy.orm import relationship

from db import Base


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    description = Column(String)
    price = Column(Float)
    quantity = Column(Integer, default=0)

    orders = relationship("Order", back_populates="product")
    inventory_logs = relationship("InventoryLog", back_populates="product")
    raw_materials = relationship("RawMaterial", secondary=product_material_table, back_populates="products")
    productions = relationship("Production", back_populates="product")