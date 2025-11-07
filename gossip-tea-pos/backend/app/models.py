"""
SQLAlchemy models for Gossip Tea POS.
"""

from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from enum import Enum
from typing import List, Optional

from sqlalchemy import (
    DECIMAL,
    Boolean,
    CheckConstraint,
    DateTime,
    Enum as SAEnum,
    ForeignKey,
    Integer,
    Numeric,
    String,
    Text,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .db import Base


class OrderMode(str, Enum):
    DINE_IN = "DINE_IN"
    TAKEAWAY = "TAKEAWAY"


class OrderStatus(str, Enum):
    OPEN = "OPEN"
    KOT_PRINTED = "KOT_PRINTED"
    PAID = "PAID"
    VOID = "VOID"


class PaymentMode(str, Enum):
    CASH = "CASH"
    UPI = "UPI"


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)

    items: Mapped[List["Item"]] = relationship("Item", back_populates="category")


class Item(Base):
    __tablename__ = "items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(150), nullable=False)
    has_sizes: Mapped[bool] = mapped_column(Boolean, default=False, nullable=False)
    tax_pct: Mapped[Decimal] = mapped_column(DECIMAL(5, 2), default=Decimal("0.00"), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True, nullable=False)

    category: Mapped["Category"] = relationship("Category", back_populates="items")
    variants: Mapped[List["ItemVariant"]] = relationship("ItemVariant", back_populates="item")


class ItemVariant(Base):
    __tablename__ = "item_variants"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("items.id"), nullable=False)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    price_incl: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)

    item: Mapped["Item"] = relationship("Item", back_populates="variants")
    order_items: Mapped[List["OrderItem"]] = relationship("OrderItem", back_populates="variant")


class Modifier(Base):
    __tablename__ = "modifiers"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    values_json: Mapped[str] = mapped_column(Text, nullable=False)


class Order(Base):
    __tablename__ = "orders"
    __table_args__ = (
        CheckConstraint("subtotal >= 0"),
        CheckConstraint("total >= 0"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_mode: Mapped[OrderMode] = mapped_column(
        SAEnum(OrderMode, native_enum=False, validate_strings=True),
        default=OrderMode.DINE_IN,
        nullable=False,
    )
    table_no: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    subtotal: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    tax: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    total: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    note: Mapped[Optional[str]] = mapped_column(String(255))
    status: Mapped[OrderStatus] = mapped_column(
        SAEnum(OrderStatus, native_enum=False, validate_strings=True),
        default=OrderStatus.OPEN,
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    items: Mapped[List["OrderItem"]] = relationship("OrderItem", back_populates="order", cascade="all, delete-orphan")
    payments: Mapped[List["Payment"]] = relationship("Payment", back_populates="order", cascade="all, delete-orphan")


class OrderItem(Base):
    __tablename__ = "order_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), nullable=False)
    item_variant_id: Mapped[int] = mapped_column(ForeignKey("item_variants.id"), nullable=False)
    qty: Mapped[int] = mapped_column(Integer, nullable=False, default=1)
    price_incl: Mapped[Decimal] = mapped_column(Numeric(10, 2), nullable=False)
    note: Mapped[Optional[str]] = mapped_column(String(255))

    order: Mapped["Order"] = relationship("Order", back_populates="items")
    variant: Mapped["ItemVariant"] = relationship("ItemVariant", back_populates="order_items")
    modifiers: Mapped[List["OrderItemMod"]] = relationship(
        "OrderItemMod", back_populates="order_item", cascade="all, delete-orphan"
    )


class OrderItemMod(Base):
    __tablename__ = "order_item_mods"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_item_id: Mapped[int] = mapped_column(ForeignKey("order_items.id"), nullable=False)
    modifier_name: Mapped[str] = mapped_column(String(100), nullable=False)
    modifier_value: Mapped[str] = mapped_column(String(100), nullable=False)

    order_item: Mapped["OrderItem"] = relationship("OrderItem", back_populates="modifiers")


class Payment(Base):
    __tablename__ = "payments"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    order_id: Mapped[int] = mapped_column(ForeignKey("orders.id"), nullable=False)
    mode: Mapped[PaymentMode] = mapped_column(
        SAEnum(PaymentMode, native_enum=False, validate_strings=True),
        nullable=False,
    )
    amount: Mapped[Decimal] = mapped_column(Numeric(12, 2), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    order: Mapped["Order"] = relationship("Order", back_populates="payments")
