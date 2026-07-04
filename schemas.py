from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class EcomCartItems(BaseModel):
    cart_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadEcomCartItems(BaseModel):
    cart_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EcomCarts(BaseModel):
    user_id: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEcomCarts(BaseModel):
    user_id: int
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EcomOrderItems(BaseModel):
    order_id: int
    product_id: Optional[Union[int, float]]=None
    product_name: str
    unit_price: float
    quantity: int


class ReadEcomOrderItems(BaseModel):
    order_id: int
    product_id: Optional[Union[int, float]]=None
    product_name: str
    unit_price: float
    quantity: int
    class Config:
        from_attributes = True


class EcomOrders(BaseModel):
    user_id: int
    status: Optional[str]=None
    total_price: float
    shipping_address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEcomOrders(BaseModel):
    user_id: int
    status: Optional[str]=None
    total_price: float
    shipping_address: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class EcomProducts(BaseModel):
    product_name: str
    description: Optional[str]=None
    price: float
    category: Optional[str]=None
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadEcomProducts(BaseModel):
    product_name: str
    description: Optional[str]=None
    price: float
    category: Optional[str]=None
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    role: Optional[str]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    role: Optional[str]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostEcomOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Optional[Union[int, float]]=None
    product_name: str = Field(..., max_length=255)
    unit_price: Any = Field(...)
    quantity: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PutEcomOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    product_id: Optional[Union[int, float]]=None
    product_name: str = Field(..., max_length=255)
    unit_price: Any = Field(...)
    quantity: Union[int, float] = Field(...)

    class Config:
        from_attributes = True



class PostEcomCarts(BaseModel):
    user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEcomCartsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    role: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    role: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEcomProducts(BaseModel):
    product_name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    category: Optional[str]=None
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEcomProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    category: Optional[str]=None
    image_url: Optional[str]=None
    stock_quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEcomCartItems(BaseModel):
    cart_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEcomCartItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    cart_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEcomOrders(BaseModel):
    user_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    total_price: Any = Field(...)
    shipping_address: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEcomOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    status: Optional[str]=None
    total_price: Any = Field(...)
    shipping_address: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetEcomOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_ecom_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEcomOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ecom_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEcomCartsIdQueryParams(BaseModel):
    """Query parameter validation for get_ecom_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEcomProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_ecom_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEcomProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ecom_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEcomCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_ecom_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEcomCartItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ecom_cart_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetEcomOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_ecom_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEcomOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_ecom_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEcomCartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_ecom_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
