"""
Payment and reporting helpers.
"""

from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import Select, func, select
from sqlalchemy.orm import Session

from ..models import Order, OrderStatus, Payment, PaymentMode
from ..schemas import DayCloseOut, DaySalesSummary, PayIn, PayOut, PaymentSummary


def pay_order(db: Session, order_id: int, payload: PayIn) -> PayOut:
    order = db.get(Order, order_id)
    if not order:
        raise ValueError("Order not found")
    if order.status == OrderStatus.VOID:
        raise ValueError("Cannot pay a void order")

    total_payment = Decimal("0.00")
    for entry in payload.payments:
        total_payment += entry.amount
        payment = Payment(order_id=order.id, mode=entry.mode, amount=entry.amount)
        db.add(payment)

    if total_payment < order.total:
        raise ValueError("Insufficient payment amount")

    order.status = OrderStatus.PAID
    return PayOut(status=order.status)


def day_close(db: Session) -> DayCloseOut:
    today = date.today()
    today_str = today.isoformat()

    sales_stmt: Select = (
        select(
            func.coalesce(func.sum(Order.total), 0).label("total"),
            func.coalesce(func.sum(Order.tax), 0).label("tax"),
        )
        .where(func.date(Order.created_at) == today_str)
    )
    sales_row = db.execute(sales_stmt).one()
    sales_summary = DaySalesSummary(date=today, total=sales_row.total, tax=sales_row.tax)

    payment_stmt = (
        select(Payment.mode, func.coalesce(func.sum(Payment.amount), 0))
        .where(func.date(Payment.created_at) == today_str)
        .group_by(Payment.mode)
    )
    payment_rows = db.execute(payment_stmt).all()
    payments = [PaymentSummary(mode=row[0], amount=row[1]) for row in payment_rows]

    return DayCloseOut(sales=sales_summary, payments=payments)
