"""
Payment endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from ..crud import payments as payments_crud
from ..db import get_db
from ..schemas import PayIn, PayOut

router = APIRouter(prefix="/orders", tags=["payments"])


@router.post("/{order_id}/pay", response_model=PayOut)
def pay_order(order_id: int, payload: PayIn, db: Session = Depends(get_db)):
    try:
        result = payments_crud.pay_order(db, order_id, payload)
        db.commit()
        return result
    except ValueError as exc:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(exc)) from exc
