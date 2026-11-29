def test_01_create_classroom(client):
    response = client.post(
        "/api/classrooms",
        json={"name": "10А"}
    )
    assert response.status_code in (200, 201)

def test_02_get_classrooms_list(client):
    response = client.get("/api/classrooms")
    assert response.status_code == 200
    assert isinstance(response.json()["list"], list)

def test_03_get_classroom_by_id(client):
    created = client.post(
        "/api/classrooms",
        json={"name": "10А"}
    )
    assert created.status_code in (200, 201)

    classroom_id = created.json().get(
        "id",
        created.json().get("classroom", {}).get("id")
    )

    response = client.get(f"/api/classrooms/{classroom_id}")
    assert response.status_code == 200

def test_04_update_classroom(client):
    created = client.post(
        "/api/classrooms",
        json={"name": "10А"}
    )

    classroom_id = created.json().get(
        "id",
        created.json().get("classroom", {}).get("id")
    )

    response = client.patch(
        f"/api/classrooms/{classroom_id}",
        json={"name": "10Б"}
    )
    assert response.status_code == 200

def test_05_delete_classroom(client):
    created = client.post(
        "/api/classrooms",
        json={"name": "10А"}
    )

    classroom_id = created.json().get(
        "id",
        created.json().get("classroom", {}).get("id")
    )

    response = client.delete(f"/api/classrooms/{classroom_id}")
    assert response.status_code in (200, 202, 204)

def test_06_classroom_not_found(client):
    response = client.get("/api/classrooms/9999")
    assert response.status_code == 404

def test_07_update_missing_classroom(client):
    response = client.patch(
        "/api/classrooms/9999",
        json={"name": "11А"}
    )
    assert response.status_code == 404

def test_08_delete_missing_classroom(client):
    response = client.delete("/api/classrooms/9999")
    assert response.status_code == 404

def test_09_create_classroom_without_data(client):
    response = client.post("/api/classrooms", json={})
    assert response.status_code in (400, 422)

def test_10_create_classroom_with_empty_name(client):
    response = client.post(
        "/api/classrooms",
        json={"name": ""}
    )
    assert response.status_code in (400, 422)

def test_11_classroom_invalid_id(client):
    response = client.get("/api/classrooms/abc")
    assert response.status_code in (400, 422)

def test_12_get_teachers_list(client):
    response = client.get("/api/teachers")
    assert response.status_code == 200
    assert isinstance(response.json()["list"], list)

def test_13_get_students_list(client):
    response = client.get("/api/students")
    assert response.status_code == 200
    assert isinstance(response.json()["list"], list)

def test_14_teacher_not_found(client):
    response = client.get("/api/teachers/9999")
    assert response.status_code == 404

def test_15_update_missing_teacher(client):
    response = client.patch(
        "/api/teachers/9999",
        json={}
    )
    assert response.status_code == 404

def test_16_delete_missing_teacher(client):
    response = client.delete("/api/teachers/9999")
    assert response.status_code == 404

def test_17_student_not_found(client):
    response = client.get("/api/students/9999")
    assert response.status_code == 404

def test_18_update_missing_student(client):
    response = client.patch(
        "/api/students/9999",
        json={}
    )
    assert response.status_code == 404

def test_19_delete_missing_student(client):
    response = client.delete("/api/students/9999")
    assert response.status_code == 404

def test_20_create_teacher_without_data(client):
    response = client.post("/api/teachers", json={})
    assert response.status_code in (400, 422)

def test_21_create_student_without_data(client):
    response = client.post("/api/students", json={})
    assert response.status_code in (400, 422)