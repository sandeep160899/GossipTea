"""
Seed starter data for Gossip Tea POS.
"""

from __future__ import annotations

import json
from decimal import Decimal

from sqlalchemy import select

from .db import Base, engine, session_scope
from .models import Category, Item, ItemVariant, Modifier


def seed() -> None:
    Base.metadata.create_all(bind=engine)
    with session_scope() as session:
        existing = session.scalar(select(Category).limit(1))
        if existing:
            return

        categories = {
            name: Category(name=name)
            for name in ["Tea", "Special Tea", "Cold", "Snacks"]
        }
        session.add_all(categories.values())
        session.flush()

        items = {
            "Masala Tea": Item(
                category_id=categories["Tea"].id, name="Masala Tea", has_sizes=True, tax_pct=Decimal("5.00")
            ),
            "Ginger Tea": Item(
                category_id=categories["Tea"].id, name="Ginger Tea", has_sizes=True, tax_pct=Decimal("5.00")
            ),
            "Elaichi Tea": Item(
                category_id=categories["Tea"].id, name="Elaichi Tea", has_sizes=True, tax_pct=Decimal("5.00")
            ),
            "Iced Lemon Tea": Item(
                category_id=categories["Cold"].id, name="Iced Lemon Tea", has_sizes=False, tax_pct=Decimal("5.00")
            ),
            "Bun Maska": Item(
                category_id=categories["Snacks"].id, name="Bun Maska", has_sizes=False, tax_pct=Decimal("5.00")
            ),
            "Samosa": Item(
                category_id=categories["Snacks"].id, name="Samosa", has_sizes=False, tax_pct=Decimal("5.00")
            ),
        }
        session.add_all(items.values())
        session.flush()

        def size_variants(item_key: str):
            return [
                ItemVariant(item_id=items[item_key].id, name="Small", price_incl=Decimal("12.00")),
                ItemVariant(item_id=items[item_key].id, name="Medium", price_incl=Decimal("15.00")),
                ItemVariant(item_id=items[item_key].id, name="Large", price_incl=Decimal("20.00")),
            ]

        variants = []
        for hot_item in ["Masala Tea", "Ginger Tea", "Elaichi Tea"]:
            variants.extend(size_variants(hot_item))

        variants.extend(
            [
                ItemVariant(item_id=items["Iced Lemon Tea"].id, name="Regular", price_incl=Decimal("25.00")),
                ItemVariant(item_id=items["Bun Maska"].id, name="Regular", price_incl=Decimal("18.00")),
                ItemVariant(item_id=items["Samosa"].id, name="Regular", price_incl=Decimal("15.00")),
            ]
        )
        session.add_all(variants)

        modifiers = [
            Modifier(name="Sugar", values_json=json.dumps(["Normal", "Less", "No"])),
            Modifier(name="Strength", values_json=json.dumps(["Light", "Normal", "Strong"])),
            Modifier(name="Milk", values_json=json.dumps(["Regular", "Lite"])),
        ]
        session.add_all(modifiers)


if __name__ == "__main__":
    seed()
