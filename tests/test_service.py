from __future__ import annotations

import json
from pathlib import Path

from gradebook.service import GradebookService


def init_service(tmp_path: Path) -> GradebookService:
    data_file = tmp_path / "data.json"
    data_file.write_text(
        json.dumps({"students": [], "courses": [], "enrollments": []}),
        encoding="utf-8",
    )
    return GradebookService(str(data_file))


def test_add_student(tmp_path: Path) -> None:
    service = init_service(tmp_path)
    student = service.add_student("Ernisa")
    assert student.id == 1
    assert student.name == "Ernisa"
    assert service.list_students() == [{"id": 1, "name": "Ernisa"}]


def test_add_grade_happy_path(tmp_path: Path) -> None:
    service = init_service(tmp_path)
    student = service.add_student("Ernisa")
    course = service.add_course("CS101", "Intro")
    service.enroll(student.id, course.code)

    result = service.add_grade(student.id, course.code, 95)
    assert result == 95
    assert service.compute_average(student.id, course.code) == 95


def test_compute_average_fails_without_grades(tmp_path: Path) -> None:
    service = init_service(tmp_path)
    student = service.add_student("Ernisa")
    course = service.add_course("CS101", "Intro")
    service.enroll(student.id, course.code)

    try:
        service.compute_average(student.id, course.code)
    except ValueError as error:
        assert "No grades available" in str(error)
    else:
        raise AssertionError("Expected ValueError for enrollment without grades")

