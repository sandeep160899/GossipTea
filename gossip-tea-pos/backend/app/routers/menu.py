"""
Menu endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..crud import items as items_crud
from ..db import get_db
from ..schemas import MenuOut

router = APIRouter()


@router.get("/menu", response_model=MenuOut)
def get_menu(db: Session = Depends(get_db)):
    categories, products, variants, modifiers = items_crud.fetch_menu(db)
    return MenuOut(
        categories=categories,
        items=products,
        variants=variants,
        modifiers=modifiers,
    )
