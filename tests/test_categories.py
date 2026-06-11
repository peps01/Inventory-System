def test_category_list(logged_in_client):
    response = logged_in_client.get("/categories/")
    assert response.status_code == 200


def test_add_category(logged_in_client, db):
    response = logged_in_client.post("/categories/add", data={
        "name": "Test Category",
        "description": "A test category",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert db.categories.find_one({"name": "Test Category"})


def test_category_list_shows_categories(logged_in_client, db):
    db.categories.insert_one({"name": "Electronics", "description": "", "created_at": None})
    response = logged_in_client.get("/categories/")
    assert response.status_code == 200
    assert b"Electronics" in response.data
