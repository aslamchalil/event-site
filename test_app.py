from app import app


def test_home_page():
    app.testing = True
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Welcome to Event Site" in response.data


def test_about_page():
    app.testing = True
    client = app.test_client()

    response = client.get("/about")

    assert response.status_code == 200
    assert b"About Us" in response.data


def test_invalid_page():
    app.testing = True
    client = app.test_client()

    response = client.get("/invalid")

    assert response.status_code == 404
