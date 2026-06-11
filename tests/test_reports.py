def test_reports_home(logged_in_client):
    response = logged_in_client.get("/reports/")
    assert response.status_code == 200


def test_inventory_report(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/reports/inventory")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data


def test_low_stock_report(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/reports/low-stock")
    assert response.status_code == 200


def test_activity_logs(logged_in_client):
    response = logged_in_client.get("/reports/logs")
    assert response.status_code == 200


def test_export_inventory_csv(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/reports/export/inventory")
    assert response.status_code == 200
    assert b"Test Item 1" in response.data
    assert b"text/csv" in response.content_type.encode()


def test_export_low_stock_csv(logged_in_client, seeded_inventory):
    response = logged_in_client.get("/reports/export/low-stock")
    assert response.status_code == 200
    assert b"text/csv" in response.content_type.encode()


def test_export_logs_csv(logged_in_client):
    response = logged_in_client.get("/reports/export/logs")
    assert response.status_code == 200
    assert b"text/csv" in response.content_type.encode()


def test_notifications_unread(logged_in_client):
    response = logged_in_client.get("/notifications/unread")
    assert response.status_code == 200
    import json
    data = json.loads(response.data)
    assert "count" in data
    assert "notifications" in data
