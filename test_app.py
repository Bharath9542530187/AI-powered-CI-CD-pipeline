import os
import tempfile

os.environ["DB_PATH"] = os.path.join(tempfile.mkdtemp(), "test.db")

from app import app

app.config["WTF_CSRF_ENABLED"] = False


def test_home():
    response = app.test_client().get("/")
    assert response.status_code == 200
    assert b"My To-Do List" in response.data


def test_add_task():
    client = app.test_client()
    response = client.post("/add", data={"title": "Study"}, follow_redirects=True)
    assert b"Study" in response.data
