"""
Order CRUD helpers.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Dict, Sequence

from sqlalchemy import select
from sqlalchemy.orm import Session, joinedload

from ..models import Order, OrderItem, OrderItemMod, OrderMode, OrderStatus, ItemVariant
from ..schemas import CreateOrderIn, CreateOrderOut
from ..services.inventory import reserve_ingredients
from ..services.pricing import calc_tax_inclusive, quantize_amount


def _variant_map(db: Session, variant_ids: Sequence[int]) -> Dict[int, ItemVariant]:
    if not variant_ids:
        return {}
    stmt = select(ItemVariant).options(joinedload(ItemVariant.item)).where(ItemVariant.id.in_(variant_ids))
    variants = db.scalars(stmt).all()
    return {variant.id: variant for variant in variants}


def create_order(db: Session, payload: CreateOrderIn) -> CreateOrderOut:
    if not payload.lines:
        raise ValueError("Order requires at least one line")

    variant_ids = [line.item_variant_id for line in payload.lines]
    variants = _variant_map(db, variant_ids)
    missing = [vid for vid in variant_ids if vid not in variants]
    if missing:
        raise ValueError(f"Unknown item_variant_id(s): {missing}")

    subtotal = Decimal("0.00")
    total_tax = Decimal("0.00")
    total_amount = Decimal("0.00")
    order_items: list[OrderItem] = []

    for line in payload.lines:
        variant = variants[line.item_variant_id]
        qty = Decimal(line.qty)
        line_total = Decimal(variant.price_incl) * qty
        net, tax = calc_tax_inclusive(line_total, variant.item.tax_pct)
        subtotal += net
        total_tax += tax
        total_amount += line_total

        order_item = OrderItem(
            variant=variant,
            qty=int(line.qty),
            price_incl=quantize_amount(line_total),
            note=line.note,
        )

        if line.mods:
            order_item.modifiers = [
                OrderItemMod(modifier_name=mod.name, modifier_value=mod.value) for mod in line.mods
            ]
        order_items.append(order_item)

    order = Order(
        order_mode=payload.order_mode or OrderMode.DINE_IN,
        table_no=payload.table_no,
        subtotal=quantize_amount(subtotal),
        tax=quantize_amount(total_tax),
        total=quantize_amount(total_amount),
        note=payload.note,
        status=OrderStatus.OPEN,
        items=order_items,
    )

    db.add(order)
    db.flush()
    reserve_ingredients(order.id)
    return CreateOrderOut(order_id=order.id, subtotal=order.subtotal, tax=order.tax, total=order.total)
