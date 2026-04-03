from __future__ import annotations

from gradebook.models import Course, Enrollment, Student
from gradebook.storage import load_data, save_data


def parse_grade(value: str | int | float) -> float:
    try:
        grade = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError("Grade must be numeric") from exc

    if grade < 0 or grade > 100:
        raise ValueError("Grade must be between 0 and 100")
    return grade


class GradebookService:
    def __init__(self, data_path: str | None = None) -> None:
        self.data_path = data_path
        self.data = load_data(data_path)
        self._next_student_id = self._compute_next_student_id()

    def _compute_next_student_id(self) -> int:
        ids = [item["id"] for item in self.data["students"]] or [0]
        return max(ids) + 1

    def _save(self) -> None:
        save_data(self.data, self.data_path)

    def add_student(self, name: str) -> Student:
        student = Student(self._next_student_id, name)
        self.data["students"].append({"id": student.id, "name": student.name})
        self._next_student_id += 1
        self._save()
        return student

    def add_course(self, code: str, title: str) -> Course:
        course = Course(code, title)
        if any(c["code"] == course.code for c in self.data["courses"]):
            raise ValueError(f"Course {course.code} already exists")
        self.data["courses"].append({"code": course.code, "title": course.title})
        self._save()
        return course

    def enroll(self, student_id: int, course_code: str) -> Enrollment:
        if not any(s["id"] == student_id for s in self.data["students"]):
            raise ValueError(f"Unknown student ID: {student_id}")
        normalized_code = course_code.strip().upper()
        if not any(c["code"] == normalized_code for c in self.data["courses"]):
            raise ValueError(f"Unknown course code: {normalized_code}")

        if any(
            e["student_id"] == student_id and e["course_code"] == normalized_code
            for e in self.data["enrollments"]
        ):
            raise ValueError(f"Student {student_id} is already enrolled in {normalized_code}")

        enrollment = Enrollment(student_id, normalized_code, [])
        self.data["enrollments"].append(
            {
                "student_id": enrollment.student_id,
                "course_code": enrollment.course_code,
                "grades": enrollment.grades,
            }
        )
        self._save()
        return enrollment

    def add_grade(self, student_id: int, course_code: str, grade: float | str) -> float:
        normalized_code = course_code.strip().upper()
        parsed_grade = parse_grade(grade)

        for enrollment in self.data["enrollments"]:
            if enrollment["student_id"] == student_id and enrollment["course_code"] == normalized_code:
                enrollment["grades"].append(parsed_grade)
                self._save()
                return parsed_grade
        raise ValueError(f"Enrollment not found for student {student_id} in {normalized_code}")

    def list_students(self) -> list[dict]:
        return sorted(self.data["students"], key=lambda student: student["name"].lower())

    def list_courses(self) -> list[dict]:
        return sorted(self.data["courses"], key=lambda course: course["code"])

    def list_enrollments(self) -> list[dict]:
        return sorted(
            self.data["enrollments"],
            key=lambda enrollment: (enrollment["course_code"], enrollment["student_id"]),
        )

    def compute_average(self, student_id: int, course_code: str) -> float:
        normalized_code = course_code.strip().upper()
        for enrollment in self.data["enrollments"]:
            if enrollment["student_id"] == student_id and enrollment["course_code"] == normalized_code:
                grades = enrollment["grades"]
                if not grades:
                    raise ValueError("No grades available for this enrollment")
                return sum(grades) / len(grades)
        raise ValueError(f"Enrollment not found for student {student_id} in {normalized_code}")

    def compute_gpa(self, student_id: int) -> float:
        course_averages = []
        for enrollment in self.data["enrollments"]:
            if enrollment["student_id"] == student_id and enrollment["grades"]:
                course_averages.append(sum(enrollment["grades"]) / len(enrollment["grades"]))
        if not course_averages:
            raise ValueError(f"No graded enrollments found for student {student_id}")
        return sum(course_averages) / len(course_averages)

