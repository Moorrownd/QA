import pytest
import json
import sys 
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from utils.api_client import ApiClient
from utils.validators import validate_product_fields

with open("data/test_data.json", encoding="utf-8") as f:
    _data = json.load(f)

valid_product     = _data["valid_product"]
boundary_products = _data["boundary_products"]
invalid_products  = _data["invalid_products"]

@pytest.fixture
def cleanup_products():
    to_delete = []
    yield to_delete
    for pid in to_delete:
        ApiClient.delete_product(pid)

def test_add_valid_product(cleanup_products):
    product = valid_product.copy()
    resp = ApiClient.add_product(product)
    assert resp.status_code == 200, resp.text
    jr = resp.json()
    assert "id" in jr and jr["status"] == 1

    pid = jr["id"]
    cleanup_products.append(pid)

    products = ApiClient.get_products().json()
    added = next((p for p in products if str(p["id"]) == str(pid)), None)
    assert added, "Добавленный продукт не найден"
    validate_product_fields(added, product)

@pytest.mark.parametrize("product", boundary_products, ids=lambda p: f"boundary_{p['alias']}")
def test_add_boundary_products(product, cleanup_products):
    resp = ApiClient.add_product(product)
    assert resp.status_code == 200, resp.text
    jr = resp.json()
    assert "id" in jr and jr["status"] == 1
    cleanup_products.append(jr["id"])

@pytest.mark.parametrize("product", invalid_products, ids=lambda p: f"invalid_{p['alias']}")
def test_add_invalid_product(product):
    resp = ApiClient.add_product(product)
    try:
        jr = resp.json()
    except ValueError:
        pytest.xfail("Сервер вернул непустой ответ на invalid")
    assert resp.status_code != 200 or jr.get("status") != 1

def test_edit_product(cleanup_products):
    product = valid_product.copy()
    pid = ApiClient.add_product(product).json()["id"]
    cleanup_products.append(pid)

    updated = product.copy()
    updated["id"] = pid
    updated["title"] = "Изменённый товар 52"
    updated["alias"] = "edited-alias"
    updated["price"] = product["price"] + 1

    resp = ApiClient.edit_product(updated)
    assert resp.status_code == 200, resp.text
    jr = resp.json()
    assert jr.get("status") == 1

def test_delete_product(cleanup_products):
    product = valid_product.copy()
    pid = ApiClient.add_product(product).json()["id"]
    cleanup_products.append(pid)

    resp = ApiClient.delete_product(pid)
    assert resp.status_code == 200, resp.text

    products = ApiClient.get_products().json()
    assert not any(str(p["id"]) == str(pid) for p in products)

def test_delete_nonexistent_product():
    resp = ApiClient.delete_product(999999999)
    if resp.status_code == 200:
        jr = resp.json() if resp.text else {}
        assert jr.get("status") != 1
    else:
        assert resp.status_code != 200

@pytest.mark.parametrize("missing_field", ["title", "price", "category_id"])
def test_required_fields(missing_field):
    product = valid_product.copy()
    product.pop(missing_field)
    resp = ApiClient.add_product(product)
    with pytest.raises(ValueError):
        _ = resp.json()

@pytest.mark.parametrize("status_value", [-1, 2, 100])
@pytest.mark.xfail(reason="API не валидирует статус", strict=False)
def test_invalid_status_values(status_value):
    product = valid_product.copy()
    product["status"] = status_value
    resp = ApiClient.add_product(product)
    with pytest.raises(ValueError):
        _ = resp.json()

@pytest.mark.parametrize("hit_value", [-5, 2, 99])
@pytest.mark.xfail(reason="API не валидирует hit", strict=False)
def test_invalid_hit_values(hit_value):
    product = valid_product.copy()
    product["hit"] = hit_value
    resp = ApiClient.add_product(product)
    with pytest.raises(ValueError):
        _ = resp.json()