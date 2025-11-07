"""
CRUD helpers for menu resources.
"""

from __future__ import annotations

from sqlalchemy import select
from sqlalchemy.orm import Session

from ..models import Category, Item, ItemVariant, Modifier


def fetch_menu(db: Session):
    categories = db.scalars(select(Category).order_by(Category.name)).all()
    items = db.scalars(select(Item).order_by(Item.name)).all()
    variants = db.scalars(select(ItemVariant).order_by(ItemVariant.name)).all()
    modifiers = db.scalars(select(Modifier).order_by(Modifier.name)).all()
    return categories, items, variants, modifiers
