from typing import ClassVar
from sqlalchemy import create_engine, text


class TeacherTable:
    __scripts: ClassVar[dict] = {
        "insert_new": text(
            "INSERT INTO teacher (teacher_id, email, group_id)"
            "values (:teacher_id, :email, :group_id)"
        ),
        "get_max_id": text("SELECT max(teacher_id) FROM teacher"),
        "select_by_id": text(
            "SELECT * FROM teacher WHERE teacher_id = :teacher_id"
        ),
        "update_by_id": text(
            "UPDATE teacher SET email = :email, group_id = :group_id "
            "WHERE teacher_id = :teacher_id"
        ),
        "delete_by_id": text(
            "DELETE FROM teacher WHERE teacher_id = :teacher_id"
        ),
    }

    def __init__(self, connection_string: str):
        self.__db = create_engine(connection_string)

    def create(self, teacher_id: int, email: str, group_id: int):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["insert_new"],
                {
                    "teacher_id": teacher_id,
                    "email": email,
                    "group_id": group_id,
                },
            )

    def get_max_id(self):
        with self.__db.connect() as conn:
            result = conn.execute(self.__scripts["get_max_id"])
            return result.scalar() or 0

    def get_teacher_by_id(self, teacher_id: int):
        with self.__db.connect() as conn:
            result = conn.execute(
                self.__scripts["select_by_id"],
                {"teacher_id": teacher_id}
            )
            return result.mappings().first()

    def update(self, teacher_id: int, email: str, group_id: int):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["update_by_id"],
                {
                    "teacher_id": teacher_id,
                    "email": email,
                    "group_id": group_id,
                },
            )

    def delete(self, teacher_id: int):
        with self.__db.begin() as conn:
            conn.execute(
                self.__scripts["delete_by_id"],
                {"teacher_id": teacher_id}
            )
