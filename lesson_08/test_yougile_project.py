import pytest


@pytest.mark.positive
def test_create_project_positive(api):
    before = api.get_projects_list().json()["paging"]["count"]

    resp = api.create_project("New Project")
    assert resp.status_code == 201

    new_id = resp.json().get("id")
    assert new_id is not None

    try:
        after = api.get_projects_list().json()["paging"]["count"]
        assert after - before == 1
    finally:
        api.update_project(new_id, deleted=True)


@pytest.mark.negative
def test_create_project_negative_no_title(api):
    before = api.get_projects_list().json()["paging"]["count"]

    resp = api.create_project("")
    assert resp.status_code == 400
    assert "title should not be empty" in resp.json()["message"]

    after = api.get_projects_list().json()["paging"]["count"]
    assert before == after


@pytest.mark.positive
def test_get_project_positive(api, project_id):
    resp = api.get_project_to_id(project_id)
    assert resp.status_code == 200
    assert resp.json()["id"] == project_id
    assert resp.json()["title"] == "New Project Autotest"


@pytest.mark.negative
def test_get_project_negative_not_found(api):
    resp = api.get_project_to_id("45897-5735734816-8679734967")
    assert resp.status_code == 404
    assert resp.json()["message"] == "Проект не найден"


@pytest.mark.positive
def test_update_project_positive(api, project_id):
    new_title = "Updated Project Autotest"
    resp = api.update_project(project_id, title=new_title)
    assert resp.status_code == 200
    assert resp.json()["id"] == project_id

    updated = api.get_project_to_id(project_id).json()
    assert updated["title"] == new_title


@pytest.mark.negative
def test_update_project_negative_not_found(api):
    resp = api.update_project(
        "45897-5735734816-8679734967", title="Project"
    )
    assert resp.status_code == 404
    assert resp.json()["message"] == "Проект не найден"
