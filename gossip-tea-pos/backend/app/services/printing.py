"""
Helpers to build HTML for thermal (80mm) prints.
"""

from __future__ import annotations

from datetime import datetime
from typing import Iterable

from ..models import Order, OrderItem


def _format_items(items: Iterable[OrderItem]) -> str:
    rows = []
    for item in items:
        line = f"<tr><td>{item.variant.item.name} {item.variant.name}</td><td>{item.qty}</td><td>{item.price_incl:.2f}</td></tr>"
        rows.append(line)
    return "".join(rows)


def render_bill(order: Order) -> str:
    """Return minimal HTML snippet for the final bill."""
    items_html = _format_items(order.items)
    timestamp = datetime.utcnow().strftime("%Y-%m-%d %H:%M")
    return f"""
    <div class='bill'>
        <h2>Gossip Tea</h2>
        <p>Mode: {order.order_mode} | Table: {order.table_no or '-'}</p>
        <p>{timestamp}</p>
        <table><tbody>{items_html}</tbody></table>
        <p>Subtotal: {order.subtotal:.2f}</p>
        <p>Tax: {order.tax:.2f}</p>
        <p>Total: {order.total:.2f}</p>
    </div>
    """


def render_kot(order: Order) -> str:
    """Return HTML snippet for a Kitchen Order Ticket."""
    items_html = _format_items(order.items)
    return f"""
    <div class='kot'>
        <h3>KOT - Table {order.table_no or '-'} ({order.order_mode})</h3>
        <table><tbody>{items_html}</tbody></table>
        <p>Note: {order.note or '-'}</p>
    </div>
    """
