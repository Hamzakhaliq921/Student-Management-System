import pytest
from app import create_app

@pytest.fixture
def client(tmp_path):
    app = create_app(str(tmp_path / "test.db"))
    return app.test_client()

def test_add_student(client):
    r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
    assert r.status_code == 201

def test_view_students(client):
    client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
    r = client.get("/students")
    assert len(r.get_json()) == 1

def test_update_student(client):
    sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
    client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
    assert client.get("/students").get_json()[0]["name"] == "Ahmed"

def test_delete_student(client):
    sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
    assert client.delete(f"/students/{sid}").status_code == 204
    assert client.get("/students").get_json() == []

<<<<<<< HEAD




import pytest
from app import create_app
=======
# this code is not in used 
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
=======
# import pytest
# from app import create_app

>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
<<<<<<< HEAD
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

<<<<<<< HEAD
# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
=======
# import pytest
# from app import create_app
>>>>>>> 5972c79e39f8f4fba2956c67a17cbb21f47e4eef

# @pytest.fixture
# def client(tmp_path):
#     app = create_app(str(tmp_path / "test.db"))
#     return app.test_client()

# def test_add_student(client):
#     r = client.post("/students", json={"name": "Ali", "email": "ali@x.com", "course": "SE"})
#     assert r.status_code == 201

# def test_view_students(client):
#     client.post("/students", json={"name": "Ali", "email": "ali@x.com"})
#     r = client.get("/students")
#     assert len(r.get_json()) == 1

# def test_update_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     client.put(f"/students/{sid}", json={"name": "Ahmed", "email": "a@x.com"})
#     assert client.get("/students").get_json()[0]["name"] == "Ahmed"

# def test_delete_student(client):
#     sid = client.post("/students", json={"name": "Ali", "email": "a@x.com"}).get_json()["id"]
#     assert client.delete(f"/students/{sid}").status_code == 204
#     assert client.get("/students").get_json() == []
