import pytest
from lesson_08.config import BASE_URL, TOKEN
from lesson_08.project_api import ProjectApi


@pytest.fixture(scope="session")
def api():
    return ProjectApi(BASE_URL, TOKEN)


@pytest.fixture()
def project_id(api):
    resp = api.create_project("New Project Autotest")
    project_id = resp.json()["id"]
    yield project_id
    api.update_project(project_id, deleted=True)
