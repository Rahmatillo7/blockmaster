from sqlalchemy import Column, Integer, String, Float, ForeignKey, Boolean, DateTime, Table
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

product_material_table = Table(
    'product_material_link',
    Base.metadata,
    Column('product_id', Integer, ForeignKey('products.id'), primary_key=True),
    Column('material_id', Integer, ForeignKey('raw_materials.id'), primary_key=True)
)









class RawMaterial(Base):
    __tablename__ = "raw_materials"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    quantity = Column(Integer, default=0)
    supplier_id = Column(Integer, ForeignKey("suppliers.id"))

    supplier = relationship("Supplier", back_populates="raw_materials")
    products = relationship("Product", secondary=product_material_table, back_populates="raw_materials")

class Production(Base):
    __tablename__ = "production"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id"))
    machine_id = Column(Integer, ForeignKey("machines.id"))
    quantity = Column(Integer)
    date = Column(DateTime, default=datetime.utcnow)

    product = relationship("Product", back_populates="productions")
    machine = relationship("Machine", back_populates="productions")

class Machine(Base):
    __tablename__ = "machines"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True)
    status = Column(String, default="operational")

    productions = relationship("Production", back_populates="machine")

class Employee(Base):
    __tablename__ = "employees"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    position = Column(String)  # worker, manager, supervisor
    hire_date = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="employee")
