"""
Pydantic schemas for API IO.
"""

from __future__ import annotations

from datetime import datetime, date
from decimal import Decimal
from typing import List, Optional

from pydantic import BaseModel, Field, conint

from .models import OrderMode, OrderStatus, PaymentMode


class CategoryOut(BaseModel):
    id: int
    name: str

    model_config = {"from_attributes": True}


class ItemOut(BaseModel):
    id: int
    category_id: int
    name: str
    has_sizes: bool
    tax_pct: Decimal
    is_active: bool

    model_config = {"from_attributes": True}


class ItemVariantOut(BaseModel):
    id: int
    item_id: int
    name: str
    price_incl: Decimal

    model_config = {"from_attributes": True}


class ModifierOut(BaseModel):
    id: int
    name: str
    values_json: str

    model_config = {"from_attributes": True}


class MenuOut(BaseModel):
    categories: List[CategoryOut]
    items: List[ItemOut]
    variants: List[ItemVariantOut]
    modifiers: List[ModifierOut]


class CreateOrderLineMod(BaseModel):
    name: str
    value: str


class CreateOrderLine(BaseModel):
    item_variant_id: int
    qty: conint(ge=1) = 1
    note: Optional[str] = None
    mods: Optional[List[CreateOrderLineMod]] = None


class CreateOrderIn(BaseModel):
    order_mode: OrderMode
    table_no: Optional[str] = None
    lines: List[CreateOrderLine]
    note: Optional[str] = None


class CreateOrderOut(BaseModel):
    order_id: int
    subtotal: Decimal
    tax: Decimal
    total: Decimal


class PaymentIn(BaseModel):
    mode: PaymentMode
    amount: Decimal = Field(gt=0)


class PayIn(BaseModel):
    payments: List[PaymentIn]


class PayOut(BaseModel):
    status: OrderStatus


class PaymentSummary(BaseModel):
    mode: PaymentMode
    amount: Decimal


class DaySalesSummary(BaseModel):
    date: date
    total: Decimal
    tax: Decimal


class DayCloseOut(BaseModel):
    sales: DaySalesSummary
    payments: List[PaymentSummary]
