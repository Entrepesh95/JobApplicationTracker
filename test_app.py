import pytest
import app as app_module          # import the whole module so we can swap DATABASE


# A fresh, temporary database for EACH test — isolated from your real data
@pytest.fixture
def client(tmp_path):
    app_module.DATABASE = str(tmp_path / "test.db")   # point at a temp file
    app_module.init_db()                              # build empty tables in it
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


# Helper: sign up a user and log in, so the client has a logged-in session
def signup_and_login(client):
    client.post("/signup", json={"username": "tester", "password": "pass123"})
    client.post("/login",  json={"username": "tester", "password": "pass123"})


# Test 1: signing up works
def test_signup(client):
    response = client.post("/signup", json={"username": "newuser", "password": "pass123"})
    assert response.status_code == 201


# Test 2: protected routes reject you when NOT logged in
def test_applications_requires_login(client):
    response = client.get("/applications")
    assert response.status_code == 401      # blocked — the decorator works


# Test 3: when logged in, you can add and list your applications
def test_add_and_list(client):
    signup_and_login(client)                # log in first!

    post_resp = client.post("/applications", json={
        "company": "TestCo", "role": "Tester", "status": "Applied"
    })
    assert post_resp.status_code == 201

    get_resp = client.get("/applications")
    assert get_resp.status_code == 200
    companies = [a["company"] for a in get_resp.get_json()]
    assert "TestCo" in companies


# Test 4: the home page redirects you to login when logged out
def test_home_redirects_when_logged_out(client):
    response = client.get("/")
    assert response.status_code == 302      # 302 = redirect (to /login)