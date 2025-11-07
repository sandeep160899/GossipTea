"""
Order endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..crud import orders as orders_crud
from ..db import get_db
from ..schemas import CreateOrderIn, CreateOrderOut

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", response_model=CreateOrderOut, status_code=status.HTTP_201_CREATED)
def create_order(payload: CreateOrderIn, db: Session = Depends(get_db)):
    try:
        result = orders_crud.create_order(db, payload)
        db.commit()
        return result
    except ValueError as exc:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(exc)) from exc
