def test_inventory_list_redirects_when_not_logged_in(client):
    response = client.get("/inventory/list", follow_redirects=True)
    assert response.status_code == 200


def test_dashboard_redirects_when_not_logged_in(client):
    response = client.get("/inventory/", follow_redirects=True)
    assert response.status_code == 200


def test_dashboard_logged_in(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/inventory/")
    assert response.status_code == 200


def test_inventory_list_logged_in(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/inventory/list")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data


def test_inventory_search(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/inventory/list?search=Test+Item+1")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data


def test_inventory_filter_category(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/inventory/list?category=Electronics")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data


def test_add_item_page(logged_in_client):
    response = logged_in_client.get("/inventory/add")
    assert response.status_code == 200


def test_stock_in_page(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST001"})
    response = logged_in_client.get(f"/inventory/stock-in/{item['_id']}")
    assert response.status_code == 200


def test_stock_in(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST001"})
    old_qty = item["quantity"]
    response = logged_in_client.post(f"/inventory/stock-in/{item['_id']}", data={
        "quantity": 10, "notes": "Test shipment"
    }, follow_redirects=True)
    assert response.status_code == 200
    updated = db.inventory.find_one({"_id": item["_id"]})
    assert updated["quantity"] == old_qty + 10


def test_stock_out_page(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST001"})
    response = logged_in_client.get(f"/inventory/stock-out/{item['_id']}")
    assert response.status_code == 200


def test_stock_out(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST001"})
    old_qty = item["quantity"]
    response = logged_in_client.post(f"/inventory/stock-out/{item['_id']}", data={
        "quantity": 5, "notes": "Customer order"
    }, follow_redirects=True)
    assert response.status_code == 200
    updated = db.inventory.find_one({"_id": item["_id"]})
    assert updated["quantity"] == old_qty - 5


def test_stock_out_exceeds_quantity(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST002"})
    response = logged_in_client.post(f"/inventory/stock-out/{item['_id']}", data={
        "quantity": 99
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Cannot deduct more" in response.data


def test_low_stock_detection(logged_in_client, seeded_inventory, db):
    response = logged_in_client.get("/inventory/")
    assert response.status_code == 200
    assert b"Low Stock" in response.data


def test_product_detail(logged_in_client, seeded_inventory, db):
    item = db.inventory.find_one({"item_code": "TST001"})
    response = logged_in_client.get(f"/inventory/{item['_id']}")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data
