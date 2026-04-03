from __future__ import annotations


class Student:
    def __init__(self, student_id: int, name: str) -> None:
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("student_id must be a positive integer")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")
        self.id = student_id
        self.name = name.strip()

    def __str__(self) -> str:
        return f"Student(id={self.id}, name='{self.name}')"


class Course:
    def __init__(self, code: str, title: str) -> None:
        if not isinstance(code, str) or not code.strip():
            raise ValueError("code must be a non-empty string")
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title must be a non-empty string")
        self.code = code.strip().upper()
        self.title = title.strip()

    def __str__(self) -> str:
        return f"Course(code='{self.code}', title='{self.title}')"


class Enrollment:
    def __init__(self, student_id: int, course_code: str, grades: list[float] | None = None) -> None:
        if not isinstance(student_id, int) or student_id <= 0:
            raise ValueError("student_id must be a positive integer")
        if not isinstance(course_code, str) or not course_code.strip():
            raise ValueError("course_code must be a non-empty string")

        self.student_id = student_id
        self.course_code = course_code.strip().upper()
        self.grades = list(grades) if grades is not None else []

        for grade in self.grades:
            if not isinstance(grade, (int, float)):
                raise ValueError("all grades must be numeric")

    def __str__(self) -> str:
        return (
            f"Enrollment(student_id={self.student_id}, "
            f"course_code='{self.course_code}', grades={self.grades})"
        )

