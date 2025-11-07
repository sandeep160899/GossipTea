import os
from decimal import Decimal

os.environ["DATABASE_URL"] = "sqlite:///./test_gossip.db"

import pytest
from fastapi.testclient import TestClient

from app.db import Base, engine
from app.main import app
from app.seed import seed
from app.services.pricing import calc_tax_inclusive, quantize_amount


@pytest.fixture(autouse=True)
def reset_db():
    Base.metadata.drop_all(bind=engine)
    seed()
    yield
    Base.metadata.drop_all(bind=engine)


def test_create_order_totals():
    client = TestClient(app)
    menu_resp = client.get("/menu")
    menu = menu_resp.json()

    variants = menu["variants"]
    items = {item["id"]: item for item in menu["items"]}

    line_a = variants[0]
    line_b = variants[1]

    qty_a = 2
    qty_b = 1

    def expected(variant, qty):
        item = items[variant["item_id"]]
        total = Decimal(str(variant["price_incl"])) * Decimal(qty)
        net, tax = calc_tax_inclusive(total, Decimal(str(item["tax_pct"])))
        return total, net, tax

    total_a, net_a, tax_a = expected(line_a, qty_a)
    total_b, net_b, tax_b = expected(line_b, qty_b)

    payload = {
        "order_mode": "DINE_IN",
        "table_no": "T1",
        "lines": [
            {"item_variant_id": line_a["id"], "qty": qty_a},
            {"item_variant_id": line_b["id"], "qty": qty_b},
        ],
    }

    resp = client.post("/orders", json=payload)
    assert resp.status_code == 201, resp.text
    data = resp.json()
    assert Decimal(str(data["total"])) == quantize_amount(total_a + total_b)
    assert Decimal(str(data["subtotal"])) == quantize_amount(net_a + net_b)
    assert Decimal(str(data["tax"])) == quantize_amount(tax_a + tax_b)
