import os
import pytest
from dotenv import load_dotenv
from faker import Faker
from teacher_table import TeacherTable

load_dotenv()
DB_CONNECTION = os.getenv("DB_CONNECTION_STRING")

db = TeacherTable(DB_CONNECTION)
fake = Faker()


@pytest.fixture
def created_teacher():
    teacher_data = {
        "teacher_id": db.get_max_id() + 1,
        "email": fake.unique.email(),
        "group_id": fake.random_int(min=1, max=300),
    }
    db.create(
        teacher_data["teacher_id"],
        teacher_data["email"],
        teacher_data["group_id"],
    )
    yield teacher_data

    db.delete(teacher_data["teacher_id"])


def test_add_teacher(created_teacher):
    teacher = db.get_teacher_by_id(created_teacher["teacher_id"])

    assert teacher is not None
    assert teacher["teacher_id"] == created_teacher["teacher_id"]
    assert teacher["email"] == created_teacher["email"]
    assert teacher["group_id"] == created_teacher["group_id"]


def test_edit_teacher(created_teacher):
    teacher_id = created_teacher["teacher_id"]
    new_email = fake.unique.email()
    new_group_id = fake.random_int(min=1, max=300)

    db.update(teacher_id, new_email, new_group_id)

    update_teacher = db.get_teacher_by_id(teacher_id)

    assert update_teacher is not None
    assert update_teacher["email"] == new_email
    assert update_teacher["group_id"] == new_group_id


def test_delete_teacher(created_teacher):
    teacher_id = created_teacher["teacher_id"]

    db.delete(teacher_id)

    delete_teacher = db.get_teacher_by_id(teacher_id)
    assert delete_teacher is None
