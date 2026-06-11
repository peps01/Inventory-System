def test_supplier_list(logged_in_client):
    response = logged_in_client.get("/suppliers/")
    assert response.status_code == 200


def test_add_supplier(logged_in_client, db):
    response = logged_in_client.post("/suppliers/add", data={
        "name": "Test Supplier Co.",
        "contact_person": "John Doe",
        "phone": "1234567890",
        "email": "john@supplier.com",
        "address": "123 Test St",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert db.suppliers.find_one({"name": "Test Supplier Co."})


def test_supplier_list_shows_suppliers(logged_in_client, db):
    db.suppliers.insert_one({
        "name": "ABC Corp", "contact_person": "", "phone": "",
        "email": "", "address": "", "created_at": None,
    })
    response = logged_in_client.get("/suppliers/")
    assert response.status_code == 200
    assert b"ABC Corp" in response.data
