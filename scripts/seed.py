from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from gradebook.service import GradebookService


def run_seed() -> None:
    service = GradebookService()

    if service.data["students"] or service.data["courses"] or service.data["enrollments"]:
        print("Data file is not empty. Seed skipped to avoid duplicates.")
        return

    s1 = service.add_student("Alice")
    s2 = service.add_student("Bob")
    s3 = service.add_student("Charlie")

    c1 = service.add_course("CS101", "Intro to CS")
    c2 = service.add_course("MATH200", "Discrete Math")

    service.enroll(s1.id, c1.code)
    service.enroll(s1.id, c2.code)
    service.enroll(s2.id, c1.code)
    service.enroll(s3.id, c2.code)

    service.add_grade(s1.id, c1.code, 95)
    service.add_grade(s1.id, c2.code, 88)
    service.add_grade(s2.id, c1.code, 91)
    service.add_grade(s3.id, c2.code, 84)

    print("Seed completed: 3 students, 2 courses, 4 enrollments.")


if __name__ == "__main__":
    run_seed()

