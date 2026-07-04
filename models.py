from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text as text_sql, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class EcomCartItems(Base):
    __tablename__ = "ecom_cart_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    cart_id = Column(Integer)
    product_id = Column(Integer)
    quantity = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EcomCarts(Base):
    __tablename__ = "ecom_carts"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EcomOrderItems(Base):
    __tablename__ = "ecom_order_items"

    id = Column(Integer, primary_key=True, autoincrement=True)
    order_id = Column(Integer)
    product_id = Column(Integer, nullable=True)
    product_name = Column(String)
    unit_price = Column(Float)
    quantity = Column(Integer)


class EcomOrders(Base):
    __tablename__ = "ecom_orders"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    status = Column(String, nullable=True)
    total_price = Column(Float)
    shipping_address = Column(String, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class EcomProducts(Base):
    __tablename__ = "ecom_products"

    id = Column(Integer, primary_key=True, autoincrement=True)
    product_name = Column(String)
    description = Column(String, nullable=True)
    price = Column(Float)
    category = Column(String, nullable=True)
    image_url = Column(String, nullable=True)
    stock_quantity = Column(Integer, nullable=True)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class UserProfiles(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer)
    full_name = Column(String, nullable=True)
    role = Column(String, nullable=True)
    updated_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


class Users(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String)
    password = Column(String)
    created_at_dt = Column(DateTime, nullable=True, server_default=text_sql("now()"))


