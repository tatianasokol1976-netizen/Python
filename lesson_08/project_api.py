import requests


class ProjectApi:
    def __init__(self, url, token):
        self.url = url
        self.headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {token}",
        }

    def get_projects_list(self, params_to_add=None):
        resp = requests.get(
            f"{self.url}/api-v2/projects",
            params=params_to_add, headers=self.headers
        )
        return resp

    def create_project(self, title=None, users=None):
        body = {}
        if title is not None:
            body["title"] = title
        if users is not None:
            body["users"] = users

        resp = requests.post(
            f"{self.url}/api-v2/projects", json=body, headers=self.headers
        )
        return resp

    def get_project_to_id(self, project_id):
        resp = requests.get(
            f"{self.url}/api-v2/projects/{project_id}", headers=self.headers
        )
        return resp

    def update_project(self, project_id, deleted=None, title=None, users=None):
        body = {}
        if deleted is not None:
            body["deleted"] = deleted
        if title is not None:
            body["title"] = title
        if users is not None:
            body["users"] = users

        resp = requests.put(
            f"{self.url}/api-v2/projects/{project_id}",
            json=body, headers=self.headers
        )
        return resp
