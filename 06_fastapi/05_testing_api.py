# ============================================================
# 05_testing_api.py
# ------------------------------------------------------------
# FastAPI has built-in support for testing via TestClient.
# You DON'T need to run the server to test — the client
# simulates HTTP requests directly.
#
# Run tests: python -m pytest 06_fastapi/05_testing_api.py -v
# Or simply: python 06_fastapi/05_testing_api.py
# ============================================================

from fastapi.testclient import TestClient
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional


# ============================================================
# A SIMPLE APP TO TEST
# ============================================================

# We define a small app here for demonstration.
# In real projects, you'd import from your main app file.

app = FastAPI(title="Testable API")

# In-memory "database"
items: dict[int, dict] = {}
_next_id = 1


class ItemCreate(BaseModel):
    name: str
    price: float
    in_stock: bool = True


class ItemResponse(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool


@app.get("/")
def root():
    return {"message": "Hello, World!"}


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(item: ItemCreate):
    global _next_id
    new_item = {"id": _next_id, **item.model_dump()}
    items[_next_id] = new_item
    _next_id += 1
    return new_item


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    return items[item_id]


@app.get("/items", response_model=list[ItemResponse])
def list_items(in_stock_only: bool = False):
    all_items = list(items.values())
    if in_stock_only:
        return [i for i in all_items if i["in_stock"]]
    return all_items


@app.delete("/items/{item_id}", status_code=204)
def delete_item(item_id: int):
    if item_id not in items:
        raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    del items[item_id]


# ============================================================
# TESTS
# ============================================================

# TestClient wraps your FastAPI app and lets you make HTTP requests
# without starting a real server.
client = TestClient(app)


def test_root():
    """Test the root endpoint returns 200 and correct message."""
    response = client.get("/")

    # Assert HTTP status code
    assert response.status_code == 200, f"Expected 200, got {response.status_code}"

    # Assert response body
    data = response.json()
    assert data["message"] == "Hello, World!"

    print("✓ test_root passed")


def test_create_item():
    """Test creating an item returns 201 and correct data."""
    payload = {"name": "Python Book", "price": 29.99, "in_stock": True}
    response = client.post("/items", json=payload)

    assert response.status_code == 201
    data = response.json()

    # Check all fields are present and correct
    assert data["name"] == "Python Book"
    assert data["price"] == 29.99
    assert data["in_stock"] is True
    assert "id" in data   # ID should be assigned

    print(f"✓ test_create_item passed (created item id={data['id']})")
    return data["id"]  # Return for use in other tests


def test_get_item():
    """Test retrieving a specific item."""
    # First create an item
    create_response = client.post("/items", json={"name": "Test Item", "price": 9.99})
    item_id = create_response.json()["id"]

    # Now retrieve it
    response = client.get(f"/items/{item_id}")
    assert response.status_code == 200

    data = response.json()
    assert data["id"] == item_id
    assert data["name"] == "Test Item"

    print(f"✓ test_get_item passed (retrieved id={item_id})")


def test_get_item_not_found():
    """Test that getting a non-existent item returns 404."""
    response = client.get("/items/99999")

    assert response.status_code == 404
    data = response.json()

    # FastAPI puts the error message in 'detail'
    assert "not found" in data["detail"].lower()

    print("✓ test_get_item_not_found passed")


def test_list_items():
    """Test listing all items and filtering."""
    # Clear state and create fresh items
    global items, _next_id
    items.clear()
    _next_id = 1

    # Create some items
    client.post("/items", json={"name": "Item A", "price": 10.0, "in_stock": True})
    client.post("/items", json={"name": "Item B", "price": 20.0, "in_stock": False})
    client.post("/items", json={"name": "Item C", "price": 30.0, "in_stock": True})

    # List all
    response = client.get("/items")
    assert response.status_code == 200
    all_items = response.json()
    assert len(all_items) == 3

    # Filter to in-stock only
    response = client.get("/items?in_stock_only=true")
    assert response.status_code == 200
    in_stock = response.json()
    assert len(in_stock) == 2
    assert all(item["in_stock"] for item in in_stock)

    print(f"✓ test_list_items passed (total={len(all_items)}, in_stock={len(in_stock)})")


def test_delete_item():
    """Test deleting an item."""
    # Create an item
    create_resp = client.post("/items", json={"name": "To Delete", "price": 5.0})
    item_id = create_resp.json()["id"]

    # Delete it
    response = client.delete(f"/items/{item_id}")
    assert response.status_code == 204   # No Content

    # Verify it's gone
    get_response = client.get(f"/items/{item_id}")
    assert get_response.status_code == 404

    print(f"✓ test_delete_item passed (deleted id={item_id})")


def test_validation_error():
    """Test that invalid data returns 422 Unprocessable Entity."""
    # Missing required 'name' field
    response = client.post("/items", json={"price": 10.0})
    assert response.status_code == 422

    # Price as string instead of float
    response = client.post("/items", json={"name": "Book", "price": "not-a-number"})
    assert response.status_code == 422

    print("✓ test_validation_error passed")


# ============================================================
# RUN ALL TESTS
# ============================================================

def run_all_tests():
    print("\n" + "=" * 50)
    print("Running FastAPI Tests")
    print("=" * 50 + "\n")

    tests = [
        test_root,
        test_create_item,
        test_get_item,
        test_get_item_not_found,
        test_list_items,
        test_delete_item,
        test_validation_error,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"✗ {test.__name__} FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"✗ {test.__name__} ERROR: {e}")
            failed += 1

    print(f"\n{'=' * 50}")
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 50)


if __name__ == "__main__":
    run_all_tests()
