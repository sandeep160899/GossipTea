import os

os.environ["DATABASE_URL"] = "sqlite:///./test_gossip.db"

from fastapi.testclient import TestClient
import pytest

from app.db import Base, engine
from app.main import app
from app.seed import seed


@pytest.fixture(scope="module", autouse=True)
def setup_db():
    Base.metadata.drop_all(bind=engine)
    seed()
    yield
    Base.metadata.drop_all(bind=engine)


def test_menu_has_data():
    client = TestClient(app)
    response = client.get("/menu")
    assert response.status_code == 200
    body = response.json()
    assert len(body["categories"]) >= 1
    assert len(body["items"]) >= 1
