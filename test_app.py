import pytest
from app import app   # import your Flask app object from app.py


# A "fixture" = reusable setup. This gives each test a fresh test client.
@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


# Test 1: the home page responds OK
def test_home(client):
    response = client.get("/")
    assert response.status_code == 200      # assert = "this must be true, or fail"


# Test 2: GET /applications returns a list with status 200
def test_get_applications(client):
    response = client.get("/applications")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)   # the body should be a JSON list


# Test 3: we can add an application, see it, then delete it
def test_add_and_delete(client):
    new_app = {"company": "TestCo", "role": "Tester", "status": "Applied"}

    # POST it
    post_resp = client.post("/applications", json=new_app)
    assert post_resp.status_code == 201
    created = post_resp.get_json()
    assert created["company"] == "TestCo"
    new_id = created["id"]                  # grab the id the server assigned

    # GET the list and check our new one is in it
    get_resp = client.get("/applications")
    companies = [a["company"] for a in get_resp.get_json()]
    assert "TestCo" in companies

    # Clean up: DELETE it so we don't leave test data behind
    del_resp = client.delete(f"/applications/{new_id}")
    assert del_resp.status_code == 200