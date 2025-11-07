"""
Reporting endpoints.
"""

from __future__ import annotations

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from ..crud import payments as payments_crud
from ..db import get_db
from ..schemas import DayCloseOut

router = APIRouter(prefix="/reports", tags=["reports"])


@router.get("/dayclose", response_model=DayCloseOut)
def day_close(db: Session = Depends(get_db)):
    return payments_crud.day_close(db)
