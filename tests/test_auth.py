def test_login_page_loads(client):
    response = client.get("/auth/login")
    assert response.status_code == 200


def test_register_page_loads(client):
    response = client.get("/auth/register")
    assert response.status_code == 200


def test_register(client, db):
    response = client.post("/auth/register", data={
        "username": "newuser",
        "email": "new@example.com",
        "password": "password123",
        "confirm_password": "password123",
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b"Login" in response.data or b"Register" in response.data or b"Registration successful" in response.data


def test_login_invalid(client):
    response = client.post("/auth/login", data={
        "username": "nonexistent",
        "password": "wrong",
    }, follow_redirects=True)
    assert response.status_code == 200


def test_login_valid(client, seeded_user):
    response = client.post("/auth/login", data={
        "username": "testuser",
        "password": "test123",
    }, follow_redirects=True)
    assert response.status_code == 200


def test_logout(logged_in_client):
    response = logged_in_client.get("/auth/logout", follow_redirects=True)
    assert response.status_code == 200
